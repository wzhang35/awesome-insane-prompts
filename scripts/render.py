"""Render and browse the case catalogue."""
import argparse
import json
import re
import subprocess
from datetime import date, datetime
from html import escape
from pathlib import Path
from textwrap import shorten
from urllib.parse import urlsplit

from collect import SGT, WINDOW_DAYS, keep_through, post_parts, post_time, recent_post, scheduled_end, window_start

ROOT = Path(__file__).resolve().parents[1]
ISSUES = "https://github.com/wzhang35/awesome-insane-prompts/issues/new"
MEDIA_MAX_WIDTH = 608
MEDIA_MAX_HEIGHT = 360
PREVIEW_MAX_LENGTH = 150
TASKS = {
    "create": "Creative work",
    "learn": "Learning & teaching",
    "work": "Product & knowledge work",
    "build": "Software & evaluation",
    "life": "Everyday life",
}
FEATURED_CASES = ("mountains-in-a-canyon", "sheep-gate", "desk-typing-vietnamese")
INTERESTS = {
    "experiments": "Mind-bending experiments",
    "transformations": "Creative transformations",
    "mashups": "Unexpected mashups",
    "real-world": "AI in the real world",
    "critic": "AI as a critic",
    "behind-scenes": "Behind the scenes",
    "discovery": "Discovery & exploration",
    "ai-vs-ai": "AI vs. AI",
}
RESOURCES = {"live": "Live demos", "prompt": "Prompts & excerpts", "source": "Open source"}
GROUPS = {
    "challenge": "Set an unusual constraint",
    "make": "Ask for a working artifact",
    "ask": "Let the AI take the other seat",
    "explain": "Make the process visible",
}
EVIDENCE = {
    "artifact": "Published example",
    "exchange": "Published conversation",
    "account": "Author's account",
    "template": "Published method",
}
PROMPTS = {
    "original": "Full prompt",
    "excerpt": "Prompt excerpt",
    "prompt_idea": "Prompt idea",
}
FACETS = {"task": TASKS, "pattern": GROUPS, "evidence": EVIDENCE, "prompt": PROMPTS,
          "interest": INTERESTS, "resource": {**RESOURCES, "remix": "Remixed by others", "video": "Inline videos"}}


def checked_text(value):
    if not isinstance(value, str) or not value.strip() or re.search(r"[\r\n<>]|\x60{3}", value):
        raise ValueError("expected a single line of plain text")
    return value


def checked_url(value):
    link = urlsplit(value)
    if link.scheme != "https" or not link.hostname or link.username or link.password or re.search(r'[\s()<>"\\]', value):
        raise ValueError(f"invalid public link: {value}")
    return link


def checked_attachment(url):
    if not re.fullmatch(r"https://github\.com/user-attachments/assets/[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", url):
        raise ValueError("expected a permanent GitHub attachment URL")
    return url


def checked_prompt(value):
    if not isinstance(value, str) or not value.strip() or "\r" in value or "\x00" in value:
        raise ValueError("expected nonempty prompt text with LF line endings")


def admission_days(case, day):
    # The inaugural retrospective searched 30 days on December 3. Daily discovery uses 14.
    if case.get("collection") == "initial-2026-12-03" and day == date(2026, 12, 3):
        return 30
    return WINDOW_DAYS


def validate(cases, now, review_day=None):
    review_day = review_day or now.date()
    if not isinstance(cases, list):
        raise ValueError("catalogue must be a list")
    ids, sources, prompts = set(), set(), set()
    for case in cases:
        key = case["id"]
        if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", key) or key in ids:
            raise ValueError(f"invalid or duplicate ID: {key}")
        checked_url(case["url"])
        source = post_parts(case["url"])["id"]
        published = post_time(int(source))
        added = date.fromisoformat(case["added_on"])
        if published > now or published.date().isoformat() != case.get("source_date"):
            raise ValueError(f"original X post date mismatch: {key}")
        days = admission_days(case, added)
        if not window_start(added, days) <= published.date() <= added <= now.date():
            raise ValueError(f"case must be admitted within {days} days of the original: {key}")
        if review_day > keep_through(published.date()):
            raise ValueError(f"expired X post: {key}. Run scripts/render.py --prune")
        checked_text(case["author"])
        for field, choices in (("interests", INTERESTS), ("resources", RESOURCES)):
            tags = case.get(field)
            if (not isinstance(tags, list) or any(not isinstance(t, str) or t not in choices for t in tags)
                    or len(set(tags)) != len(tags) or (field == "interests" and not 1 <= len(tags) <= 2)):
                raise ValueError(f"invalid {field}: {key}")
        if case["group"] not in GROUPS or case["evidence"] not in EVIDENCE:
            raise ValueError(f"invalid category: {key}")
        if "task" in case and case["task"] not in TASKS:
            raise ValueError(f"unknown task: {key}")
        if not re.fullmatch(r"[a-z]{2,3}(?:-[a-zA-Z0-9]{2,8})*", case["source_language"]):
            raise ValueError(f"invalid source language: {key}")
        if "original" in case and "excerpt" in case:
            raise ValueError(f"choose full original or excerpt: {key}")
        if "original" in case:
            checked_prompt(case["original"])
            normalized = " ".join(case["original"].casefold().split())
            if normalized in prompts:
                raise ValueError(f"duplicate original prompt: {key}")
            prompts.add(normalized)
        if "excerpt" in case:
            checked_text(case["excerpt"])
        checked_text(case["title"])
        checked_text(case["summary"])
        if "preview" in case and len(checked_text(case["preview"])) > PREVIEW_MAX_LENGTH:
            raise ValueError(f"keep the README preview to {PREVIEW_MAX_LENGTH} characters: {key}")
        if "significance" in case:
            checked_text(case["significance"])
        if "prompt_idea" in case:
            checked_text(case["prompt_idea"])
        if "followup" in case:
            checked_url(case["followup"]["url"])
            checked_text(case["followup"]["label"])
        if "result" in case:
            result = case["result"]
            checked_url(result["url"])
            checked_text(result["label"])
            if "video" in result:
                checked_url(result["video"])
            if "github_video" in result:
                if not result.get("video"):
                    raise ValueError(f"missing original video source: {key}")
                checked_attachment(result["github_video"])
            if "video_seconds" in result:
                seconds = result["video_seconds"]
                if not result.get("video") or type(seconds) is not int or seconds <= 0:
                    raise ValueError(f"video_seconds needs a video and a positive whole number: {key}")
            if "image" in result:
                image = result["image"]
                if re.fullmatch(r"data/previews/[a-z0-9-]+\.(?:jpg|png|webp)", image):
                    if not (ROOT / image).is_file():
                        raise ValueError(f"missing case preview: {image}")
                else:
                    checked_url(image)
                if "alt" in result:
                    checked_text(result["alt"])
                if "image_link" in result:
                    checked_url(result["image_link"])
                if "image_width" in result:
                    width = result["image_width"]
                    if type(width) is not int or width < 1:
                        raise ValueError(f"expected a positive image width: {key}")
                if "image_size" in result:
                    size = result["image_size"]
                    if not isinstance(size, list) or len(size) != 2 or any(type(px) is not int or px < 1 for px in size):
                        raise ValueError(f"expected the original image width and height: {key}")
            if "quote" in result:
                checked_text(result["quote"])
        if source in sources:
            raise ValueError(f"repeated source (extend the existing entry): {key}")
        sources.add(source)
        ids.add(key)
        reports = set()
        for report in case.get("reuse", []):
            checked_url(report["url"])
            checked_text(report["author"])
            checked_text(report["summary"])
            if "result_url" in report:
                checked_url(report["result_url"])
            if "result_label" in report:
                checked_text(report["result_label"])
            if report["url"] in reports:
                raise ValueError(f"duplicate reader report: {key}")
            reports.add(report["url"])


def tags_for(case, facet):
    if facet == "interest":
        return case["interests"]
    if facet == "resource":
        tags = list(case["resources"])
        if case.get("reuse"):
            tags.append("remix")
        if case.get("result", {}).get("github_video"):
            tags.append("video")
        return tags
    if facet == "prompt":
        return [key for key in PROMPTS if key in case]
    field = "group" if facet == "pattern" else facet
    return [case[field]] if field in case else []


def html_link(label, url):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def image_tag(result, max_width=MEDIA_MAX_WIDTH, max_height=MEDIA_MAX_HEIGHT, *, align_right=False):
    image = escape(result["image"], quote=True)
    alt = escape(result.get("alt", result["label"]), quote=True)
    preferred_width = min(result.get("image_width", max_width), max_width)
    original_width, original_height = result["image_size"]
    scale = min(1, preferred_width / original_width, max_height / original_height)
    width = max(1, round(original_width * scale))
    height = max(1, round(original_height * scale))
    alignment = ' align="right"' if align_right else ""
    return f'<img src="{image}" alt="{alt}" width="{width}" height="{height}"{alignment}>'


def source_credit(record):
    url = record["url"]
    author = record["author"]
    if urlsplit(url).hostname in {"x.com", "www.x.com", "twitter.com", "www.twitter.com"}:
        account = re.search(r"(?<!\w)@[a-zA-Z0-9_]{1,15}\b", author)
        if account:
            author = account.group()
        else:
            handle = post_parts(url)["handle"]
            if handle.lower() in {"i", "i/web"}:
                raise ValueError(f"provide the author's @handle for this X permalink: {url}")
            author = "@" + handle
    return html_link(author, url)


def case_item(case):
    title = escape(case["title"])
    lead = (f'- <a id="case-{case["id"]}"></a><strong>{title}</strong>'
            f' ·&nbsp;{source_credit(case)}<br>')
    significance = case.get("significance", case["summary"])
    preview = case.get("preview") or shorten(significance, width=PREVIEW_MAX_LENGTH, placeholder="…")
    result = case.get("result", {})
    video = result.get("video")
    image = result.get("image") if not video else None
    result_url = result.get("url")
    image_source = result.get("image_link", result_url) if image else None
    original_photos = case["url"] + "/photo/"
    lines = [lead + escape(preview), ""]
    actions = []
    if result.get("github_video"):
        # GitHub replaces the video with its native player and sizes block anchors to their contents.
        attachment = escape(result["github_video"], quote=True)
        lines += [f'  <div><a id="media-{case["id"]}"><div>'
                  f'<video src="{attachment}" controls></video></div></a></div>', ""]
    elif video:
        actions.append(html_link("Watch video", video))
    elif image:
        if "image_size" in result:
            lines += ["  " + image_tag(result), ""]
        else:
            actions.append(html_link("Open image", image))
    if result_url and result_url not in {video, image, case["url"]}:
        actions.append(html_link(result["label"], result_url))
    details = [f"<p>{' · '.join(actions)}</p>"] if actions else []
    if "original" in case:
        details += ["<p><strong>Full prompt</strong></p>", f'<pre><code>{escape(case["original"])}</code></pre>']
    elif "excerpt" in case:
        details += ["<p><strong>Prompt excerpt</strong></p>", f'<blockquote>{escape(case["excerpt"])}</blockquote>']
    for note in dict.fromkeys((significance, case["summary"])):
        if note != preview:
            details.append(f'<p>{escape(note)}</p>')
    if result.get("quote"):
        details.append(f'<blockquote>{escape(result["quote"])}</blockquote>')
    if case.get("followup"):
        link = case["followup"]
        details.append(f'<p>{html_link(link["label"], link["url"])}</p>')
    if image_source and image_source not in {image, result_url, case["url"]}:
        if not image_source.startswith(original_photos):
            details.append(f'<p>{html_link("See the source of this image", image_source)}</p>')
    for report in case.get("reuse", []):
        credit = source_credit(report)
        more = " · " + html_link(report.get("result_label", "Open result"), report["result_url"]) if "result_url" in report else ""
        details.append(f'<p>{escape(report["summary"])} · {credit}{more}</p>')
    credit = case["source_date"]
    if result.get("github_video") and video != case["url"]:
        credit += f' · {html_link("Original video", video)}'
    details.append(f'<p>{credit}</p>')
    lines += ["  <details>", "  <summary>More details</summary>", ""]
    for block in details:
        lines += ["  " + line if line else "" for line in block.split("\n")]
        lines.append("")
    lines += ["  </details>", ""]
    return lines


def featured_cases(cases):
    by_id = {case["id"]: case for case in cases}
    featured = [by_id[case_id] for case_id in FEATURED_CASES if case_id in by_id]
    # Fill gaps when a featured case ages out of the catalogue.
    if len(featured) < len(FEATURED_CASES):
        recent = sorted(
            (case for case in cases if case["id"] not in FEATURED_CASES and case["evidence"] == "artifact"),
            key=lambda case: case["source_date"],
            reverse=True,
        )
        featured.extend(recent[:len(FEATURED_CASES) - len(featured)])

    lines = []
    preview = next((case for case in featured if "image_size" in case.get("result", {})), None)
    if preview:
        lines += [image_tag(preview["result"], 180, 160, align_right=True), ""]
    for case in featured:
        lines.append("- " + html_link(case["title"], f'#case-{case["id"]}'))
    if featured:
        lines.append("")
    return lines


def case_index(label, cases):
    lines = [f"<details><summary>{escape(label)} ({len(cases)})</summary>", "<ul>"]
    for case in cases:
        link = html_link(case["title"], f'#case-{case["id"]}')
        lines.append(f"<li>{link}</li>")
    return lines + ["</ul></details>"]


def navigation(cases):
    lines = case_index("Quick scan · All titles", cases)
    lines += ["", "<table>", "<thead><tr><th>Explore by interest</th><th>Find something to try</th></tr></thead>",
              "<tbody><tr>"]
    for facet in ("interest", "resource"):
        lines.append('<td valign="top">')
        for tag, label in FACETS[facet].items():
            matches = [c for c in cases if tag in tags_for(c, facet)]
            if matches:
                lines += case_index(label, matches)
        lines.append("</td>")
    return lines + ["</tr></tbody></table>", ""]


def render(cases):
    submit = ISSUES + "?template=case.yml"
    lines = ["# Awesome Insane Prompts", "",
             "**Discover things you didn’t know you could do with AI.** See real experiments, demos and original posts.", ""]
    cases = sorted(cases, key=lambda c: (c["added_on"], c["source_date"]), reverse=True)
    if cases:
        lines += ["### Editor’s picks", ""]
        lines += featured_cases(cases)
        lines += navigation(cases)
    lines += ['<a id="cases"></a>', "", "## All cases", ""]
    if not cases:
        lines += ["No current cases.", ""]
    for case in cases:
        lines += case_item(case)
    lines += ["## Contribute", "",
              f"Seen an experiment that made you think, “I could use AI for that”? [Share the case]({submit}). Link the author’s X post from the past two weeks. Show the new use or workflow with a demo, a comparison, or a specific failure. For a rerun, link the entry and show what changed. Cases stay listed for three months from the original post.", "",
              f"[Suggest a correction]({ISSUES}) · [Case data](data/cases.json)"]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--prune", action="store_true", help="remove cases older than three calendar months and refresh the directory")
    parser.add_argument("--date", type=date.fromisoformat, help="scheduled Singapore date for pruning and new cases")
    parser.add_argument("--base", metavar="GIT_REF", help="check newly admitted X posts against the current discovery window")
    parser.add_argument("--filter", action="append", default=[], metavar="FACET=TAG",
                        help="list matching cases in a clone, for example --filter task=learn --filter pattern=explain")
    args = parser.parse_args()
    path = ROOT / "data/cases.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    now = datetime.now(SGT)
    day = args.date or now.date()
    if day > now.date():
        parser.error("cannot use a future schedule date")
    removed = []
    if args.prune:
        if args.filter:
            parser.error("--filter cannot be used with --prune")
        active = []
        for case in cases:
            original_date = post_time(int(post_parts(case["url"])["id"])).date()
            if day > keep_through(original_date):
                removed.append(case)
            else:
                active.append(case)
        cases = active
    validate(cases, now, day)
    if args.base:
        before = json.loads(subprocess.check_output(["git", "show", f"{args.base}:data/cases.json"], cwd=ROOT))
        originals = {c["id"]: c["url"] for c in before}
        for case in cases:
            if args.date and case["id"] not in originals and case["added_on"] != day.isoformat():
                raise ValueError(f"added_on must match the scheduled date {day}: {case['id']}")
            if originals.get(case["id"]) != case["url"]:
                recent_post(case["url"], scheduled_end(day, now), admission_days(case, day))
    if args.filter:
        if args.check:
            parser.error("--filter cannot be used with --check")
        filters = []
        for item in args.filter:
            facet, _, tag = item.partition("=")
            if tag not in FACETS.get(facet, {}):
                choices = ", ".join(f"{name}={value}" for name, values in FACETS.items() for value in values)
                parser.error(f"unknown filter {item!r}. Choose from {choices}")
            filters.append((facet, tag))
        for case in cases:
            if all(tag in tags_for(case, facet) for facet, tag in filters):
                print(case["id"], case["title"], case["url"], sep="\t")
        return
    page = ROOT / "README.md"
    content = render(cases)
    if args.check:
        if not page.exists() or page.read_text(encoding="utf-8") != content:
            raise SystemExit("refresh README.md with scripts/render.py")
    else:
        page.write_text(content, encoding="utf-8")
        if removed:
            # Remove only the expired cases' own previews. Shared images stay with their remaining cases.
            referenced = {c.get("result", {}).get("image") for c in cases}
            for case in removed:
                image = case.get("result", {}).get("image", "")
                if image not in referenced and re.fullmatch(r"data/previews/[a-z0-9-]+[.](?:jpg|png|webp)", image):
                    (ROOT / image).unlink(missing_ok=True)
                print("Expired:", case["id"])
            path.write_text(json.dumps(cases, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(cases)} cases")


if __name__ == "__main__":
    main()
