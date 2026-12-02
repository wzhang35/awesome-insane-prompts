"""Render and browse the case catalogue."""
import argparse
import json
import re
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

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


def validate(cases):
    if not isinstance(cases, list) or not cases:
        raise ValueError("catalogue must contain cases")
    ids, sources, prompts = set(), set(), set()
    for case in cases:
        key = case["id"]
        if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", key) or key in ids:
            raise ValueError(f"invalid or duplicate ID: {key}")
        link = checked_url(case["url"])
        checked_text(case["author"])
        if case["group"] not in GROUPS or case["evidence"] not in EVIDENCE:
            raise ValueError(f"invalid category: {key}")
        if "task" in case and case["task"] not in TASKS:
            raise ValueError(f"unknown task: {key}")
        if not re.fullmatch(r"[a-z]{2,3}(?:-[a-zA-Z0-9]{2,8})*", case["source_language"]):
            raise ValueError(f"invalid source language: {key}")
        for field in ("added_on", "source_date"):
            if field in case:
                date.fromisoformat(case[field])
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
                checked_url(result["image"])
            if "quote" in result:
                checked_text(result["quote"])
        if case.get("featured") and ("result" not in case or case["evidence"] == "template"):
            raise ValueError(f"featured case needs a visible outcome: {key}")
        source = (link.hostname.lower(), link.path.rstrip("/"), link.query, link.fragment)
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


def prompt_block(prompt):
    # Preserve literal code and paragraph breaks in the text readers copy.
    longest = max((len(run) for run in re.findall(r"`+", prompt)), default=0)
    fence = "`" * max(3, longest + 1)
    return [fence + "text", prompt, fence, ""]


def featured_lines(cases):
    selected = [c for c in cases if c.get("featured")][:4]
    if not selected:
        return []
    lines = ['<a id="see-the-results"></a>', "", "## Featured cases", ""]
    previews = [c for c in selected if c["result"].get("image")]
    if previews:
        titles, images, links = [], [], []
        for case in previews:
            result = case["result"]
            label = result["label"].replace("|", "&#124;")
            photo = f'<img src="{escape(result["image"], quote=True)}" alt="{escape(label, quote=True)}" height="220">'
            titles.append(case_link(case).replace("|", "&#124;"))
            images.append(f"[{photo}](#case-{case['id']})")
            links.append(f"[{label}]({result['url']})")
        lines += ["| " + " | ".join(row) + " |"
                  for row in (titles, [":---:"] * len(titles), images, links)]
        lines.append("")
    for case in selected:
        result = case["result"]
        if not result.get("image"):
            lines.append(f"- **{case_link(case)}** · [{result['label']}]({result['url']})")
    return lines + [""]


def render(cases):
    submit = ISSUES + "?template=case.yml"
    lines = ["# Awesome Insane Prompts", "",
             "**Unexpected AI requests and what happened when people tried them.**", "",
             f"[Browse {len(cases)} cases by task](#browse-by-task) · [Browse by tag](#browse-by-tag) · [Submit a case]({submit})", ""]
    lines += featured_lines(cases)
    lines += ["## Browse by task", ""] + tag_index(cases, "task")
    lines += ["## Cases", ""]
    for group, label in GROUPS.items():
        items = [c for c in cases if c["group"] == group]
        if not items:
            continue
        lines += [f'<a id="group-{group}"></a>', "", "### " + label, ""]
        for c in items:
            lines += [f'<a id="case-{c["id"]}"></a>', "", "#### " + c["title"], "", c["summary"], ""]
            refs = [f"[{c['author']}]({c['url']})"]
            if c.get("result"):
                result = c["result"]
                refs.append(f"[{result['label']}]({result['url']})")
                if result.get("quote"):
                    lines += [f'> {result["quote"]}', ""]
            if c.get("followup"):
                followup = c["followup"]
                refs.append(f'[{followup["label"]}]({followup["url"]})')
            lines += [" · ".join(refs), ""]
            if c.get("prompt_idea"):
                lines += [f"**What to try** · {c['prompt_idea']}", ""]
            if c.get("original"):
                lines += ["<details><summary>Original prompt</summary>", ""] + prompt_block(c["original"])
                lines += ["</details>", ""]
            elif c.get("excerpt"):
                lines += ["<details><summary>Prompt excerpt</summary>", "",
                          f'> {c["excerpt"]}', "", "</details>", ""]
            for report in c.get("reuse", []):
                line = f"Reuse report · [{report['author']}]({report['url']}) · {report['summary']}"
                if "result_url" in report:
                    line += f" [Open the result]({report['result_url']})"
                lines += [line, ""]
            tags = [f"[{labels[tag]}](#{tag_anchor(facet, tag)})"
                    for facet, labels in FACETS.items()
                    for tag in tags_for(c, facet)]
            lines += ["*Tags* · " + " · ".join(tags), ""]
    lines += ["## Browse by tag", "",
              "[Task](#browse-by-task) · [Prompt pattern](#cases) · [Evidence](#evidence) · [Prompt availability](#prompt-availability)", "",
              "### Evidence", ""] + tag_index(cases, "evidence")
    lines += ["### Prompt availability", ""] + tag_index(cases, "prompt")
    lines += ["<details><summary>Combine tags from a local clone</summary>", "",
              "```shell", "python3 scripts/render.py --filter task=learn --filter prompt=excerpt", "```", "",
              "</details>", ""]
    lines += ["## Contribute", "",
              f"[Submit a case or share a test]({submit}). Include what you asked, what happened and a link to the result. If you ran a comparison, include what you kept fixed.", "",
              f"[Suggest a correction]({ISSUES}) · [Case data](data/cases.json)"]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--filter", action="append", default=[], metavar="FACET=TAG",
                        help="list matching cases in a clone, for example --filter task=learn --filter prompt=excerpt")
    args = parser.parse_args()
    cases = json.loads((ROOT / "data/cases.json").read_text(encoding="utf-8"))
    validate(cases)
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
    print(f"{len(cases)} cases")


if __name__ == "__main__":
    main()
