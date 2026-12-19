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
from html import unescape
from pathlib import Path
from urllib.parse import urlencode, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = "wzhang35/brave-new-ideas-with-ai"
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


def scheduled_end(day, now):
    return min(now, datetime.combine(day, time.max, SGT))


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
            published = published.astimezone(SGT)
        except (TypeError, ValueError, OverflowError):
            incomplete += 1
            continue
        if oldest is None or published < oldest:
            oldest = published
        if start <= published <= end:
            results[url] = {"published_sgt": published.isoformat(), "title": title, "url": url}
            for field in ("description", "{*}summary", "{*}content", "{*}encoded"):
                body = item.findtext(field) or ""
                for href in re.findall(r"""\shref\s*=\s*["'](https://[^"'\s]+)["']""", body, re.I):
                    references.add(unescape(href).rstrip("/"))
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
            source.update(items=items, incomplete=incomplete, references=references)
            if oldest and oldest > start:
                source["oldest_available_sgt"] = oldest.isoformat()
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


def record_signals(path, day, sources):
    # Keep evidence for offline checks. Retrying after a feed rolls over must
    # not erase a cross-link that was visible during the first pass.
    links = {item["url"] for source in sources for item in source.get("items", [])
             if item.get("also_linked_by")}
    gaps = {source["source"] for source in sources
            if source.get("error") or source.get("incomplete") or source.get("oldest_available_sgt")}
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path, timeout=30) as db:
        db.execute("CREATE TABLE IF NOT EXISTS feed_checks(day TEXT PRIMARY KEY, links TEXT, gaps TEXT)")
        db.execute("""CREATE TABLE IF NOT EXISTS feed_links(
            day TEXT, source TEXT, kind TEXT, url TEXT, PRIMARY KEY(day,kind,url,source))""")
        db.execute("BEGIN IMMEDIATE")
        # Two publishers can recover on different attempts. Join their evidence
        # within one scheduled date, without storing feed bodies.
        for source in sources:
            entries = (item["url"] for item in source.get("items", []))
            for kind, urls in (("article", entries), ("reference", source.get("references", ()))):
                db.executemany("INSERT OR IGNORE INTO feed_links VALUES(?,?,?,?)",
                               ((day.isoformat(), source["source"], kind, url) for url in urls))
        links.update(url for url, in db.execute("""
            SELECT DISTINCT a.url FROM feed_links a JOIN feed_links r
              ON r.day=a.day AND r.source<>a.source AND r.url=rtrim(a.url,'/')
            WHERE a.day=? AND a.kind='article' AND r.kind='reference'
        """, (day.isoformat(),)))
        row = db.execute("SELECT links, gaps FROM feed_checks WHERE day=?", (day.isoformat(),)).fetchone()
        if row:
            links.update(json.loads(row[0]))
            gaps.update(json.loads(row[1]))
        db.execute("INSERT OR REPLACE INTO feed_checks VALUES(?,?,?)",
                   (day.isoformat(), json.dumps(sorted(links)), json.dumps(sorted(gaps))))
    return {"cross_links": sorted(links), "feed_gaps": sorted(gaps)}


def check_signals(path, day, review):
    missing = f"missing feed check for {day}, run brief --date {day} --record"
    if not path.exists():
        raise ValueError(missing)
    with sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='feed_checks'").fetchone():
            raise ValueError(missing)
        row = db.execute("SELECT links, gaps FROM feed_checks WHERE day=?", (day.isoformat(),)).fetchone()
    if not row:
        raise ValueError(missing)
    covered = set(review["launches"])
    for launch in review["launches"].values():
        covered.update(launch.get("signals", []))
    for field, expected in (("dismissed_signals", set(json.loads(row[0])) - covered),
                            ("feed_gaps", set(json.loads(row[1])))):
        notes = review.get(field, {})
        for key in sorted(expected):
            if not isinstance(notes, dict) or not isinstance(notes.get(key), str) or not notes[key].strip():
                raise ValueError(f"explain {key} in {field}")


def launch_history(log, day):
    history = {}
    if not log.exists():
        return {}, {}, {}
    for line in log.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        stamp = date.fromisoformat(record["date_sgt"])
        if stamp in history:
            raise ValueError(f"duplicate daily record for {stamp}")
        review = record.get("daily_review") or {}
        if not isinstance(review.get("launches", {}), dict):
            raise ValueError(f"{stamp}: expected launches keyed by the original release URL")
        history[stamp] = review

    # First discovery starts the clock. Recording a follow-up must not restart it.
    first_seen, latest = {}, {}
    for stamp, review in sorted(history.items()):
        if stamp >= day:
            continue
        for url, launch in review.get("launches", {}).items():
            first_seen.setdefault(url, stamp)
            latest[url] = launch
    due = {url: info for url, info in latest.items()
           if (day - first_seen[url]).days <= FOLLOWUP_DAYS}
    return history.get(day, {}), due, history


def sgt_time(record, field):
    if not isinstance(record.get(field), str):
        raise ValueError(f"missing Singapore timestamp: {field}")
    stamp = record[field]
    if field == "search_cutoff_sgt":
        stamp = stamp.removesuffix(" exclusive")
    value = datetime.fromisoformat(stamp)
    if value.utcoffset() != timedelta(hours=8):
        raise ValueError(f"{field} must be an ISO Singapore timestamp with +08:00")
    return value


def retry_after(review):
    if not review.get("x_blocked_at_sgt"):
        return None
    earliest = sgt_time(review, "x_blocked_at_sgt") + timedelta(hours=24)
    if review.get("x_retry_after_sgt"):
        earliest = max(earliest, sgt_time(review, "x_retry_after_sgt"))
    return earliest


def last_block(history, at, exclude=None, attempts=None):
    # An older scheduled date can be run after a newer one. X access always
    # follows wall-clock time, independently of the publication window.
    blocks = (r for source in (history, attempts or {}) for stamp, r in source.items()
              if stamp != exclude and r.get("x_blocked_at_sgt")
              and sgt_time(r, "x_blocked_at_sgt") <= at)
    return max(blocks, key=retry_after, default={})


def last_cutoff(history, day, started):
    # Backfills can finish out of order. Sort by sample time, not by the
    # last edit of a daily row, and ignore results unavailable at startup.
    samples = (r for d, r in history.items() if d != day and r.get("status", "complete") == "complete"
               and r.get("search_cutoff_sgt")
               and r.get("checked_at") and sgt_time(r, "checked_at") <= started)
    latest = max(samples, key=lambda r: sgt_time(r, "search_cutoff_sgt"), default={})
    return latest.get("search_cutoff_sgt")


def review_checks(path):
    samples, attempts = {}, {}
    if not path.exists():
        return samples, attempts
    with sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True) as db:
        if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='review_checks'").fetchone():
            for d, kind, data in db.execute("SELECT day,kind,data FROM review_checks"):
                target = samples if kind == "regular" else attempts
                target[date.fromisoformat(d)] = json.loads(data)
    return samples, attempts


def check_progress(review, saved, recording=False):
    # A retry edits the same JSONL row. Keep the restriction and the X work
    # already done before that retry, even when there was no regular sample.
    if not saved:
        return
    read = review.get("unique_feed_and_search_cards_read") or 0
    searches = review.get("x_searches") or []
    previous = saved["x_searches"]
    if (saved.get("run_started_sgt") and review.get("run_started_sgt") != saved["run_started_sgt"]
            or type(read) is not int or read < saved["unique_feed_and_search_cards_read"]
            or not isinstance(searches, list) or searches[:len(previous)] != previous):
        raise ValueError("retry must preserve the original start, cumulative reads and searches")
    resume = retry_after(saved)
    if not resume:
        if (saved.get("expired_block") and review.get("x_blocked_at_sgt") == saved["expired_block"]
                and (read != saved["unique_feed_and_search_cards_read"] or searches != previous)):
            raise ValueError("new X activity requires clearing the expired block or recording a new one")
        return
    # A run may be interrupted before copying another date's block into its row.
    pending = recording and saved.get("pending") and review.get("x_blocked_at_sgt") != saved["x_blocked_at_sgt"]
    if ((not pending and (review.get("x_blocked_at_sgt") != saved["x_blocked_at_sgt"] or retry_after(review) < resume))
            or read != saved["unique_feed_and_search_cards_read"] or searches != previous):
        raise ValueError(f"retain the block time, reads and searches during X cooldown until {resume.isoformat()}")


def check_coverage(day, review, history, snapshots=None, attempts=None):
    read = review.get("unique_feed_and_search_cards_read")
    searches = review.get("x_searches")
    if type(read) is not int or read < 0:
        raise ValueError("expected actual unique_feed_and_search_cards_read")
    if not isinstance(searches, list) or len(searches) > 2:
        raise ValueError("x_searches must list at most two X searches")
    started = sgt_time(review, "run_started_sgt")
    checked = sgt_time(review, "checked_at")
    if started.date() < day or checked < started:
        raise ValueError("invalid schedule, start or completion time")
    if not isinstance(review.get("x_access"), str) or not review["x_access"].strip():
        raise ValueError("describe X availability in x_access")
    blocked = review.get("x_blocked_at_sgt")
    attempt = (attempts or {}).get(day, {})
    check_progress(review, attempt)
    # A run that began during cooldown can retry later. Only --record
    # after expiry can establish that later start, never a JSONL edit.
    access_start = started
    if attempt.get("resumed_sgt") and blocked != attempt["expired_block"]:
        access_start = max(started, sgt_time(attempt, "resumed_sgt"))
        if checked < access_start:
            raise ValueError("X retry must follow the end of the cooldown")
    previous = last_block(history, access_start, exclude=day, attempts=attempts)
    resume = retry_after(previous)
    snapshots = snapshots or {}
    # A skipped schedule has no sample of its own. Use what was known at
    # this attempt's start, even if it is resuming an older schedule.
    cutoff = (attempt["previous_cutoff"] if "previous_cutoff" in attempt
              else last_cutoff({**history, **snapshots}, day, access_start))
    retry = retry_after(review)
    if attempt.get("x_blocked_at_sgt"):
        # A supplemental pass can inherit another schedule's block after
        # earlier reads. The saved counts above are the only permitted ones.
        when = sgt_time(review, "x_blocked_at_sgt")
        if when > checked or (when < access_start and not (attempt["inherited"] and access_start < retry_after(attempt))):
            raise ValueError("X block must be within the run or inherited from an active restriction")
    elif resume and access_start < resume:
        if read or searches or blocked != previous["x_blocked_at_sgt"] or retry < resume:
            raise ValueError(f"respect X cooldown until {resume.isoformat()} and retain the block time")
    elif blocked:
        if not access_start <= sgt_time(review, "x_blocked_at_sgt") <= checked:
            raise ValueError("new X block must be within the actual run")
    elif read < 100:
        raise ValueError("fewer than 100 distinct X posts without a recorded access restriction")
    prior = snapshots.get(day)
    if prior:
        finished = sgt_time(prior, "checked_at")
        if checked < finished:
            raise ValueError("supplemental review cannot predate the regular sample")
        if blocked and finished >= sgt_time(review, "x_blocked_at_sgt"):
            raise ValueError("regular sample must have completed before the supplemental block")
        cutoff = prior["search_cutoff_sgt"]
    if blocked or prior:
        if review.get("search_cutoff_sgt") != cutoff:
            raise ValueError("a supplemental, blocked or skipped X review must retain the last regular cutoff")
    elif review.get("search_cutoff_sgt") != cutoff:
        if not review.get("search_cutoff_sgt"):
            raise ValueError("retain the last regular cutoff when there is no new regular sample")
        if not access_start <= sgt_time(review, "search_cutoff_sgt") <= checked:
            raise ValueError("new regular cutoff must be within the actual run")
    return scheduled_end(day, checked)


def check_candidates(review, deadline):
    candidates = review.get("candidate_reviews", {})
    if not isinstance(candidates, dict):
        raise ValueError("candidate_reviews must be keyed by X URL")
    seen = set()
    for url, candidate in candidates.items():
        post_id = int(post_parts(url)["id"])
        if post_id in seen:
            raise ValueError(f"duplicate X ID in candidate_reviews: {url}")
        seen.add(post_id)
        if not isinstance(candidate, dict) or candidate.get("decision") not in ("used", "open", "skip"):
            raise ValueError(f"expected used, open or skip: {url}")
        if candidate["decision"] == "used":
            recent_post(url, deadline)
    return candidates


def launch_key(url):
    key = url.split("#", 1)[0].rstrip("/")
    if X_POST.fullmatch(key.split("?", 1)[0].rstrip("/")):
        return post_parts(url)["id"]
    return key


def check_launches(launches, due, candidates, report=True):
    missing = due.keys() - launches.keys()
    if missing:
        raise ValueError("missing follow-up: " + ", ".join(sorted(missing)))
    seen = set()
    for url, info in launches.items():
        if not url.startswith("https://") or not isinstance(info, dict):
            raise ValueError(f"invalid launch entry: {url}")
        key = launch_key(url)
        if key in seen:
            raise ValueError(f"duplicate launch: {url}")
        seen.add(key)
        if not info.get("name") or not info.get("note"):
            raise ValueError(f"launch needs a permanent URL, name and note: {url}")
        signals = info.get("signals", [])
        if not isinstance(signals, list) or not all(isinstance(link, str) for link in signals):
            raise ValueError(f"expected a list of signal URLs: {url}")
        for link in signals:
            other = launches.get(link)
            if link != url and isinstance(other, dict) and other.get("name") == info["name"]:
                raise ValueError(f"duplicate launch: {link} already belongs to {url}")
        read = info.get("read")
        reviewed = info.get("reviewed")
        if not isinstance(reviewed, list) or not all(isinstance(p, str) and p in candidates for p in reviewed):
            raise ValueError(f"reviewed must list today's candidate_reviews URLs: {url}")
        if len(set(reviewed)) != len(reviewed):
            raise ValueError(f"duplicate reviewed X post: {url}")
        if read is not None and (type(read) is not int or read < len(reviewed)):
            raise ValueError(f"invalid read count for {url}")
        if (read is None or not reviewed) and not info.get("gap"):
            raise ValueError(f"missing coverage or reviews need a gap explanation: {url}")
        used = sum(candidates[post]["decision"] == "used" for post in reviewed)
        if report:
            print(info["name"], "read", read, "reviewed", len(reviewed), "used", used)


def validate_review(path, day, review, due, history, snapshots, attempts, report=False):
    if review.get("status") != "complete" or "launches" not in review:
        raise ValueError(f"{day} needs a complete review with launches (empty object if none)")
    deadline = check_coverage(day, review, history, snapshots, attempts)
    candidates = check_candidates(review, deadline)
    check_launches(review["launches"], due, candidates, report)
    check_signals(path, day, review)


def preserve_review(path, day, now, review, due, history, snapshots, attempts):
    # Only --record can preserve a previously completed pass. Validate it
    # against its own feed evidence before adding the new pass's signals.
    saved = attempts.get(day, {})
    check_progress(review, saved, recording=True)
    sample = None
    counts = ("unique_feed_and_search_cards_read", "x_searches")
    if day not in snapshots and not review.get("x_blocked_at_sgt") and review.get("search_cutoff_sgt"):
        try:
            # Backfilling another day can add follow-ups after the first pass.
            original_due = dict.fromkeys(saved.get("followups_due", due))
            validate_review(path, day, review, original_due, history, snapshots, attempts)
            if (review["search_cutoff_sgt"] != saved.get("previous_cutoff")
                    and sgt_time(review, "run_started_sgt") <= sgt_time(review, "search_cutoff_sgt")
                    and sgt_time(review, "checked_at") <= now):
                fields = ("run_started_sgt", "checked_at", "search_cutoff_sgt", *counts)
                sample = {key: review[key] for key in fields}
        except ValueError:
            # An unfinished review still needs the feed brief to resume.
            pass
    attempt = {key: saved[key] for key in ("expired_block", "resumed_sgt") if key in saved}
    attempt["followups_due"] = list(due)
    attempt["previous_cutoff"] = last_cutoff({**history, **snapshots}, day, now)
    attempt["run_started_sgt"] = review.get("run_started_sgt")
    attempt["unique_feed_and_search_cards_read"] = review.get("unique_feed_and_search_cards_read") or 0
    attempt["x_searches"] = review.get("x_searches") or []
    if (type(attempt["unique_feed_and_search_cards_read"]) is not int or attempt["unique_feed_and_search_cards_read"] < 0
            or not isinstance(attempt["x_searches"], list) or len(attempt["x_searches"]) > 2):
        raise ValueError("correct invalid X counts before recording a retry")
    block = last_block(history, now, attempts=attempts)
    if block and now < retry_after(block):
        source = last_block(history, now, exclude=day, attempts=attempts)
        inherited = (source.get("x_blocked_at_sgt") == block["x_blocked_at_sgt"]
                     or (saved.get("inherited", False) and saved["x_blocked_at_sgt"] == block["x_blocked_at_sgt"]))
        attempt.update(x_blocked_at_sgt=block["x_blocked_at_sgt"], x_retry_after_sgt=retry_after(block).isoformat(),
                       inherited=inherited,
                       pending=review.get("x_blocked_at_sgt") != block["x_blocked_at_sgt"])
    else:
        expired = last_block({day: review}, now, attempts={day: saved})
        if expired and expired["x_blocked_at_sgt"] != saved.get("expired_block"):
            attempt.update(expired_block=expired["x_blocked_at_sgt"], resumed_sgt=now.isoformat(timespec="seconds"))
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path, timeout=30) as db:
        db.execute("CREATE TABLE IF NOT EXISTS review_checks(day TEXT, kind TEXT, data TEXT, PRIMARY KEY(day,kind))")
        if sample:
            db.execute("INSERT OR IGNORE INTO review_checks VALUES(?, 'regular', ?)", (day.isoformat(), json.dumps(sample)))
        db.execute("INSERT OR REPLACE INTO review_checks VALUES(?, 'attempt', ?)", (day.isoformat(), json.dumps(attempt)))


def launch_brief(path, day, now, check, record):
    review, due, history = launch_history(path.parent / "daily.jsonl", day)
    snapshots, attempts = review_checks(path)
    if check:
        validate_review(path, day, review, due, history, snapshots, attempts, report=True)
        print(day, "complete, follow-ups accounted for:", len(due))
        return

    if record and day > now.date():
        raise ValueError("cannot record future feed checks")
    # Overlap day boundaries for late feeds. This is independent of the X sampling cutoff.
    start = datetime.combine(day - timedelta(days=FOLLOWUP_DAYS), time.min, SGT)
    end = scheduled_end(day, now)
    # A resumed run can already have encountered a restriction earlier today.
    resume = retry_after(last_block(history, now, attempts=attempts))
    header = {"from_sgt": start.isoformat(), "through_sgt": end.isoformat(),
              "x_retry_after_sgt": resume.isoformat() if resume else None,
              "followups_due": due}
    if record:
        preserve_review(path, day, now, review, due, history, snapshots, attempts)
        if day in (saved := review_checks(path)[0]):
            header["prior_regular"] = saved[day]
    print(json.dumps(header, ensure_ascii=False))
    sources = release_signals(start, end)
    if record:
        print(json.dumps(record_signals(path, day, sources), ensure_ascii=False))
    for signal in sources:
        signal.pop("references", None)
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
    project = f"repos/{REPO}"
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
    if args.source and post_parts(args.source)["id"] != match["id"]:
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
    mode = brief.add_mutually_exclusive_group()
    mode.add_argument("--record", action="store_true", help="retain cross-links and feed gaps for this review")
    mode.add_argument("--check", action="store_true", help="check the day's coverage and recorded signals offline")
    scan_args = commands.add_parser("scan", help="print bounded X Latest searches to browse")
    scan_args.add_argument("terms", nargs="*", help="optional search phrases")
    stats = commands.add_parser("stats")
    commands.add_parser("metrics")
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
    for command in (scan_args, stats, queue, add, mark, engagement):
        command.add_argument("--date", type=date.fromisoformat, help="scheduled Singapore date for X eligibility")
    args = parser.parse_args()
    now = datetime.now(SGT)
    if args.command == "brief":
        try:
            launch_brief(args.db, args.date or now.date(), now, args.check, args.record)
        except (ValueError, KeyError, OSError, sqlite3.Error) as exc:
            parser.error(str(exc))
        return 0
    day = getattr(args, "date", None) or now.date()
    if day > now.date():
        parser.error("cannot use a future schedule date")
    deadline = scheduled_end(day, now)
    if args.command == "scan":
        scan(deadline, args.terms)
        return 0
    args.db.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(args.db, timeout=30) as db:
        db.create_function("recent_id", 1, lambda url: recent_id(url, deadline), deterministic=True)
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
                match = recent_post(args.url, deadline)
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
