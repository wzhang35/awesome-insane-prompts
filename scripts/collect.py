"""Discover public leads and keep an incremental local review queue (Python 3.9+)."""
import argparse
import concurrent.futures
import json
import re
import sqlite3
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
FEEDS = {
    "Simon Willison": "https://simonwillison.net/atom/everything/",
    "One Useful Thing": "https://www.oneusefulthing.org/feed",
    "少数派": "https://sspai.com/feed",
}
HN = "https://hn.algolia.com/api/v1/search_by_date?"
ATOM = "{http://www.w3.org/2005/Atom}"
X_MINIMUMS = {"likes": 100, "reposts": 20, "comments": 20, "bookmarks": 50}


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "InsanePrompts/1.0 (public research feeds)"})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=18) as response:
                return response.read(6_000_000)
        except OSError:
            if attempt:
                raise
            time.sleep(1)


def canonical(url):
    parts = urlsplit(url)
    if parts.scheme not in ("https", "http") or not parts.hostname or parts.username or parts.password:
        raise ValueError("expected a public HTTP link")
    query = [(k, v) for k, v in parse_qsl(parts.query) if not k.startswith("utm_") and k not in ("fbclid", "gclid")]
    return urlunsplit((parts.scheme, parts.netloc.lower(), parts.path or "/", urlencode(query), ""))


def feed_items(url):
    root = ET.fromstring(fetch(url))
    if root.tag == ATOM + "feed":
        for item in root.findall(ATOM + "entry"):
            link = next((el.get("href") for el in item.findall(ATOM + "link") if el.get("rel", "alternate") == "alternate"), None)
            if link:
                yield link, item.findtext(ATOM + "title", ""), item.findtext(ATOM + "published") or item.findtext(ATOM + "updated", "")
    elif root.tag == "rss":
        for item in root.findall("./channel/item"):
            yield item.findtext("link"), item.findtext("title", ""), item.findtext("pubDate", "")
    else:
        raise ValueError("unrecognized feed")


def hn_items(query):
    params = {"tags": "story", "query": query, "hitsPerPage": 45}
    if query.casefold().startswith("i asked "):
        params["restrictSearchableAttributes"] = "title"
    hits = json.loads(fetch(HN + urlencode(params)))["hits"]
    for hit in hits:
        yield hit.get("url") or f"https://news.ycombinator.com/item?id={hit['objectID']}", hit["title"], hit["created_at"]


def remember(db, route, rows):
    today = datetime.now(timezone.utc).date().isoformat()
    count = 0
    for url, title, stamp in rows:
        if not url or not title:
            continue
        try:
            link = canonical(url)
        except ValueError:
            continue
        count += db.execute("INSERT OR IGNORE INTO leads(url,title,route,first_seen,published) VALUES(?,?,?,?,?)",
                            (link, " ".join(title.split())[:350], route, today, stamp)).rowcount
    return count


def scan(db, state_dir):
    work = {name: (feed_items, url) for name, url in FEEDS.items()}
    config = state_dir / "hn-queries.json"
    queries = json.loads(config.read_text()) if config.exists() else ["I asked Claude", "I asked ChatGPT", "prompt workflow", "AI use cases"]
    if not isinstance(queries, list) or len(queries) > 12 or any(not isinstance(q, str) or not q.strip() for q in queries):
        raise ValueError("hn-queries.json must contain up to twelve nonempty search terms")
    for query in dict.fromkeys(queries):
        work["HN / " + query] = (hn_items, query)
    failed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(lambda f, arg: list(f(arg)), *task): route for route, task in work.items()}
        for future in concurrent.futures.as_completed(futures):
            route = futures[future]
            try:
                rows = future.result()
                with db:
                    new = remember(db, route, rows)
                print(f"{route}: {len(rows)} fetched, {new} new")
            except (OSError, ValueError, ET.ParseError, KeyError) as error:
                failed.append(route)
                print(f"{route}: {error}", file=sys.stderr)
    return 1 if failed else 0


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


def record_engagement(db, args, parser):
    url = canonical(args.url)
    source = canonical(args.source or args.url)
    post = urlsplit(source)
    if (post.hostname not in {"x.com", "www.x.com", "twitter.com", "www.twitter.com"}
            or not re.fullmatch(r"/(?:[\w]+/status|i/web/status)/\d+/?", post.path)):
        parser.error("the engagement source must be an X post")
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
    """, (url, source, args.observed_on.isoformat(), *counts))


def high_signal_queue(db, route, limit):
    ratios = ", ".join(f"COALESCE({name}, 0) / {float(minimum)}" for name, minimum in X_MINIMUMS.items())
    rows = db.execute(f"""
        SELECT title, leads.url, route, source, observed_on, likes, reposts, comments, bookmarks,
               MAX({ratios}) AS signal
        FROM leads JOIN x_engagement USING (url)
        WHERE leads.status='open' AND (? IS NULL OR route=?) AND MAX({ratios}) >= 1
        ORDER BY signal DESC, observed_on DESC, leads.url ASC LIMIT ?
    """, (route, route, limit))
    columns = ("title", "url", "route", "source", "observed_on", *X_MINIMUMS, "signal")
    for row in rows:
        print(json.dumps(dict(zip(columns, row)), ensure_ascii=False))


def trend(db):
    """Fixed proxy: explicit how/what/share requests mentioning prompts in Ask HN titles."""
    now = datetime.now(timezone.utc)
    monday = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
    for n in range(8, 0, -1):
        start = monday - timedelta(weeks=n)
        week = start.date().isoformat()
        if not db.execute("SELECT 1 FROM trend WHERE week=?", (week,)).fetchone():
            span = f"created_at_i>={int(start.timestamp())},created_at_i<{int((start+timedelta(weeks=1)).timestamp())}"
            params = {"numericFilters": span, "tags": "ask_hn", "hitsPerPage": 0}
            total = json.loads(fetch(HN + urlencode(params)))["nbHits"]
            params.update(query="prompt", restrictSearchableAttributes="title", hitsPerPage=100)
            result = json.loads(fetch(HN + urlencode(params)))
            hits = result["hits"]
            if len(hits) != result["nbHits"]:
                raise ValueError(f"incomplete Ask HN sample for {week}")
            if not total:
                raise ValueError(f"missing Ask HN denominator for {week}")
            asks = [h for h in hits if re.search(r"\bprompts?(?:ing)?\b", h["title"], re.I)
                    and re.search(r"\b(how|what|which|share|anyone|any tips|where|best|favorite)\b", h["title"], re.I)]
            with db:
                db.execute("INSERT INTO trend VALUES(?,?,?,?)", (week, total, len({h["author"] for h in asks}), json.dumps([h["objectID"] for h in asks])))
        print(*db.execute("SELECT week,total_asks,matching_authors,ids FROM trend WHERE week=?", (week,)).fetchone(), sep="\t")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=ROOT / "state" / "discovery.sqlite3")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("scan", "stats", "trend", "metrics"):
        commands.add_parser(name)
    queue = commands.add_parser("queue")
    queue.add_argument("--limit", type=int, default=30)
    queue.add_argument("--route")
    queue.add_argument("--high-signal", action="store_true", help="show open leads meeting at least one X engagement minimum")
    engagement = commands.add_parser("engagement", help="record observed X engagement for a queued lead")
    engagement.add_argument("url")
    engagement.add_argument("--source", help="X post with the observed counts, if different from the lead URL")
    engagement.add_argument("--observed-on", type=date.fromisoformat,
                            default=datetime.now(timezone(timedelta(hours=8))).date())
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
    args.db.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(args.db, timeout=30) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS leads(url TEXT PRIMARY KEY, title TEXT NOT NULL, route TEXT NOT NULL,
                first_seen TEXT NOT NULL, published TEXT, status TEXT NOT NULL DEFAULT 'open', reason TEXT);
            CREATE TABLE IF NOT EXISTS trend(week TEXT PRIMARY KEY,total_asks INTEGER,matching_authors INTEGER,ids TEXT);
            CREATE TABLE IF NOT EXISTS audience(day TEXT PRIMARY KEY,stars INTEGER,forks INTEGER);
            CREATE TABLE IF NOT EXISTS visits(day TEXT PRIMARY KEY,views INTEGER,daily_unique INTEGER);
            CREATE TABLE IF NOT EXISTS x_engagement(url TEXT PRIMARY KEY, source TEXT NOT NULL,
                observed_on TEXT NOT NULL, likes INTEGER, reposts INTEGER, comments INTEGER, bookmarks INTEGER);
        """)
        if args.command == "scan":
            return scan(db, args.db.parent)
        if args.command == "metrics":
            metrics(db)
        if args.command == "trend":
            trend(db)
        if args.command == "add":
            print(remember(db, args.route, [(args.url, args.title, "")]), "new")
        if args.command == "engagement":
            record_engagement(db, args, parser)
        if args.command == "mark":
            changed = db.execute("UPDATE leads SET status=?,reason=? WHERE url=?", (args.status, args.reason, canonical(args.url))).rowcount
            if not changed:
                parser.error("lead missing; add its URL first")
        if args.command == "queue":
            if args.high_signal:
                high_signal_queue(db, args.route, args.limit)
                return 0
            rows = db.execute("""SELECT title,url,route FROM (SELECT *, ROW_NUMBER() OVER
                (PARTITION BY route ORDER BY first_seen DESC,rowid ASC) AS rank FROM leads
                WHERE status='open' AND (? IS NULL OR route=?)) ORDER BY rank,route LIMIT ?""",
                              (args.route, args.route, args.limit))
            for title, url, route in rows:
                print(json.dumps(dict(title=title, url=url, route=route), ensure_ascii=False))
        if args.command == "stats":
            for row in db.execute("SELECT route,status,COUNT(*) FROM leads GROUP BY route,status ORDER BY route,status"):
                print(*row, sep="\t")
    return 0


if __name__ == "__main__":
    sys.exit(main())
