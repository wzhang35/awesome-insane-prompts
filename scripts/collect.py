"""Discover recent X posts and keep an incremental local review queue (Python 3.9+)."""
import argparse
import json
import re
import sqlite3
import subprocess
import sys
from calendar import monthrange
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SGT = timezone(timedelta(hours=8))
WINDOW_DAYS = 14
X_EPOCH_MS = 1288834974657
X_MINIMUMS = {"likes": 100, "reposts": 20, "comments": 20, "bookmarks": 50}
X_POST = re.compile(r"https?://(?:www[.])?(?:x|twitter)[.]com/"
                    r"(?P<handle>[a-zA-Z0-9_]{1,15}|i/web)/status/(?P<id>[1-9][0-9]{0,18})"
                    r"(?:/(?:photo|video)/[1-9][0-9]*)?/?", re.I)


def post_parts(url):
    # Match the entire origin and path. Share parameters carry no post identity.
    parts = urlsplit(url)
    match = X_POST.fullmatch(f"{parts.scheme}://{parts.netloc}{parts.path}")
    if not match or int(match["id"]) > 2**63 - 1:
        raise ValueError(f"expected an original X post URL: {url}")
    return match


def post_time(post_id):
    return datetime.fromtimestamp(((post_id >> 22) + X_EPOCH_MS) / 1000, SGT)


def window_start(day, days=WINDOW_DAYS):
    return day - timedelta(days=days - 1)


def keep_through(day):
    month_index = day.year * 12 + day.month - 1 + 3
    year, month = divmod(month_index, 12)
    month += 1
    return date(year, month, min(day.day, monthrange(year, month)[1]))


def recent_post(url, now, days=WINDOW_DAYS):
    match = post_parts(url)
    posted = post_time(int(match["id"]))
    if posted > now or posted.date() < window_start(now.date(), days):
        raise ValueError(f"X original is outside the current {days}-day window: {url}")
    return match


def scan(now, terms):
    # Open these Latest searches in the signed-in X browser. since_time is UTC Unix time.
    start = datetime.combine(window_start(now.date()), time.min, SGT)
    print(f"X originals: {start.isoformat()} through {now.isoformat(timespec='seconds')}")
    for term in terms or ['"I asked" Claude', '"我让" AI', '"same prompt"']:
        for operator, minimum in [("min_faves", X_MINIMUMS["likes"]), ("min_retweets", X_MINIMUMS["reposts"]),
                                  ("min_replies", X_MINIMUMS["comments"]), (None, None)]:
            # Bookmarks have no native minimum operator. Check their count on the original.
            query = f"{term} -filter:retweets since_time:{int(start.timestamp())} until_time:{int(now.timestamp()) + 1}"
            if operator:
                query += f" {operator}:{minimum}"
            print("https://x.com/search?" + urlencode({"q": query, "f": "live"}))


def recent_id(url, now):
    try:
        return int(recent_post(url, now)["id"])
    except (TypeError, ValueError):
        return None


def lead_url(db, match):
    post_id = int(match["id"])
    row = db.execute("SELECT url FROM leads WHERE recent_id(url)=?", (post_id,)).fetchone()
    return row[0] if row else f"https://x.com/{match['handle']}/status/{post_id}"


def metrics(db):
    project = "repos/wzhang35/awesome-insane-prompts"
    def github(path):
        return json.loads(subprocess.check_output(["gh", "api", path], text=True))

    repo = github(project)
    day = datetime.now(timezone.utc).date().isoformat()
    db.execute("INSERT OR REPLACE INTO audience VALUES(?,?,?)", (day, repo["stargazers_count"], repo["forks_count"]))
    print(day, "stars", repo["stargazers_count"], "forks", repo["forks_count"])
    try:
        history = github(project + "/traffic/views")
    except subprocess.CalledProcessError:
        print("Daily visitor data unavailable", file=sys.stderr)
        return
    for point in history["views"]:
        db.execute("INSERT OR REPLACE INTO visits VALUES(?,?,?)", (point["timestamp"][:10], point["count"], point["uniques"]))
    print("Daily traffic rows available:", len(history["views"]))


def record_engagement(db, args, parser, now, match, url):
    if args.source and recent_post(args.source, now)["id"] != match["id"]:
        parser.error("engagement must come from the same original X post")
    if not post_time(int(match["id"])).date() <= args.observed_on <= now.date():
        parser.error("engagement date must be between publication and today")
    counts = [getattr(args, name) for name in X_MINIMUMS]
    if all(value is None for value in counts) or any(value is not None and value < 0 for value in counts):
        parser.error("provide at least one observed, nonnegative count")
    if not db.execute("SELECT 1 FROM leads WHERE url=?", (url,)).fetchone():
        parser.error("lead missing; add its URL first")
    db.execute("""
        INSERT INTO x_engagement(url, source, observed_on, likes, reposts, comments, bookmarks)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(url) DO UPDATE SET source=excluded.source, observed_on=excluded.observed_on,
            likes=excluded.likes, reposts=excluded.reposts, comments=excluded.comments, bookmarks=excluded.bookmarks
        WHERE excluded.observed_on >= x_engagement.observed_on
    """, (url, url, args.observed_on.isoformat(), *counts))


def high_signal_queue(db, route, limit):
    ratios = ", ".join(f"COALESCE({name}, 0) / {float(minimum)}" for name, minimum in X_MINIMUMS.items())
    rows = db.execute(f"""
        SELECT title, leads.url, route, source, observed_on, likes, reposts, comments, bookmarks,
               MAX({ratios}) AS signal
        FROM leads JOIN x_engagement USING (url)
        WHERE leads.status='open' AND recent_id(leads.url)=recent_id(source)
          AND (? IS NULL OR route=?) AND MAX({ratios}) >= 1
        ORDER BY signal DESC, observed_on DESC, leads.url ASC LIMIT ?
    """, (route, route, limit))
    columns = ("title", "url", "route", "source", "observed_on", *X_MINIMUMS, "signal")
    for row in rows:
        print(json.dumps(dict(zip(columns, row)), ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=ROOT / "state" / "discovery.sqlite3")
    commands = parser.add_subparsers(dest="command", required=True)
    scan_args = commands.add_parser("scan", help="print bounded X Latest searches to browse")
    scan_args.add_argument("terms", nargs="*", help="optional search phrases")
    for name in ("stats", "metrics"):
        commands.add_parser(name)
    queue = commands.add_parser("queue")
    queue.add_argument("--limit", type=int, default=30)
    queue.add_argument("--route")
    queue.add_argument("--high-signal", action="store_true", help="show open leads meeting at least one X engagement minimum")
    engagement = commands.add_parser("engagement", help="record observed X engagement for a queued lead")
    engagement.add_argument("url")
    engagement.add_argument("--source", help="optional permalink to the same original X post")
    engagement.add_argument("--observed-on", type=date.fromisoformat,
                            default=datetime.now(SGT).date())
    for name, minimum in X_MINIMUMS.items():
        engagement.add_argument("--" + name, type=int, help=f"observed count (qualifies at {minimum})")
    mark = commands.add_parser("mark")
    mark.add_argument("status", choices=["used", "skip", "open"])
    mark.add_argument("url")
    mark.add_argument("reason")
    add = commands.add_parser("add")
    add.add_argument("route")
    add.add_argument("url")
    add.add_argument("title")
    args = parser.parse_args()
    now = datetime.now(SGT)
    if args.command == "scan":
        scan(now, args.terms)
        return 0
    args.db.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(args.db, timeout=30) as db:
        db.create_function("recent_id", 1, lambda url: recent_id(url, now), deterministic=True)
        db.executescript("""
            CREATE TABLE IF NOT EXISTS leads(url TEXT PRIMARY KEY, title TEXT NOT NULL, route TEXT NOT NULL,
                first_seen TEXT NOT NULL, published TEXT, status TEXT NOT NULL DEFAULT 'open', reason TEXT);
            CREATE TABLE IF NOT EXISTS audience(day TEXT PRIMARY KEY,stars INTEGER,forks INTEGER);
            CREATE TABLE IF NOT EXISTS visits(day TEXT PRIMARY KEY,views INTEGER,daily_unique INTEGER);
            CREATE TABLE IF NOT EXISTS x_engagement(url TEXT PRIMARY KEY, source TEXT NOT NULL,
                observed_on TEXT NOT NULL, likes INTEGER, reposts INTEGER, comments INTEGER, bookmarks INTEGER);
        """)
        if args.command == "metrics":
            metrics(db)
        if args.command in ("add", "engagement", "mark"):
            try:
                match = recent_post(args.url, now)
                url = lead_url(db, match)
                if args.command == "add":
                    changed = db.execute("INSERT OR IGNORE INTO leads(url,title,route,first_seen,published) VALUES(?,?,?,?,?)",
                                         (url, args.title.strip(), args.route, now.date().isoformat(),
                                          post_time(int(match["id"])).date().isoformat())).rowcount
                    print(changed, "new")
                if args.command == "engagement":
                    record_engagement(db, args, parser, now, match, url)
                if args.command == "mark":
                    changed = db.execute("UPDATE leads SET status=?,reason=? WHERE url=?",
                                         (args.status, args.reason, url)).rowcount
                    if not changed:
                        parser.error("lead missing; add its URL first")
            except ValueError as error:
                parser.error(str(error))
        if args.command == "queue":
            if args.high_signal:
                high_signal_queue(db, args.route, args.limit)
                return 0
            rows = db.execute("""SELECT title,url,route FROM (SELECT *, ROW_NUMBER() OVER
                (PARTITION BY route ORDER BY first_seen DESC,rowid ASC) AS rank FROM leads
                WHERE status='open' AND recent_id(url) IS NOT NULL AND (? IS NULL OR route=?)) ORDER BY rank,route LIMIT ?""",
                              (args.route, args.route, args.limit))
            for title, url, route in rows:
                print(json.dumps(dict(title=title, url=url, route=route), ensure_ascii=False))
        if args.command == "stats":
            for row in db.execute("SELECT route,status,COUNT(*) FROM leads WHERE recent_id(url) IS NOT NULL GROUP BY route,status ORDER BY route,status"):
                print(*row, sep="\t")
    return 0


if __name__ == "__main__":
    sys.exit(main())
