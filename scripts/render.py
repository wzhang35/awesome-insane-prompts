"""Build the source-language catalogue from data/cases.json."""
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
    "create": "Writing & making things",
    "learn": "Learning & teaching",
    "work": "Product & knowledge work",
    "build": "Software & model evaluation",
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


def prompt_block(prompt):
    # Preserve literal code and paragraph breaks in the text readers copy.
    longest = max((len(run) for run in re.findall(r"`+", prompt)), default=0)
    fence = "`" * max(3, longest + 1)
    return [fence + "text", prompt, fence, ""]


def featured_lines(cases):
    selected = [c for c in cases if c.get("featured")]
    if not selected:
        return []
    lines = ["## See the results", "",
             "| Case | From the original work |",
             "| --- | --- |"]
    for c in selected:
        result = c["result"]
        label = result["label"].replace("|", "&#124;")
        detail = f"[{label}]({result['url']})"
        if result.get("image"):
            picture = f'<img src="{escape(result["image"], quote=True)}" alt="{escape(label, quote=True)}" width="175">'
            detail = f"[{picture}]({result['url']})<br>" + detail
        elif result.get("quote"):
            snippet = result["quote"].replace("|", "&#124;")
            detail = f"“{snippet}”<br>" + detail
        title = case_link(c).replace("|", "&#124;")
        author = c["author"].replace("|", "&#124;")
        lines.append(f"| {title}<br>{author} | {detail} |")
    return lines + [""]


def render(cases):
    submit = ISSUES + "?template=case.yml"
    lines = ["# Awesome Insane Prompts", "",
             "Real cases of people asking AI to do something unexpected, with original sources and reported outcomes. Selected cases include a prompt idea from the editors for you to test on your own task. Quotes and results stay in their original languages.", "",
             f"[Browse by task](#browse-by-task) · [Share a case or a result / 投稿或反馈]({submit})", ""]
    latest = max((c.get("added_on", "") for c in cases), default="")
    count = f"{len(cases)} cases"
    lines += [count + (f" · Latest addition {latest}" if latest else ""), ""] + featured_lines(cases)
    lines += ["## Browse by task", ""]
    for task, label in TASKS.items():
        items = [c for c in cases if c.get("task") == task]
        if items:
            lines.append(f"- **{label}** · " + " / ".join(case_link(c) for c in items))
    lines += ["", " · ".join(f"[{label}](#group-{group})" for group, label in GROUPS.items()
                             if any(c["group"] == group for c in cases)), ""]
    for group, label in GROUPS.items():
        items = [c for c in cases if c["group"] == group]
        if not items:
            continue
        lines += [f'<a id="group-{group}"></a>', "", "## " + label, ""]
        for c in items:
            lines += [f'<a id="case-{c["id"]}"></a>', "", "### " + c["title"], "", c["summary"], ""]
            refs = [f"[{c['author']}]({c['url']})", EVIDENCE[c["evidence"]], c["source_language"]]
            if c.get("source_date"):
                refs.append(c["source_date"])
            lines += [" · ".join(refs), ""]
            if c.get("result"):
                result = c["result"]
                if result.get("quote"):
                    lines += [f'> {result["quote"]}', ""]
                lines += [f'[{result["label"]}]({result["url"]})', ""]
            if c.get("followup"):
                followup = c["followup"]
                lines += [f'[{followup["label"]}]({followup["url"]})', ""]
            if c.get("prompt_idea"):
                label = "问法线索" if c["source_language"].split("-")[0] == "zh" else "Prompt idea"
                lines += [f"**{label}** · {c['prompt_idea']}", ""]
            if c.get("original"):
                lines += ["**Original prompt**", ""] + prompt_block(c["original"])
            elif c.get("excerpt"):
                lines += [f'Original excerpt · “{c["excerpt"]}”', ""]
            for report in c.get("reuse", []):
                line = f"Reuse report · [{report['author']}]({report['url']}) · {report['summary']}"
                if "result_url" in report:
                    line += f" [Open the result]({report['result_url']})"
                lines += [line, ""]
    lines += ["## Contribute", "",
              "To test a prompt idea, try it on a task you already have. For a comparison, use the same input and model and change one part of the request. Note what changed in the result and where the idea fell short.", "",
              f"Tried a case? [Open a GitHub issue]({submit}) with the case link, what you asked and what happened. A short excerpt, screenshot or link to your public write-up works. Failed attempts are welcome.", "",
              "The daily review checks submissions against their sources. Selected reports are credited and linked under the original case. Use the same form to suggest a new case.", "",
              f"[Correct a credit or request removal]({ISSUES}) · [Catalogue data](data/cases.json)"]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cases = json.loads((ROOT / "data/cases.json").read_text(encoding="utf-8"))
    validate(cases)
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
