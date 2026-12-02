"""Build the English and Chinese catalogues from data/cases.json."""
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
    "create": ("Writing & making things", "写作与创作"),
    "learn": ("Learning & teaching", "学习与教学"),
    "work": ("Product & knowledge work", "产品与知识工作"),
    "build": ("Software & model evaluation", "软件与模型评测"),
    "life": ("Everyday life", "日常生活"),
}
GROUPS = {
    "challenge": ("Set an unusual constraint", "换一个约束"),
    "make": ("Ask for a working artifact", "多要一件成品"),
    "ask": ("Let the AI take the other seat", "和 AI 交换角色"),
    "explain": ("Make the process visible", "看见中间过程"),
}
EVIDENCE = {
    "artifact": ("Published example", "公开作品"),
    "exchange": ("Published conversation", "公开对话"),
    "account": ("Author's account", "作者实录"),
    "template": ("Published method", "公开方法"),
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
    ids, sources, asks = set(), set(), set()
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
        if "source_language" in case and not re.fullmatch(r"[a-z]{2,3}(?:-[a-zA-Z0-9]{2,8})*", case["source_language"]):
            raise ValueError(f"invalid source language: {key}")
        for field in ("added_on", "source_date"):
            if field in case:
                date.fromisoformat(case[field])
        if "original" in case and "excerpt" in case:
            raise ValueError(f"choose full original or excerpt: {key}")
        if "original" in case:
            checked_prompt(case["original"])
        if "excerpt" in case:
            checked_text(case["excerpt"])
        for lang in ("en", "zh"):
            entry = case[lang]
            for field in ("title", "observed"):
                checked_text(entry[field])
            checked_prompt(entry["ask"])
            if "input" in entry:
                checked_text(entry["input"])
            normalized = " ".join(entry["ask"].casefold().split())
            if normalized in asks:
                raise ValueError(f"duplicate prompt: {key}")
            asks.add(normalized)
        if "result" in case:
            result = case["result"]
            checked_url(result["url"])
            for lang in ("en", "zh"):
                checked_text(result[lang])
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


def case_link(case, lang):
    return f"[{case[lang]['title']}](#case-{case['id']})"


def prompt_block(prompt):
    # Preserve literal code and paragraph breaks in the text readers copy.
    longest = max((len(run) for run in re.findall(r"`+", prompt)), default=0)
    fence = "`" * max(3, longest + 1)
    return [fence + "text", prompt, fence, ""]


def featured_lines(cases, lang):
    zh = lang == "zh"
    selected = [c for c in cases if c.get("featured")]
    if not selected:
        return []
    lines = ["## " + ("先看结果" if zh else "See the results"), "",
             "| 案例与提示词 | 作者展示的结果 |" if zh else "| Case and prompt | From the original work |",
             "| --- | --- |"]
    for c in selected:
        result = c["result"]
        label = result[lang].replace("|", "&#124;")
        detail = f"[{label}]({result['url']})"
        if result.get("image"):
            picture = f'<img src="{escape(result["image"], quote=True)}" alt="{escape(label, quote=True)}" width="175">'
            detail = f"[{picture}]({result['url']})<br>" + detail
        elif result.get("quote"):
            snippet = result["quote"].replace("|", "&#124;")
            detail = f"“{snippet}”<br>" + detail
        title = case_link(c, lang).replace("|", "&#124;")
        author = c["author"].replace("|", "&#124;")
        lines.append(f"| {title}<br>{author} | {detail} |")
    return lines + [""]


def render(cases, lang):
    zh = lang == "zh"
    lines = ["# Awesome Insane Prompts", "", "[English](README.md) · [简体中文](README.zh-CN.md)", "",
             "一张画能变成什么游戏？作者不解释自己的用意，AI 能从书页里读出多少？这里收集真实任务中的大胆问法，每条都可以追到原始出处。"
             if zh else "What game could you make from a painting? How much of a writer’s intent could you read from a few pages? Explore unusual requests people have actually made of AI, with sources and prompts you can adapt.", ""]
    latest = max((c.get("added_on", "") for c in cases), default="")
    summary = f"{len(cases)} 个案例" if zh else f"{len(cases)} cases"
    if latest:
        summary += (" · 最近收录 " if zh else " · Latest addition ") + latest
    lines += [summary, ""] + featured_lines(cases, lang)
    lines += ["## " + ("按用途找案例" if zh else "Browse by task"), ""]
    for task, labels in TASKS.items():
        items = [c for c in cases if c.get("task") == task]
        if items:
            lines.append(f"- **{labels[zh]}** · " + " / ".join(case_link(c, lang) for c in items))
    lines += ["", " · ".join(f"[{label[zh]}](#group-{group})" for group, label in GROUPS.items()
                             if any(c["group"] == group for c in cases)), ""]
    for group, labels in GROUPS.items():
        items = [c for c in cases if c["group"] == group]
        if not items:
            continue
        lines += [f'<a id="group-{group}"></a>', "", "## " + labels[zh], ""]
        for c in items:
            entry = c[lang]
            lines += [f'<a id="case-{c["id"]}"></a>', "", "### " + entry["title"], "",
                      entry["observed"], ""]
            refs = [f"[{c['author']}]({c['url']})", EVIDENCE[c["evidence"]][zh]]
            if "source_language" in c:
                refs.append(("原文 " if zh else "Source in ") + c["source_language"].upper())
            if c.get("source_date"):
                refs.append(c["source_date"])
            if c.get("result") and c["result"]["url"] != c["url"]:
                refs.append(f"[{c['result'][lang]}]({c['result']['url']})")
            lines += [" · ".join(refs), ""]
            if c.get("original"):
                lines += ["**" + ("原始问法" if zh else "Original prompt") + "**", ""] + prompt_block(c["original"])
            elif c.get("excerpt"):
                lines += [("原话节选" if zh else "Original excerpt") + f' · “{c["excerpt"]}”', ""]
            if entry.get("input"):
                lines += [("**准备材料** " if zh else "**What to bring** ") + entry["input"], ""]
            lines += ["**" + ("可改用的问法" if zh else "Prompt to adapt") + "**", ""] + prompt_block(entry["ask"])
    submit = ISSUES + "?template=case.yml"
    lines += ["## " + ("投稿与纠错" if zh else "Contribute"), "",
              (f"[提交案例或复用结果]({submit})，附上原作者、具体问法和能看到的结果。"
               if zh else f"[Suggest a case or share a result]({submit}) with the author, request and what happened."),
              "", (f"[更正来源或申请移除]({ISSUES}) · [案例数据](data/cases.json)"
                   if zh else f"[Correct a credit or request removal]({ISSUES}) · [Catalogue data](data/cases.json)")]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cases = json.loads((ROOT / "data/cases.json").read_text(encoding="utf-8"))
    validate(cases)
    for lang, name in [("en", "README.md"), ("zh", "README.zh-CN.md")]:
        page = ROOT / name
        content = render(cases, lang)
        if args.check:
            if not page.exists() or page.read_text(encoding="utf-8") != content:
                raise SystemExit(f"refresh {name} with scripts/render.py")
        else:
            page.write_text(content, encoding="utf-8")
    print(f"{len(cases)} cases, two catalogues")


if __name__ == "__main__":
    main()
