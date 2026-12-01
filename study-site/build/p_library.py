#!/usr/bin/env python3
"""Build library.html — a categorised directory of every PDF in the site."""
import sys, pathlib, json, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import page, note, filter_bar
from pdfinfo import load as load_pdfinfo

INFO = load_pdfinfo()
SEEN = set()


def take(names, desc=""):
    out = []
    for n in names:
        if n in INFO and n not in SEEN:
            out.append((n, desc))
            SEEN.add(n)
    return out


def match(pattern, desc=""):
    rx = re.compile(pattern)
    return take([n for n in sorted(INFO) if rx.match(n)], desc)


YEARED = r"-20(18|20|21|22)\.pdf$"

SECTIONS = [
    ("試卷與官方解答",
     "呢三樣係一定要印出嚟、並且讀到爛嘅。",
     match(r"^(final|midterm)-") + match(r"^hw-1-solutions-graph")),

    ("你自己嘅功課，同官方解答",
     "你提交咗嘅作品、批改員嘅評語，同埋標準答案並排對照。",
     match(r"^my-hw") + match(r"^hw-\d-solutions\.pdf$")),

    ("講義 — 2025–26 學年",
     "吳志光博士自己嘅講義。呢度頭條網站所有內容嘅根本來源。",
     match(r"^lec-ch\d\d(-TORA)?\.pdf$")
     + take(["lec-ch02-TORA.pdf"], "課堂用嘅 TORA 教科書節錄")
     + match(r"^lec-ch0[0-6]\.pdf$")),

    ("講義 — 較早年版本",
     "可以當做額外練習：數學內容一樣，只係符號同例題唔同。"
     "留意 <em>2018 年講義嘅第 4 章係動態規劃</em>、<em>第 5 章係馬爾可夫鏈</em> — "
     "呢兩章喺歷屆終期試冇考過，但考試章程係 “Scope: All materials”，一樣要溫。",
     match(r"^lec-ch\d\d-" + YEARED.replace(r"\.pdf$", r"") + r"\.pdf$")
     + match(r"^lec-ch05b-")
     + match(r"^lec-ch03-nlp-combined")),

    ("教程 — 現行系列",
     "十一份教程，每份一個主題，次序同課程進行嘅次序一致。",
     match(r"^tut-\d\d\.pdf$")),

    ("教程 — 較早年版本",
     "主題一樣，但係不同助教。可以當做睇多一種解答風格。",
     match(r"^tut-\d\d-20\d\d\.pdf$")
     + match(r"^tut-04-solutions\.pdf$", "教程 4 解答")),

    ("手寫教程解答",
     "手寫解答嘅掃描本 —— 適合學習“人喺答題簿上實際會點樣寫”。",
     match(r"^tut-\d\d-handwritten-", "手寫掃描本")),

    ("作業 — 較早年份",
     "每年五份作業，儲咗好幾年。每條作業題其實都係舊試卷題改裝嘅。",
     match(r"^hw-\d-(alt)?\.pdf$")
     + match(r"^hw-\d-20\d\d\.pdf$")
     + match(r"^hw-\d-solutions-20\d\d.*\.pdf$")
     + match(r"^hw-2-sectionA-solutions")),

    ("同學提交嘅作業",
     "班上面同學嘅掃描提交檔，留作參考。",
     match(r"^submitted-", "掃描提交檔")),
]

parts = ["""
<div class="masthead">
  <p class="masthead__eyebrow">參考</p>
  <h1>PDF 資料庫</h1>
  <p class="masthead__lede">
    課程開出過嘅所有文件，集中喺一處 — 五個年份嘅講義、每年十一份教程、
    每份作業連解答、三份試卷，同埋你自己被批改過嘅作品。
  </p>
</div>

<div class="note note--key">
  <p class="note__label">點樣用</p>
  <p style="margin:0">
    試卷同現行講義就印低帶住。其餘嘅留喺手機同電腦，直到你做完網站上面
    對應嗰章嘅筆記為止。如果你唔開講義就可以憑記憶重做出成套方法，
    你就準備好咗。
  </p>
</div>
"""]

parts.append(filter_bar("搜尋檔名或說明…  例如“lecture”、“hw-3”、“solution”、“handwritten”"))

total = 0
for title, blurb, rows in SECTIONS:
    if not rows:
        continue
    total += len(rows)
    parts.append(f'<div class="rule">{title}</div>')
    parts.append(f'<p class="section-lede">{blurb}</p>')
    body = []
    for name, desc in rows:
        meta = INFO[name]
        d = f'<span class="doc__d">{desc}</span>' if desc else ""
        body.append(
            f'<a class="doc" data-ff="{name} {desc}" href="assets/pdf/{name}" '
            f'target="_blank" rel="noopener">'
            f'<span class="doc__icon">PDF</span>'
            f'<span><span class="doc__t">{name}</span> {d}'
            f'<span class="doc__meta">{meta["pages"]} pp · {meta["kb"]} KB</span></span></a>'
        )
    parts.append('<div class="docs">' + "\n".join(body) + "</div>")

left = sorted(n for n in INFO if n not in SEEN)
if left:
    total += len(left)
    parts.append('<div class="rule">其他一切</div><div class="docs">' + "\n".join(
        f'<a class="doc" data-ff="{n}" href="assets/pdf/{n}" target="_blank" rel="noopener">'
        f'<span class="doc__icon">PDF</span><span><span class="doc__t">{n}</span>'
        f'<span class="doc__meta">{INFO[n]["pages"]} pp · {INFO[n]["kb"]} KB</span></span></a>'
        for n in left) + "</div>")

parts.append(f"""
<div class="note note--key">
  <p class="note__label">收錄範圍</p>
  <p style="margin:0">
    已列出 {total} 份，資料夾一共有 {len(INFO)} 份 — 每一份 PDF 都喺度。
    萬一兩份文件嘅文字內容完全相同，就只列出較清晰嗰份，
    但兩份都仲喺資料夾入面。
  </p>
</div>

<div class="note note--key">
  <p class="note__label">返去考試</p>
  <p style="margin:0">
    <a href="index.html">主頁</a> ·
    <a href="exam-day.html">考試日須知</a> ·
    <a href="exam-final-2526.html">2526 逐題解</a> ·
    <a href="past-papers.html">歷屆試卷</a> ·
    <a href="formulas.html">公式速查表</a>
  </p>
</div>
""")

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "library.html"
    out.write_text(page(
        slug="library.html",
        title="PDF 資料庫",
        crumb=f"<b>資料庫</b> · 全部 {len(INFO)} 份課程 PDF",
        body="\n".join(parts),
    ), encoding="utf-8")
    print("wrote", out, "—", total, "listed of", len(INFO))
