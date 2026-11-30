#!/usr/bin/env python3
"""文案審核：掃描已生成 HTML，檢查繁體中文排版規範。

檢查項目
  * 「」直角引號（必須用全形 “ ”）
  * emoji
  * 殘留 markdown 語法（**粗體**）
  * 半形逗號／句號夾喺中文之間
  * 殘留英文 UI label
  * 術語不一致（鬆弛／松弛、二元變數／二元指示變數…）
  * 重複 id、<img> 缺 alt

用法：python3 build/audit_content.py
"""
import glob
import html
import os
import re
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CORNER = re.compile(r"[「」]")
EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF"
    "\U0000FE0F\U0001F900-\U0001F9FF]")
MD_BOLD = re.compile(r"\*\*[^*\n]{2,60}\*\*")
EN_LABEL = re.compile(
    r"\b(Explore|Read more|View all|Learn more|Start now|Get started|"
    r"Continue|Search\.\.\.|Click here|Trusted by|Testimonials|Newsletter|"
    r"Subscribe|Copied|Loading\.\.\.|Skip to)\b")
HALF_COMMA = re.compile(r"[\u4e00-\u9fff],[ ]*[\u4e00-\u9fff]")
HALF_PERIOD = re.compile(r"[\u4e00-\u9fff]\.(?: |$)")
HALF_COLON = re.compile(r"[\u4e00-\u9fff]:(?: |$)")

# 術語一致性：key = 錯寫, value = 正確寫法
TERMS = {
    "松弛": "鬆弛",
    "二元指示變數": "二元變數",
    "二元变量": "二元變數",
    "最優值解": "最優解",
    "函数": "函數",
    "给出": "得出",
    "意味着": "意味住",
    "这里": "呢度",
    "看过": "睇過",
}

CHECKS = [
    ("直角引號 「」", CORNER, "count"),
    ("emoji", EMOJI, "count"),
    ("殘留 markdown **", MD_BOLD, "count"),
    ("英文 UI label", EN_LABEL, "count"),
    ("中文之間半形逗號", HALF_COMMA, "count"),
    ("中文之間半形句號", HALF_PERIOD, "count"),
    ("中文之間半形冒號", HALF_COLON, "count"),
]


def strip_tags(src):
    src = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", src, flags=re.S | re.I)
    src = re.sub(r"<[^>]+>", " ", src)
    return html.unescape(src)


def main():
    os.chdir(SITE)
    files = sorted(glob.glob("*.html"))
    total = 0
    counts = {name: 0 for name, _, _ in CHECKS}
    term_hits = {}

    for f in files:
        src = open(f, encoding="utf-8").read()
        text = strip_tags(src)
        issues = []
        for name, rx, _ in CHECKS:
            hits = rx.findall(text)
            if hits:
                counts[name] += len(hits)
                issues.append(f"{name} x{len(hits)}")
        for bad, good in TERMS.items():
            n = text.count(bad)
            if n:
                term_hits[f"{bad}→{good}"] = term_hits.get(f"{bad}→{good}", 0) + n
                issues.append(f"術語 {bad}→{good} x{n}")
        # duplicate ids
        ids = re.findall(r'id="([^"]+)"', src)
        dups = {i for i in ids if ids.count(i) > 1}
        if dups:
            issues.append(f"重複 id {sorted(dups)}")
            total += len(dups)
        # img without alt
        noalt = len(re.findall(r"<img(?![^>]*\salt=)[^>]*>", src))
        if noalt:
            issues.append(f"<img> 缺 alt x{noalt}")
            total += noalt
        if issues:
            total += sum(1 for i in issues if not i.startswith("術語"))
            print(f"  {f}")
            for i in issues:
                print(f"      - {i}")

    print()
    print("=" * 62)
    print("文案審核結果")
    print("=" * 62)
    for name, _, _ in CHECKS:
        print(f"  {name:24s}: {counts[name]}")
    if term_hits:
        print("  術語不一致:")
        for k, v in sorted(term_hits.items()):
            print(f"    {k} x{v}")
    print(f"\n  總問題數：{total}")
    print("文案審核通過" if total == 0 else "文案審核：需要修正")
    print("=" * 62)
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
