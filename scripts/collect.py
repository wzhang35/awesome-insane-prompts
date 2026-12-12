"""Discover recent X posts and keep an incremental local review queue (Python 3.9+)."""
import argparse
import json
import re
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from calendar import monthrange
from datetime import date, datetime, time, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urlencode, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SGT = timezone(timedelta(hours=8))
WINDOW_DAYS = 14
FOLLOWUP_DAYS = 2
# Discovery hints only. Admission and engagement still require a recent X post.
FEEDS = {
    "OpenAI": "https://openai.com/news/rss.xml",
    "Claude": "https://claude.com/resources/articles/rss.xml",
    "DeepMind": "https://deepmind.google/blog/rss.xml",
    "Hugging Face": "https://huggingface.co/blog/feed.xml",
    "GitHub": "https://github.blog/changelog/feed/",
    "Simon Willison": "https://simonwillison.net/atom/everything/",
}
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
    for term in terms or ['"I tried" AI', '"我让" AI', '"same prompt"']:
        for operator, minimum in [("min_faves", X_MINIMUMS["likes"]), ("min_retweets", X_MINIMUMS["reposts"]),
                                  ("min_replies", X_MINIMUMS["comments"]), (None, None)]:
            # Bookmarks have no native minimum operator. Check their count on the original.
            query = f"{term} -filter:retweets since_time:{int(start.timestamp())} until_time:{int(now.timestamp()) + 1}"
            if operator:
                query += f" {operator}:{minimum}"
            print("https://x.com/search?" + urlencode({"q": query, "f": "live"}))


def feed_items(content, start, end):
    root = ET.fromstring(content)
    items = root.findall("channel/item") or root.findall("{*}entry")
    if not items:
        raise ValueError("no RSS or Atom entries")
    results = {}
    references = set()
    incomplete = 0
    oldest = None
    for item in items:
        title = item.findtext("{*}title", "").strip()
        link = item.find("{*}link[@rel='alternate']")
        if link is None:
            link = item.find("{*}link")
        url = (link.get("href") or link.text or "").strip() if link is not None else ""
        try:
            stamp = item.findtext("pubDate")
            if stamp:
                published = parsedate_to_datetime(stamp)
            else:
                stamp = item.findtext("{*}published", "")
                published = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
            if not published.tzinfo or not title or not url.startswith("https://"):
                raise ValueError("missing timestamp, title or URL")
        except (TypeError, ValueError, OverflowError):
            incomplete += 1
            continue
        if oldest is None or published < oldest:
            oldest = published
        if start <= published <= end:
            results[url] = {"published_sgt": published.astimezone(SGT).isoformat(), "title": title, "url": url}
            for field in ("description", "{*}summary", "{*}content"):
                body = item.findtext(field) or ""
                for link in re.findall(r"""href=["'](https://[^"'\s]+)["']""", body):
                    references.add(link.rstrip("/"))
    items = sorted(results.values(), key=lambda row: row["published_sgt"], reverse=True)
    return items, references, incomplete, oldest


def release_signals(start, end):
    sources = []
    cited_by = {}
    for publisher, url in FEEDS.items():
        source = {"source": publisher, "feed": url}
        try:
            data = subprocess.check_output([
                "curl", "-qfsSL", "--proto", "=https", "--compressed", "--max-time", "10",
                "--max-filesize", "5000000", url,
            ], stderr=subprocess.PIPE)
            items, references, incomplete, oldest = feed_items(data, start, end)
            source.update(items=items, incomplete=incomplete)
            if oldest and oldest > start:
                source["oldest_available_sgt"] = oldest.astimezone(SGT).isoformat()
            for link in references:
                cited_by.setdefault(link, set()).add(publisher)
        except (subprocess.CalledProcessError, ET.ParseError, ValueError, OSError, LookupError) as exc:
            source["error"] = str(exc)
        sources.append(source)

    # An exact cross-feed link is a discovery cue, not a second experiment.
    for source in sources:
        for item in source.get("items", []):
            others = cited_by.get(item["url"].rstrip("/"), set()) - {source["source"]}
            if others:
                item["also_linked_by"] = sorted(others)
    return sources


def launch_history(log, day):
    history = {}
    if not log.exists():
        return {}, {}
    for line in log.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        stamp = date.fromisoformat(record["date_sgt"])
        if stamp > day:
            continue
        if stamp in history:
            raise ValueError(f"duplicate daily record for {stamp}")
        review = record.get("daily_review") or {}
        if not isinstance(review.get("launches", {}), dict):
            raise ValueError(f"{stamp}: expected launches keyed by the original release URL")
        history[stamp] = review

    # First discovery starts the clock. Recording a follow-up must not restart it.
    first_seen, latest = {}, {}
    for stamp, review in sorted(history.items()):
        if stamp == day:
            continue
        for url, launch in review.get("launches", {}).items():
            first_seen.setdefault(url, stamp)
            latest[url] = launch
    due = {url: info for url, info in latest.items()
           if (day - first_seen[url]).days <= FOLLOWUP_DAYS}
    return history.get(day, {}), due


def check_launches(day, review, due):
    if review.get("status") != "complete" or "launches" not in review:
        raise ValueError(f"{day} needs a complete review with launches (empty object if none)")
    launches = review["launches"]
    missing = due.keys() - launches.keys()
    if missing:
        raise ValueError("missing follow-up: " + ", ".join(sorted(missing)))
    candidates = review.get("candidate_reviews", {})
    for url, info in launches.items():
        if not url.startswith("https://") or not isinstance(info, dict):
            raise ValueError(f"invalid launch entry: {url}")
        if not info.get("name") or not info.get("note"):
            raise ValueError(f"launch needs a permanent URL, name and note: {url}")
        read = info.get("read")
        reviewed = info.get("reviewed")
        if not isinstance(reviewed, list) or not all(isinstance(p, str) and p in candidates for p in reviewed):
            raise ValueError(f"reviewed must list today's candidate_reviews URLs: {url}")
        if len({post_parts(post)["id"] for post in reviewed}) != len(reviewed):
            raise ValueError(f"duplicate reviewed X post: {url}")
        if read is not None and (type(read) is not int or read < len(reviewed)):
            raise ValueError(f"invalid read count for {url}")
        if (read is None or not reviewed) and not info.get("gap"):
            raise ValueError(f"missing coverage or reviews need a gap explanation: {url}")
        decisions = [candidates[post]["decision"] for post in reviewed]
        if any(decision not in ("used", "open", "skip") for decision in decisions):
            raise ValueError(f"expected used, open or skip for each candidate: {url}")
        print(info["name"], "read", read, "reviewed", len(reviewed), "used", decisions.count("used"))
    print(day, "complete, follow-ups accounted for:", len(due))


def launch_brief(log, day, now, check):
    review, due = launch_history(log, day)
    if check:
        check_launches(day, review, due)
        return

    # Overlap day boundaries for late feeds. This is independent of the X sampling cutoff.
    start = datetime.combine(day - timedelta(days=FOLLOWUP_DAYS), time.min, SGT)
    end = min(now, datetime.combine(day, time.max, SGT))
    print(json.dumps({"from_sgt": start.isoformat(), "through_sgt": end.isoformat(),
                      "followups_due": due}, ensure_ascii=False))
    for signal in release_signals(start, end):
        print(json.dumps(signal, ensure_ascii=False))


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
    brief = commands.add_parser("brief", help="show release signals and due follow-ups before X discovery")
    brief.add_argument("--date", type=date.fromisoformat, help="scheduled Singapore date (default today)")
    brief.add_argument("--check", action="store_true", help="check the day's launch coverage offline")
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
    if args.command == "brief":
        try:
            launch_brief(args.db.parent / "daily.jsonl", args.date or now.date(), now, args.check)
        except (ValueError, KeyError, OSError) as exc:
            parser.error(str(exc))
        return 0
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
