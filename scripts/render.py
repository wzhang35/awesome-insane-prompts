"""Render and browse the case catalogue."""
import argparse
import json
import re
import subprocess
from datetime import date, datetime
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from collect import SGT, keep_through, post_parts, post_time, recent_post, window_start

ROOT = Path(__file__).resolve().parents[1]
ISSUES = "https://github.com/wzhang35/awesome-insane-prompts/issues/new"
TASKS = {
    "create": "Writing & creative work",
    "learn": "Learning & teaching",
    "work": "Product & knowledge work",
    "build": "Software & evaluation",
    "life": "Everyday life",
}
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
FACETS = {"task": TASKS, "pattern": GROUPS, "evidence": EVIDENCE, "prompt": PROMPTS}


def checked_text(value):
    if not isinstance(value, str) or not value.strip() or re.search(r"[\r\n<>]|\x60{3}", value):
        raise ValueError("expected a single line of plain text")
    return value


def checked_url(value):
    link = urlsplit(value)
    if link.scheme != "https" or not link.hostname or link.username or link.password or re.search(r'[\s()<>"\\]', value):
        raise ValueError(f"invalid public link: {value}")
    return link


def checked_prompt(value):
    if not isinstance(value, str) or not value.strip() or "\r" in value or "\x00" in value:
        raise ValueError("expected nonempty prompt text with LF line endings")


def validate(cases, now):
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
        if not window_start(added) <= published.date() <= added <= now.date():
            raise ValueError(f"case must be admitted within 14 days of the original: {key}")
        if now.date() > keep_through(published.date()):
            raise ValueError(f"expired X post: {key}. Run scripts/render.py --prune")
        checked_text(case["author"])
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
        if "prompt_idea" in case:
            checked_text(case["prompt_idea"])
        if "followup" in case:
            checked_url(case["followup"]["url"])
            checked_text(case["followup"]["label"])
        if "result" in case:
            result = case["result"]
            checked_url(result["url"])
            checked_text(result["label"])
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
            if "quote" in result:
                checked_text(result["quote"])
        if case.get("featured") and ("result" not in case or case["evidence"] == "template"):
            raise ValueError(f"featured case needs a visible outcome: {key}")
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
            if report["url"] in reports:
                raise ValueError(f"duplicate reader report: {key}")
            reports.add(report["url"])


def case_link(case):
    return f"[{case['title']}](#case-{case['id']})"


def tags_for(case, facet):
    if facet == "prompt":
        return [key for key in PROMPTS if key in case]
    field = "group" if facet == "pattern" else facet
    return [case[field]] if field in case else []


def tag_anchor(facet, tag):
    if facet == "pattern":
        return f"group-{tag}"
    return f"tag-{facet}-{tag.replace('_', '-')}"


def tag_index(cases, facet):
    lines = []
    for tag, label in FACETS[facet].items():
        matches = [case_link(case) for case in cases if tag in tags_for(case, facet)]
        if matches:
            lines += [f'<a id="{tag_anchor(facet, tag)}"></a>', "",
                      f"<details><summary><strong>{escape(label)}</strong> · {len(matches)}</summary>", ""]
            lines += [f"- {match}" for match in matches]
            lines += ["", "</details>", ""]
    return lines


def html_link(label, url):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def case_row(case):
    source = html_link(case["author"], case["url"])
    lines = ["<tr>", '<td valign="top">', f'<a id="case-{case["id"]}"></a>',
             f'<strong>{escape(case["title"])}</strong>']
    quote = case.get("original") or case.get("excerpt")
    if quote:
        first_line = quote.splitlines()[0]
        label = "Original prompt" if "original" in case else "Excerpt"
        if len(first_line) > 160:
            shortened = re.sub(r"\s+\S*$", "", first_line[:160]).rstrip()
            first_line = shortened or first_line[:160]
        if first_line != quote:
            first_line += "…"
            label = "Excerpt"
        lines.append(f'<p><em>{label}</em><br>“{escape(first_line)}”</p>')
    lines += [f'<p>{source}</p>', '</td>', '<td valign="top">']
    result = case.get("result", {})
    if "image" in result:
        image_url = escape(result["image"], quote=True)
        alt = escape(result.get("alt", result["label"]), quote=True)
        target = escape(result.get("image_link", result["url"]), quote=True)
        lines.append(f'<a href="{target}"><img src="{image_url}" alt="{alt}" height="136"></a>')
    lines.append(f'<p>{escape(case["summary"])}</p>')
    if result:
        lines.append(f'<p>{html_link(result["label"], result["url"])}</p>')
    notes = []
    if case.get("reuse"):
        notes.append("Reader results")
    if "original" in case:
        notes.append("Full prompt")
    if case.get("prompt_idea"):
        notes.append("What to try")
    notes.append("Tags")
    lines.append(f'<details><summary>{" · ".join(notes)}</summary>')
    if "original" in case:
        lines += ["<p><strong>Copy the original prompt</strong></p>",
                  f'<pre><code>{escape(case["original"])}</code></pre>']
    if "excerpt" in case and first_line != quote:
        lines.append(f'<p><em>Prompt excerpt</em><br>{escape(quote)}</p>')
    if result.get("quote"):
        lines.append(f'<blockquote>{escape(result["quote"])}</blockquote>')
    if case.get("prompt_idea"):
        lines.append(f'<p><strong>What to try</strong><br>{escape(case["prompt_idea"])}</p>')
    if case.get("followup"):
        followup = case["followup"]
        lines.append(f'<p>{html_link(followup["label"], followup["url"])}</p>')
    for report in case.get("reuse", []):
        credit = html_link(report["author"], report["url"])
        more = " " + html_link("Open the result", report["result_url"]) if "result_url" in report else ""
        lines.append(f'<p><strong>Reader result</strong> · {credit}<br>{escape(report["summary"])}{more}</p>')
    tags = [html_link(labels[tag], "#" + tag_anchor(facet, tag))
            for facet, labels in FACETS.items() for tag in tags_for(case, facet)]
    lines += ["<p>" + " · ".join(tags) + "</p>", "</details>", "</td>", "</tr>"]
    return lines


def render(cases):
    submit = ISSUES + "?template=case.yml"
    lines = ["# Awesome Insane Prompts", "",
             "**How far can a slightly delusional prompt take you?**", "",
             "A curated collection of recent experiments from X. See how people direct the work, what the models produce, and where they fall short.", "",
             f"[{len(cases)} cases](#cases) · [Browse by task](#browse-by-task) · [Browse by tag](#browse-by-tag) · [Submit a case]({submit})", "",
             "## Cases", ""]
    if not cases:
        lines += ["No current cases. New experiments are reviewed daily.", ""]
    for group, label in GROUPS.items():
        items = [c for c in cases if c["group"] == group]
        if not items:
            continue
        lines += [f'<a id="group-{group}"></a>', "", "### " + label, "", "<table>",
                  '<thead><tr><th align="left" width="44%">What they asked</th><th align="left" width="56%">What happened</th></tr></thead>',
                  "<tbody>"]
        for case in items:
            lines += case_row(case)
        lines += ["</tbody>", "</table>", ""]
    featured = [case_link(c) for c in cases if c.get("featured")]
    if featured:
        lines += ['<a id="see-the-results"></a>', "", "## Featured cases", "", " · ".join(featured), ""]
    lines += ["## Browse by task", ""] + tag_index(cases, "task")
    lines += ["## Browse by tag", "",
              "[Task](#browse-by-task) · [Prompt pattern](#cases) · [Evidence](#evidence) · [Prompt availability](#prompt-availability)", "",
              "### Evidence", ""] + tag_index(cases, "evidence")
    lines += ["### Prompt availability", ""] + tag_index(cases, "prompt")
    lines += ["<details><summary>Combine tags from a local clone</summary>", "",
              "```shell", "python3 scripts/render.py --filter task=learn --filter pattern=explain", "```", "",
              "</details>", ""]
    lines += ["## Contribute", "",
              f"[Submit a case or share a test]({submit}). Start with the author’s X post from the past two weeks. Link the result or the reply that made the idea worth trying. Cases stay in the collection for three months from the original post.", "",
              f"[Suggest a correction]({ISSUES}) · [Case data](data/cases.json)"]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--prune", action="store_true", help="remove cases older than three calendar months and refresh the directory")
    parser.add_argument("--base", metavar="GIT_REF", help="check newly admitted X posts against the current discovery window")
    parser.add_argument("--filter", action="append", default=[], metavar="FACET=TAG",
                        help="list matching cases in a clone, for example --filter task=learn --filter pattern=explain")
    args = parser.parse_args()
    path = ROOT / "data/cases.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    now = datetime.now(SGT)
    removed = []
    if args.prune:
        if args.filter:
            parser.error("--filter cannot be used with --prune")
        active = []
        for case in cases:
            original_date = post_time(int(post_parts(case["url"])["id"])).date()
            if now.date() > keep_through(original_date):
                removed.append(case)
            else:
                active.append(case)
        cases = active
    validate(cases, now)
    if args.base:
        before = json.loads(subprocess.check_output(["git", "show", f"{args.base}:data/cases.json"], cwd=ROOT))
        originals = {c["id"]: c["url"] for c in before}
        for case in cases:
            if originals.get(case["id"]) != case["url"]:
                recent_post(case["url"], now)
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
