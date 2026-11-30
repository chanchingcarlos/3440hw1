#!/usr/bin/env python3
"""檢查 study-site 全部 HTML 嘅結構同內部連結。

用法：python3 build/validate_html.py
輸出：HTML 結構問題數量、內部連結總數、斷鏈數量。
"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}


class Validator(HTMLParser):
    """檢查標籤有冇正確嵌套。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append((tag, self.getpos()))

    def handle_startendtag(self, tag, attrs):
        pass  # 自閉合標籤，唔使理

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"多咗個 </{tag}>（行 {self.getpos()[0]}）")
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t, p in self.stack[i + 1:]:
                    self.errors.append(
                        f"<{t}>（行 {p[0]}）未關閉，被 </{tag}> 關咗")
                del self.stack[i:]
                return
        self.errors.append(f"多咗個 </{tag}>（行 {self.getpos()[0]}）")


def check_page(path):
    html = open(path, encoding="utf-8").read()
    v = Validator()
    v.feed(html)
    v.close()
    for tag, pos in v.stack:
        v.errors.append(f"<{tag}>（行 {pos[0]}）到咗結尾都未關閉")

    links = []
    for m in re.finditer(r'(?:href|src)="([^"]+)"', html):
        url = m.group(1).strip()
        if url.startswith(("http://", "https://", "mailto:", "data:", "javascript:", "#")):
            continue
        links.append(url)
    return v.errors, links


def main():
    os.chdir(SITE)
    files = sorted(glob.glob("*.html"))
    total_errors = 0
    total_links = 0
    broken = []
    print(f"檢查 {len(files)} 個 HTML 檔案\n")
    for f in files:
        errors, links = check_page(f)
        total_links += len(links)
        for u in links:
            path = u.split("#")[0]
            if not path:
                continue
            if not os.path.exists(path):
                broken.append((f, u))
        if errors:
            total_errors += len(errors)
            print(f"  {f}: {len(errors)} 個問題")
            for e in errors[:8]:
                print(f"      {e}")
        else:
            print(f"  {f}: 結構正常（{len(links)} 條內部連結）")

    print()
    print("=" * 60)
    print(f"HTML 結構問題：{total_errors}")
    print(f"內部連結檢查：{total_links} 條，斷鏈 {len(broken)} 條")
    for f, u in broken:
        print(f"  斷鏈：{f} -> {u}")
    if total_errors or broken:
        return 1
    print("全部通過 ✓")
    return 0


if __name__ == "__main__":
    sys.exit(main())
