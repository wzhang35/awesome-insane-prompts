"""Build both catalogues from data/cases.json; --check verifies a clean render."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "challenge": ("Set an unusual constraint", "换一个约束"),
    "make": ("Ask for a working artifact", "多要一件成品"),
    "ask": ("Let the AI take the other seat", "和 AI 交换角色"),
    "explain": ("Make the process visible", "看见中间过程"),
}
EVIDENCE = {
    "artifact": ("Published example", "公开作品"),
    "exchange": ("Conversation shown", "公开对话"),
    "account": ("Author's account", "作者实录"),
    "template": ("Published method", "公开方法"),
}


def validate(cases):
    if not isinstance(cases, list) or not cases:
        raise ValueError("catalogue must contain cases")
    ids, sources, asks = set(), set(), set()
    for case in cases:
        key, url = case["id"], case["url"]
        if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", key) or key in ids:
            raise ValueError(f"invalid or duplicate ID: {key}")
        link = urlsplit(url)
        if link.scheme != "https" or not link.hostname or link.username or link.password or re.search(r"[\s()<>]", url):
            raise ValueError(f"invalid source: {url}")
        if case["group"] not in GROUPS or case["evidence"] not in EVIDENCE or not case["author"].strip():
            raise ValueError(f"invalid attribution or category: {key}")
        for lang in ("en", "zh"):
            entry = case[lang]
            for field in ("title", "ask", "observed"):
                val = entry[field]
                if not val.strip() or "\n" in val or "<" in val or ">" in val:
                    raise ValueError(f"invalid {key}/{lang}/{field}")
            normalized = " ".join(entry["ask"].casefold().split())
            if normalized in asks:
                raise ValueError(f"duplicate prompt: {key}")
            asks.add(normalized)
        source = (link.hostname.lower(), link.path.rstrip("/"), link.query, link.fragment)
        if source in sources:
            raise ValueError(f"repeated source (extend the existing entry): {key}")
        sources.add(source)
        ids.add(key)


def render(cases, lang):
    zh = lang == "zh"
    lines = ["# Awesome Insane Prompts", "", "[English](README.md) · [简体中文](README.zh-CN.md)", ""]
    lines += (["一张画能当游戏规则吗？把词云算法做成可以暂停的动画，会看见什么？这里收集人们在真实任务里换个问法的尝试。",
               "", "每条都有原始出处、来源实际展示的结果，以及一段可以改用的问法。框内的提示词是本站改写；标明的原话节选保留原语言。"] if zh else
              ["Can a painting supply the rules for a video game? What would you see if you could pause a word-cloud algorithm halfway through? These are real attempts to ask more of AI.",
               "", "Each entry includes a source, what it actually shows, and a prompt to adapt. Blockquotes are our rewrites. Short excerpts labeled as originals retain the source language."])
    lines += ["", "## " + (f"从这 {len(cases)} 个案例开始" if zh else f"Explore {len(cases)} cases"), ""]
    for group, labels in GROUPS.items():
        items = [c for c in cases if c["group"] == group]
        if items:
            lines.append(f"- [{labels[zh]}](#group-{group}) · " + " / ".join(f"[{c[lang]['title']}](#case-{c['id']})" for c in items))
    for group, labels in GROUPS.items():
        items = [c for c in cases if c["group"] == group]
        if not items:
            continue
        lines += ["", f'<a id="group-{group}"></a>', "", "## " + labels[zh]]
        for case in items:
            entry = case[lang]
            lines += ["", f'<a id="case-{case["id"]}"></a>', "", "### " + entry["title"], ""]
            if case.get("excerpt"):
                lines += [("原话节选" if zh else "Original excerpt") + f' · “{case["excerpt"]}”', ""]
            lines += ["> " + entry["ask"], "", entry["observed"], "",
                      EVIDENCE[case["evidence"]][zh] + f' · [{case["author"]}]({case["url"]})']
    lines += ["", "## " + ("提交案例" if zh else "Suggest a case"), "",
              ("[提交原始链接](https://github.com/wzhang35/awesome-insane-prompts/issues/new)，附上具体问法和原帖展示的结果。复用过某条的话，也欢迎贴上你的改动和结果。"
               if zh else "[Send the original source](https://github.com/wzhang35/awesome-insane-prompts/issues/new), the request, and whatever result the author shares. If you tried a case yourself, include what you changed and what happened."),
              "", "[JSON](data/cases.json)"]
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
