"""Shared HTML shell, navigation and helpers for the SEEM3440 study site (繁體中文)."""

SITE = "SEEM3440 — 運籌學（二）溫習網站"

NAV = [
    ("開始", [
        ("主頁", "index.html", ""),
        ("考試日須知", "exam-day.html", "須知"),
        ("2526 終期試逐題解", "exam-final-2526.html", "5 題"),
        ("歷屆試卷", "past-papers.html", "3 份"),
    ]),
    ("講義第 2 章 — 整數規劃", [
        ("§2 建模", "ch2-ip.html", "建模"),
        ("§2 列舉與分支定界", "ch3-bnb.html", "B&B"),
    ]),
    ("講義第 3 章 — 非線性規劃", [
        ("§3.1 數學基礎", "ch0-background.html", "基礎"),
        ("§3.2 一維無約束", "ch4-nlp-1d.html", "線搜索"),
        ("§3.3 多維無約束", "ch5-nlp-nd.html", "下降法"),
        ("§3.4–3.5 約束最優化", "ch6-constrained.html", "KKT"),
    ]),
    ("今年評核內容 — 全範圍必溫", [
        ("動態規劃 + 馬爾可夫鏈 + MDP", "dpmk.html", "DP／MK"),
    ]),
    (    "參考", [
        ("公式速查表", "formulas.html", "必背"),
        ("術語對照表", "glossary.html", "EN＋中"),
        ("自測測驗", "quiz.html", "36 題"),
        ("PDF 資料庫", "library.html", "121 份"),
    ]),
    ("習題詳解", [
        ("五份作業逐步解", "hw-guide.html", "手算"),
    ]),
]

# 前後頁導航（放在頁尾）
PAGECHAIN = [
    ("index.html", "主頁"),
    ("exam-day.html", "考試日須知"),
    ("exam-final-2526.html", "2526 逐題解"),
    ("ch2-ip.html", "第 2 章 建模"),
    ("ch3-bnb.html", "第 2 章 B&B"),
    ("ch0-background.html", "第 3 章 §3.1 基礎"),
    ("ch4-nlp-1d.html", "第 3 章 §3.2 線搜索"),
    ("ch5-nlp-nd.html", "第 3 章 §3.3 下降法"),
    ("ch6-constrained.html", "第 3 章 §3.4–3.5 KKT"),
    ("dpmk.html", "2018 舊版 · DP／Markov／MDP"),
    ("formulas.html", "公式速查表"),
    ("glossary.html", "術語對照表"),
    ("quiz.html", "自測測驗"),
    ("hw-guide.html", "作業逐步解"),
    ("past-papers.html", "歷屆試卷"),
    ("library.html", "PDF 資料庫"),
]


def pagenav(current: str) -> str:
    """上一頁 / 下一頁 導航。"""
    hrefs = [h for h, _ in PAGECHAIN]
    if current not in hrefs:
        return ""
    i = hrefs.index(current)
    prev_html = next_html = ""
    if i > 0:
        h, t = PAGECHAIN[i - 1]
        prev_html = f'<a class="prev" href="{h}"><small>← 上一頁</small><strong>{t}</strong></a>'
    if i < len(PAGECHAIN) - 1:
        h, t = PAGECHAIN[i + 1]
        next_html = f'<a class="next" href="{h}"><small>下一頁 →</small><strong>{t}</strong></a>'
    if not (prev_html or next_html):
        return ""
    return f'<nav class="pagenav">{prev_html}{next_html}</nav>'


def nav_html(current: str) -> str:
    out = ['<nav class="rail__nav" aria-label="章節">']
    for group, items in NAV:
        out.append(f'<div class="rail__group">{group}</div>')
        for label, href, tag in items:
            cur = ' aria-current="page"' if href == current else ""
            n = f'<span class="n">{tag}</span>' if tag else ""
            out.append(f'<a href="{href}"{cur}>{label}{n}</a>')
    out.append("</nav>")
    return "\n".join(out)


# ------------------------------------------------------------------
#  章節頁頁首 eyebrow 嘅中英對照
#  考卷係英文，網站頁首亦應該先見到英文，再跟中文副標。
# ------------------------------------------------------------------
EYEBROW_EN = {
    "第 2 章 · 整數規劃 — 建模":
        "Chapter 2 · Integer Programming — Modelling",
    "第 2 章 · 整數規劃 — 列舉法與分支定界":
        "Chapter 2 · Integer Programming — Enumeration and Branch-and-Bound",
    "第 3 章 · 非線性規劃 — §3.1 數學基礎":
        "Chapter 3 · Nonlinear Programming — §3.1 Preliminaries",
    "第 3 章 · 非線性規劃 — §3.2 一維無約束最優化":
        "Chapter 3 · Nonlinear Programming — §3.2 One-Dimensional Unconstrained",
    "第 3 章 · 非線性規劃 — §3.3 多維無約束最優化":
        "Chapter 3 · Nonlinear Programming — §3.3 Multi-Dimensional Unconstrained",
    "第 3 章 · 非線性規劃 — §3.4–3.5 約束最優化":
        "Chapter 3 · Nonlinear Programming — §3.4–3.5 Constrained Optimization",
    "2526 · 五份作業 · 逐步手算教學":
        "Assignments 1–5 · Step-by-step Worked Solutions",
    "2018 舊版講義 · 第 4–5 章 · 全範圍必溫":
        "2018 Lecture Notes · Chapters 4–5 · In Scope for the Final",
    "2018 舊版 第 4 章 · 動態規劃（Dynamic Programming）":
        "Chapter 4 (2018) · Dynamic Programming",
    "2018 舊版 第 5 章 · 馬爾可夫鏈（Markov Chains）":
        "Chapter 5 (2018) · Markov Chains",
    "2018 舊版 第 5 章 §5.8 · 馬爾可夫決策過程（MDP）":
        "Section 5.8 (2018) · Markov Decision Processes",
}

import re as _re

_EYEBROW_RE = _re.compile(
    r'<p class="masthead__eyebrow">([^<]*)</p>')


def _bilingual_eyebrow(html: str) -> str:
    """頁首 eyebrow：中文 → 英文 ＋ 中文副標。"""
    def sub(m):
        zh = m.group(1).strip()
        en = EYEBROW_EN.get(zh)
        if not en:
            return m.group(0)
        # 中文為主標，英文作為考卷用語副標（細字，靠右），
        # 咁樣第一眼見到嘅係中文，英文只係方便對照考卷字眼。
        return (f'<p class="masthead__eyebrow">{zh}'
                f'<span class="masthead__eyebrow__en">{en}</span></p>')
    return _EYEBROW_RE.sub(sub, html)


def page(*, slug, title, crumb, body, wide_body=False, extra_css=""):
    """Render one full HTML document."""
    body = expand_terms(body)
    body = _bilingual_eyebrow(body)
    return f"""<!DOCTYPE html>
<html lang="zh-Hant-HK">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · SEEM3440 運籌學（二）</title>
<meta name="description" content="SEEM3440 運籌學（二）終期試溫習網站：整數規劃、分支定界、線搜索法、牛頓法與最陡下降法、KKT 約束最優化，附完整歷屆試卷與逐題解答。">
<link rel="stylesheet" href="assets/css/main.css">
<link rel="stylesheet" href="assets/css/tools.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' fill='%2314181f'/><text x='16' y='23' font-family='serif' font-size='17' fill='%23b4532a' text-anchor='middle'>運</text></svg>">
{extra_css}
</head>
<body>
<div class="shell">

  <aside class="rail">
    <div class="rail__brand">
      <a class="rail__mark" href="index.html">運籌學（二）</a>
      <p class="rail__sub">SEEM3440 · 中大系統工程及工程管理學系</p>
    </div>
    {nav_html(slug)}
  </aside>

  <div class="main">
    <div class="topbar">
      <div class="topbar__crumb">{crumb}</div>
      <div class="topbar__spacer"></div>
      <div class="topbar__prog" data-progress></div>
      <button class="topbar__btn" onclick="window.print()">列印本頁</button>
    </div>

    <main class="page">
{body}
{pagenav(slug)}
    </main>

    <footer class="foot">
      <div class="foot__in">
        <div>
          <strong>SEEM3440 運籌學（二）</strong><br>
          終期試 — 12 月 17 日（四）12:30–14:30，大學體育館。<br>
          開卷，只准紙本；所有電子器材一律禁止。
        </div>
        <div class="foot__sig">
          由 <strong>Carlos</strong>（學號 1155214176）自學編製<br>
          香港中文大學 系統工程及工程管理學系<br>
          講義版權 © 吳志光博士（Dr. Ng Chi-Kong）
        </div>
      </div>
      <p class="foot__note">
        呢個網站係一個人讀書時整出嚟嘅讀書筆記，主要用途係考試前可以快速翻返公式表同自己嘅推導步驟。
        內容以課程講義為準；如果同老師講嘅有出入，梗係以老師為準。唔好轉發課程材料。
      </p>
    </footer>
  </div>
</div>
<script src="assets/js/tools.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- helpers

def doc(href, title, desc=""):
    d = f'<span class="doc__d">{desc}</span>' if desc else ""
    return (f'<a class="doc" href="{href}" target="_blank" rel="noopener">'
            f'<span class="doc__icon">PDF</span>'
            f'<span><span class="doc__t">{title}</span> {d}</span></a>')


def docs(items):
    return '<div class="docs">' + "\n".join(doc(*i) for i in items) + "</div>"


def note(label, inner, kind=""):
    k = f"note--{kind}" if kind else ""
    return f'<aside class="note {k}"><p class="note__label">{label}</p>\n{inner}\n</aside>'


def eq(label, latexish, tag="", numbered=False):
    """A display equation block. latexish is plain text/HTML maths notation."""
    t = f'<span class="eq__tag">{tag}</span>' if tag else ""
    l = f'<span class="eq__lbl">{label}</span>' if label else ""
    cls = "eq eq--num" if numbered else "eq"
    return f'<div class="{cls}">{t}{l}{latexish}</div>'


def formula(label, body, note_html="", key=None):
    """A highlighted key-formula card. body is serif maths; note_html is a plain-language aside."""
    n = f'<div class="formula__note">{note_html}</div>' if note_html else ""
    k = f' data-ff="{key}"' if key else ""
    return (f'<div class="formula"{k}><span class="formula__lbl">{label}</span>'
            f'<div class="formula__body">{body}</div>{n}</div>')


def ans(body, label="答案", warn=False):
    """A final-answer highlight box — the thing the student scans for."""
    k = "ans ans--warn" if warn else "ans"
    return (f'<div class="{k}"><p class="ans__lbl">{label}</p>'
            f'<div class="ans__body">{body}</div></div>')


def trap(body, label="易錯點"):
    """A pitfall callout."""
    return f'<aside class="trap"><p class="trap__lbl">{label}</p>{body}</aside>'


def table(caption, headers, rows, aligns=None, cls=""):
    def _cls(a):
        return {"r": "num", "c": "c"}.get(a, "")
    th = ""
    if headers:
        al = aligns or ["l"] * len(headers)
        th = "<thead><tr>" + "".join(
            f'<th class="{_cls(a)}">{h}</th>' for h, a in zip(headers, al)
        ) + "</tr></thead>"
    body = "<tbody>" + "".join(
        "<tr>" + "".join(
            f'<td class="{_cls(a)}">{c}</td>' for c, a in zip(r, aligns or ["l"] * len(r))
        ) + "</tr>" for r in rows
    ) + "</tbody>"
    cap = f"<caption>{caption}</caption>" if caption else ""
    return f'<div class="tbl-wrap"><table class="{cls}">{cap}{th}{body}</table></div>'


def steps(items, plain=False):
    """Numbered derivation steps. items = [(title, body_html), ...]"""
    k = "steps steps--plain" if plain else "steps"
    out = [f'<ol class="{k}">']
    for title, body in items:
        out.append(f'<li><h4>{title}</h4>{body}</li>')
    out.append("</ol>")
    return "\n".join(out)


def rule(text):
    return f'<div class="rule">{text}</div>'


def subhead(n, title):
    return f'<div class="subhead"><span class="subhead__n">{n}</span><h2>{title}</h2></div>'


def masthead(eyebrow, title, lede=""):
    """編輯風頁首：細字 eyebrow、大標題、一句 lede，下面一條硬規則線。"""
    l = f'<p class="masthead__lede">{lede}</p>' if lede else ""
    return (f'<header class="masthead">'
            f'<p class="masthead__eyebrow">{eyebrow}</p>'
            f'<h1>{title}</h1>{l}</header>')


def index_list(groups):
    """課程索引（目錄頁式）。groups = [(組名, [(編號, 連結, 標題, 描述, meta), ...]), ...]"""
    out = ['<div class="index-list">']
    for gname, items in groups:
        if gname:
            out.append(f'<p class="index-list__grp">{gname}</p>')
        for no, href, title, desc, meta in items:
            m = f'<span class="index-list__meta">{meta}</span>' if meta else ""
            out.append(
                f'<li><a class="index-list__row" href="{href}">'
                f'<span class="index-list__no">{no}</span>'
                f'<span><span class="index-list__t">{title}</span>'
                f'<span class="index-list__d">{desc}</span>{m}</span></a></li>')
    out.append("</div>")
    return "\n".join(out)


def toc_list(entries):
    """頁內目錄。entries = [(anchor, 標題), ...]"""
    out = ['<nav class="toc">']
    for anchor, label in entries:
        out.append(f'<a href="#{anchor}">{label}</a>')
    out.append("</nav>")
    return "\n".join(out)


# ---------------------------------------------------------------- 互動組件

def tool(title, body_html, badge="互動", hint=""):
    """A framed interactive widget."""
    h = f'<p class="tool__hint">{hint}</p>' if hint else ""
    return (f'<section class="tool">'
            f'<div class="tool__hd"><h3 class="tool__t">{title}</h3>'
            f'<span class="tool__badge">{badge}</span></div>'
            f'{h}{body_html}</section>')


def line_search(cfg=None):
    """互動一維線搜索模擬器。cfg = dict(fn, method, a, b, c, N, delta)"""
    import json
    payload = json.dumps(cfg or {}, ensure_ascii=False)
    payload = (payload.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    return f'<div data-ls data-cfg=\'{payload}\'></div>'


def definite_checker():
    """互動 2x2 Hessian 正定檢查器。"""
    return '<div data-definite></div>'


def big_m_calc():
    """互動 big-M / IP 建模助手。"""
    return '<div data-bigm></div>'


def kkt_helper():
    """互動拉格朗日 / KKT 助手。"""
    return '<div data-kkt></div>'


def filter_bar(placeholder="搜尋…"):
    """篩選列 + 計數器。"""
    return (f'<div class="ff" data-filter>'
            f'<input class="ff__q" type="search" placeholder="{placeholder}" '
            f'aria-label="搜尋"><button class="btn ff__clear">清除</button>'
            f'<span class="ff__count"></span></div>')


def quiz(questions):
    """互動自測測驗。questions = [dict(q, opts, a, exp, tag), ...]"""
    import json
    payload = json.dumps(questions, ensure_ascii=False)
    # 屬性用單引號包住，所以單引號一定要轉（&#39; 會喺 dataset 讀返時還原成 '，JSON 仍然合法）
    # & < > 亦要轉，否則內文嘅 HTML 標籤會被瀏覽器當成真標籤，令 JSON 損壞。
    payload = (payload.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
               .replace("'", "&#39;"))
    return (f'<div class="qz" data-quiz=\'{payload}\'>'
            f'<div class="qz__score"></div><div class="qz__list"></div></div>')


def tabs(items):
    """items = [(label, panel_html), ...] — 第一個預設打開。"""
    bar = "".join(f'<button class="tabs__btn{" is-on" if i == 0 else ""}" '
                  f'data-tab="t{i}" role="tab" aria-selected="{"true" if i == 0 else "false"}">{lb}</button>'
                  for i, (lb, _) in enumerate(items))
    panels = "".join(f'<div class="tabs__panel" data-panel="t{i}"{"" if i == 0 else " hidden"}>{html}</div>'
                     for i, (_, html) in enumerate(items))
    return (f'<div class="tabs" data-tabs><div class="tabs__bar" role="tablist">{bar}</div>'
            f'{panels}</div>')


def fold(title, body_html, open_=False):
    """可摺疊段落。"""
    oid = "f" + str(abs(hash(title + body_html)) % 100000)
    return (f'<div class="fold"><button class="fold__btn{" is-open" if open_ else ""}" '
            f'data-fold="{oid}" aria-expanded="{"true" if open_ else "false"}">{title}</button>'
            f'<div class="fold__body{" is-open" if open_ else ""}" id="{oid}"{"" if open_ else " hidden"}>'
            f'{body_html}</div></div>')


def kcards(items):
    """關鍵要點網格。items = [(tag, body, kind), ...] kind: '' | teal | moss | amber | err"""
    out = []
    for tag, body, kind in items:
        k = f" kcard--{kind}" if kind else ""
        out.append(f'<div class="kcard{k}"><p class="kcard__t">{tag}</p>'
                   f'<p class="kcard__b">{body}</p></div>')
    return '<div class="kgrid">' + "\n".join(out) + "</div>"


def timeline(items):
    """時間軸。items = [(date, title, body), ...]"""
    out = []
    for d, t, b in items:
        out.append(f'<div class="tline__i"><span class="tline__d">{d}</span>'
                   f'<p class="tline__t">{t}</p><p class="tline__b">{b}</p></div>')
    return '<div class="tline">' + "\n".join(out) + "</div>"


def vs(two):
    """對比雙欄。two = [(標題A, html), (標題B, html)]"""
    out = []
    for i, (h, b) in enumerate(two):
        cls = "vs__col--a" if i == 0 else "vs__col--b"
        out.append(f'<div class="vs__col {cls}"><p class="vs__h">{h}</p>'
                   f'<div class="vs__c">{b}</div></div>')
    return '<div class="vs">' + "\n".join(out) + "</div>"


def badge(text, kind="copper"):
    return f'<span class="badge badge--{kind}">{text}</span>'


def enum_table(c1=6.5, c2=5, c3=0, A=None, B=None, lo=None, hi=None, sense="max"):
    """互動窮舉列舉表生成器。輸入上下界，自動砌表同搵最優解。

    A = [[a1, a2, b], ...] 表示 a1*x1 + a2*x2 <= b
    B = [[b1, b2, b], ...] 表示 b1*x1 + b2*x2 >= b
    lo / hi = [x1_min, x2_min] / [x1_max, x2_max]
    """
    import json
    cfg = {
        "c1": c1, "c2": c2, "c3": c3,
        "A": A or [[2, 2, 7], [2, 1, 5]],
        "B": B or [[1, 1, 1]],
        "lo": lo or [0, 0],
        "hi": hi or [3, 3],
        "sense": sense,
    }
    payload = json.dumps(cfg, ensure_ascii=False)
    payload = (payload.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
               .replace("'", "&#39;"))
    return f'<div data-enum=\'{payload}\'></div>'


def mc_calc(P=None, states=None, n=2):
    """互動馬爾可夫鏈轉移矩陣計算器。輸入 P 同 n，顯示 P^n、穩態分佈同長期極限。"""
    import json
    cfg = {
        "P": P or [[0.8, 0.2], [0.6, 0.4]],
        "states": states or ["0", "1"],
        "n": n,
    }
    payload = json.dumps(cfg, ensure_ascii=False)
    payload = (payload.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
               .replace("'", "&#39;"))
    return f'<div data-mc=\'{payload}\'></div>'


def dp_table(items=None, Y=5, sense="max"):
    """互動貝爾曼倒推表生成器。

    items = [{"name": "用途 1", "v": 65, "w": 2}, ...]
    v = 單位收益，w = 單位消耗。
    """
    import json
    cfg = {
        "items": items or [
            {"name": "用途 1", "v": 65, "w": 2},
            {"name": "用途 2", "v": 30, "w": 1},
            {"name": "用途 3", "v": 80, "w": 3},
        ],
        "Y": Y,
        "sense": sense,
    }
    payload = json.dumps(cfg, ensure_ascii=False)
    payload = (payload.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
               .replace("'", "&#39;"))
    return f'<div data-dp=\'{payload}\'></div>'


# ==================================================================
#  雙語術語層 (Bilingual Terminology Layer)
#  2525–26 終期試卷全英文書寫，所以每個重要概念都要同時有
#  英文專有名詞同中文解釋，學生先對得Exam自己嘅筆記。
# ==================================================================

# key = 英文小寫識別碼；value = dict(en=..., zh=..., note=..., page=..., alt=[...])
TERMS = {
    # ---------------- Chapter 2 — Integer Programming ----------------
    "integer_programming": {
        "en": "Integer Programming (IP)", "zh": "整數規劃",
        "note": "所有變數都係整數嘅線性規劃；係本課程第一部分嘅全部內容。",
        "page": "ch2-ip.html", "alt": ["IP", "integer program"],
    },
    "linear_integer_programming": {
        "en": "Linear Integer Programming (IP)", "zh": "線性整數規劃",
        "note": "目標函數同約束都係線性、但變數要整數。2526 第 1 題原題就係問 "
                "“Formulate a Linear Integer Programming Model”。",
        "page": "ch2-ip.html", "alt": ["LIP", "linear IP"],
    },
    "mixed_integer_programming": {
        "en": "Mixed Integer Programming (MIP)", "zh": "混合整數規劃",
        "note": "只有部分變數係整數，其餘連續。實際業務問題最常見嗰種。",
        "page": "ch2-ip.html", "alt": ["MIP"],
    },
    "pure_integer_programming": {
        "en": "Pure Integer Programming (PIP)", "zh": "純整數規劃",
        "note": "全部變數都係整數（唔一定 0/1）；指派同運輸問題通常屬於呢類。",
        "page": "ch2-ip.html", "alt": ["PIP"],
    },
    "binary_integer_programming": {
        "en": "Binary Integer Programming (BIP)", "zh": "二元整數規劃",
        "note": "全部變數只取 0 或 1，用嚟編碼“係／否”嘅邏輯條件。",
        "page": "ch2-ip.html", "alt": ["BIP", "0-1 IP", "0–1 IP"],
    },
    "big_m_constant": {
        "en": "Big-M Constant", "zh": "大 M 常數",
        "note": "一個夠大嘅常數，令非-active 嘅約束自動滿足；要有數據支持，"
                "唔可以隨便寫。",
        "page": "ch2-ip.html", "alt": ["big-M", "Big M", "M constant"],
    },
    "big_m_method": {
        "en": "Big-M Method", "zh": "大 M 法",
        "note": "用大 M 常數將邏輯條件轉成線性約束嘅建模手法。",
        "page": "ch2-ip.html", "alt": ["big-M method"],
    },
    "indicator_variable": {
        "en": "Indicator Variable", "zh": "二元變數",
        "note": "0–1 變數，用嚟表示某個活動或決策有冇發生；"
                "2526 第 1 題嘅 y₁, y₂, y₃ 就係。",
        "page": "ch2-ip.html", "alt": ["indicator"],
    },
    "either_or_constraint": {
        "en": "Either-or Constraint", "zh": "互斥約束",
        "note": "兩條約束之中至少一條必須成立；用 y 同大 M 將佢哋分開。",
        "page": "ch2-ip.html", "alt": ["either-or"],
    },
    "exhaustive_enumeration": {
        "en": "Exhaustive Enumeration", "zh": "列舉法",
        "note": "逐個試晒所有整數組合，計目標值再比較；2526 第 2 題指定要用。",
        "page": "ch3-bnb.html", "alt": ["enumeration", "brute force"],
    },
    "branch_and_bound": {
        "en": "Branch-and-Bound (B&B)", "zh": "分支定界法",
        "note": "分治式演算法：分支 → 界定 → fathom；2122 終期試一棵樹值 26 分。",
        "page": "ch3-bnb.html", "alt": ["B&B", "branch and bound"],
    },
    "lp_relaxation": {
        "en": "LP Relaxation", "zh": "線性規劃鬆弛",
        "note": "放寬整數限制之後嘅 LP；佢嘅解值係原問題嘅上界。",
        "page": "ch3-bnb.html", "alt": ["relaxation", "LP relaxation"],
    },
    "incumbent": {
        "en": "Incumbent", "zh": "當前最優解",
        "note": "由分支持續改善嘅現有最佳整數解；fathom 測試 1 就係同佢比。",
        "page": "ch3-bnb.html", "alt": ["incumbent solution", "best so far"],
    },
    "fathomed_node": {
        "en": "Fathomed Node", "zh": "已剪枝節點",
        "note": "被三個測試其中之一判定唔使再搜尋嘅分支節點。",
        "page": "ch3-bnb.html", "alt": ["fathom", "fathomed"],
    },
    "integer_feasible_solution": {
        "en": "Integer Feasible Solution", "zh": "整數可行解",
        "note": "所有變數都係整數、而且滿足所有約束嘅解。",
        "page": "ch3-bnb.html", "alt": ["integer feasible"],
    },
    "binding_constraint": {
        "en": "Binding Constraint", "zh": "起作用嘅約束",
        "note": "喺最優解處剛好取等號嘅約束；唔起作用就乘子為零（互補條件）。",
        "page": "ch6-constrained.html", "alt": ["active constraint", "binding"],
    },
    "assumed_integer_solution": {
        "en": "Assumed Integer Solution", "zh": "假設整數解",
        "note": "列舉法入面假設某個候選點可行、並且用咗嚟更新 incumbent 嘅解。",
        "page": "ch3-bnb.html", "alt": ["assumed integer"],
    },

    # ---------------- Chapter 3 — Mathematical Background / NLP ----------------
    "unconstrained_optimization": {
        "en": "Unconstrained Optimization", "zh": "無約束最優化",
        "note": "冇任何約束嘅最小化問題；2526 第 3、4 題都係呢類。",
        "page": "ch4-nlp-1d.html", "alt": ["unconstrained"],
    },
    "equality_constrained_optimization": {
        "en": "Equality Constrained Optimization", "zh": "等式約束最優化",
        "note": "約束全部寫成 h(x) = 0；用拉格朗日乘子處理。",
        "page": "ch6-constrained.html", "alt": ["equality constrained"],
    },
    "inequality_constrained_optimization": {
        "en": "Inequality Constrained Optimization", "zh": "不等式約束最優化",
        "note": "包含 g(x) ≤ 0 嘅約束；要用 KKT 條件同互補條件。",
        "page": "ch6-constrained.html", "alt": ["inequality constrained"],
    },
    "first_order_necessary_condition": {
        "en": "First-order Necessary Condition", "zh": "一階必要條件",
        "note": "無約束時即係 ∇f(x*) = 0；答題要逐個分量寫方程。",
        "page": "ch5-nlp-nd.html", "alt": ["first-order necessary"],
    },
    "second_order_sufficient_condition": {
        "en": "Second-order Sufficient Condition", "zh": "二階充分條件",
        "note": "Hessian（喺切空間上）正定 ⟹ 嚴格局部極小點。",
        "page": "ch6-constrained.html", "alt": ["second-order sufficient"],
    },
    "strict_local_minimizer": {
        "en": "Strict Local Minimizer", "zh": "嚴格局部極小點",
        "note": "附近所有其他點嘅目標值都嚴格大過佢；考試結論句式 "
                "“Hence x* is a strict local minimizer.”",
        "page": "ch6-constrained.html", "alt": ["strict local minimizer", "strict local minimiser"],
    },
    "saddle_point": {
        "en": "Saddle Point", "zh": "鞍點",
        "note": "Hessian 不定時嘅駐點；某啲方向係極小、某些方向係極大。",
        "page": "ch0-background.html", "alt": ["saddle"],
    },
    "hessian_matrix": {
        "en": "Hessian Matrix", "zh": "海森矩陣",
        "note": "二階偏導組成嘅對稱矩陣 ∇²f(x)；決定一個駐點嘅性質。",
        "page": "ch0-background.html", "alt": ["Hessian"],
    },
    "sylvesters_criterion": {
        "en": "Sylvester's Criterion", "zh": "賽爾維斯特準則",
        "note": "對稱矩陣正定 ⟺ 所有首領主子式都為正；2526 第 4 題指定用。",
        "page": "ch0-background.html", "alt": ["Sylvester", "Sylvester's criterion",
                                             "leading principal minors"],
    },
    "positive_definite": {
        "en": "Positive Definite (PD)", "zh": "正定",
        "note": "所有特徵值都係正；2×2 情況即 a₁₁ > 0 且 a₁₁a₂₂ − a₁₂² > 0。",
        "page": "ch0-background.html", "alt": ["PD", "positive definite"],
    },
    "positive_semidefinite": {
        "en": "Positive Semidefinite (PSD)", "zh": "半正定",
        "note": "所有特徵值非負；喺二階必要條件入面出現。",
        "page": "ch0-background.html", "alt": ["PSD", "positive semidefinite"],
    },
    "indefinite": {
        "en": "Indefinite", "zh": "不定",
        "note": "有正有負嘅特徵值；對應到鞍點。",
        "page": "ch0-background.html", "alt": ["indefinite matrix"],
    },
    "stationary_point": {
        "en": "Stationary Point", "zh": "駐點",
        "note": "滿足 ∇f(x̄) = 0 嘅點；係咪極小點要靠二階條件判斷。",
        "page": "ch5-nlp-nd.html", "alt": ["stationary", "critical point"],
    },
    "line_search": {
        "en": "Line Search", "zh": "線搜索",
        "note": "沿住一個方向搵最好嘅步長；最陡下降同牛頓法都要靠佢。",
        "page": "ch4-nlp-1d.html", "alt": ["line search"],
    },
    "unimodal_function": {
        "en": "Unimodal Function", "zh": "單峰函數",
        "note": "先單調跌再單調升；六種線搜索方法全部只靠呢個假設。",
        "page": "ch4-nlp-1d.html", "alt": ["unimodal"],
    },
    "interval_of_uncertainty": {
        "en": "Interval of Uncertainty", "zh": "不確定區間",
        "note": "線搜索過程中仍然可能藏住極小點嘅區間 [aₙ, bₙ]。",
        "page": "ch4-nlp-1d.html", "alt": ["uncertain interval", "interval of uncertainty"],
    },
    "fibonacci_search": {
        "en": "Fibonacci Search", "zh": "斐波那契搜索",
        "note": "縮區間方法入面最快嘅一種；但總求值次數 N 必須事先定好。",
        "page": "ch4-nlp-1d.html", "alt": ["Fibonacci", "fibonacci search"],
    },
    "golden_section_search": {
        "en": "Golden Section Search", "zh": "黃金分割搜索",
        "note": "用 τ = 0.618 取代斐波那契比值；唔使事先定 N。",
        "page": "ch4-nlp-1d.html", "alt": ["golden section", "golden ratio"],
    },
    "dichotomous_search": {
        "en": "Dichotomous Search", "zh": "二分搜索",
        "note": "喺中點左右各 δ/2 求值；兩個求值點之間距離正好係 δ。",
        "page": "ch4-nlp-1d.html", "alt": ["dichotomous", "dichotomous search"],
    },
    "bisection_method": {
        "en": "Bisection Method", "zh": "平分法",
        "note": "要第一階導數；區間每次縮一半，收敛最快嘅一維方法。",
        "page": "ch4-nlp-1d.html", "alt": ["bisection"],
    },
    "newton_raphson": {
        "en": "Newton-Raphson Method", "zh": "牛頓法",
        "note": "用二次近似求極小；收斂階至少 2，但起點太遠就會崩。",
        "page": "ch5-nlp-nd.html", "alt": ["Newton's method", "Newton method", "Newton-Raphson"],
    },
    "steepest_descent": {
        "en": "Steepest Descent Method", "zh": "最陡下降法",
        "note": "方向 d = −∇f(x)；全域收斂，但收斂慢。",
        "page": "ch5-nlp-nd.html", "alt": ["steepest descent"],
    },
    "armijo_rule": {
        "en": "Armijo Rule", "zh": "阿米若條件",
        "note": "線搜索接受條件：f(x + αd) 足夠細幅下降先接受呢個步長。",
        "page": "ch5-nlp-nd.html", "alt": ["Armijo", "Armijo rule"],
    },
    "lagrangian": {
        "en": "Lagrangian", "zh": "拉格朗日函數",
        "note": "本課程用 L(x, λ) = f(x) + Σλᵢhᵢ(x)；正負號用錯會全盤皆輸。",
        "page": "ch6-constrained.html", "alt": ["Lagrangian function"],
    },
    "lagrange_multiplier": {
        "en": "Lagrange Multiplier", "zh": "拉格朗日乘子",
        "note": "等式約束嘅乘子；2526 第 5 題答案係 λ* = 1。",
        "page": "ch6-constrained.html", "alt": ["multiplier", "Lagrange multiplier"],
    },
    "kkt_conditions": {
        "en": "KKT Conditions", "zh": "庫哈－塔克條件",
        "note": "不等式約束嘅一階必要條件：可行性、互補、乘子符號、梯度為零。",
        "page": "ch6-constrained.html", "alt": ["KKT", "Karush-Kuhn-Tucker"],
    },
    "complementary_slackness": {
        "en": "Complementary Slackness", "zh": "互補條件",
        "note": "μⱼgⱼ(x*) = 0；約束唔起作用就乘子係零。",
        "page": "ch6-constrained.html", "alt": ["complementary slackness"],
    },
    "tangent_space": {
        "en": "Tangent Space", "zh": "切空間",
        "note": "留喺約束面上嘅方向所組成嘅子空間；二階判別只可以喺呢度做。",
        "page": "ch6-constrained.html", "alt": ["tangent space"],
    },
    "critical_direction": {
        "en": "Critical Direction", "zh": "臨界方向",
        "note": "滿足 ∇h(x*)ᵀy = 0 嘅方向 y；2526 第 5 題 (c) 就係搵佢。",
        "page": "ch6-constrained.html", "alt": ["critical direction"],
    },
    "quadratic_form": {
        "en": "Quadratic Form", "zh": "二次型",
        "note": "yᵀ∇²L y；正定 ⟹ 嚴格局部極小，負定 ⟹ 嚴格局部極大。",
        "page": "ch6-constrained.html", "alt": ["quadratic form"],
    },
    "descent_direction": {
        "en": "Descent Direction", "zh": "下降方向",
        "note": "令 f 沿住呢個方向下降嘅方向；最陡下降方向就係 −∇f(x)。",
        "page": "ch5-nlp-nd.html", "alt": ["descent direction"],
    },
    "step_length": {
        "en": "Step Length", "zh": "步長",
        "note": "沿搜索方向行嘅距離 α；牛頓法崩壞通常就係步長太大。",
        "page": "ch5-nlp-nd.html", "alt": ["step length"],
    },
    "modified_hessian": {
        "en": "Modified Hessian Matrix", "zh": "修正海森矩陣",
        "note": "用 ∇²f + βI（β ≥ 0）令方向一定有定義；2122 同 1718 都用過。",
        "page": "ch5-nlp-nd.html", "alt": ["modified Hessian", "Hessian modification"],
    },

    # ---------------- Chapter 4 — Dynamic Programming / Markov ----------------
    "dynamic_programming": {
        "en": "Dynamic Programming", "zh": "動態規劃",
        "note": "將多階段決策問題逐段拆解嘅方法；作業 4 兩條題都用。"
                "2018 舊版講義第 4 章。",
        "page": "dpmk.html", "alt": ["DP"],
    },
    "bellman_principle": {
        "en": "Bellman's Principle of Optimality", "zh": "貝爾曼最優性原理",
        "note": "“每一步都揀最好嘅選擇，全段就最好”；DP 嘅理論基礎。",
        "page": "dpmk.html", "alt": ["Bellman", "principle of optimality"],
    },
    "bellman_equation": {
        "en": "Bellman Equation", "zh": "貝爾曼方程",
        "note": "將剩餘問題嘅價值寫成遞迴關係嘅方程。",
        "page": "dpmk.html", "alt": ["Bellman equation"],
    },
    "stage": {
        "en": "Stage", "zh": "階段",
        "note": "DP 裏面決策嘅時間步驟；一條路徑由若干階段組成。",
        "page": "dpmk.html", "alt": ["stage"],
    },
    "state": {
        "en": "State", "zh": "狀態",
        "note": "喺某個階段嘅現況摘要；由狀態出發嘅最優選擇只取決於狀態。",
        "page": "dpmk.html", "alt": ["state"],
    },
    "decision": {
        "en": "Decision", "zh": "決策",
        "note": "喺一個狀態之下可以揀嘅行動方案。",
        "page": "dpmk.html", "alt": ["decision"],
    },
    "transition_function": {
        "en": "Transition Function", "zh": "轉移函數",
        "note": "由（狀態、決策）去到下一個狀態嘅規則。",
        "page": "dpmk.html", "alt": ["transition function"],
    },
    "return_function": {
        "en": "Return Function", "zh": "收益函數",
        "note": "由某個階段開始嘅累積收益。",
        "page": "dpmk.html", "alt": ["return function"],
    },
    "backward_recursion": {
        "en": "Backward Recursion", "zh": "倒推法",
        "note": "由最後一個階段向前推；Stage 遞迴嘅標準做法。",
        "page": "dpmk.html", "alt": ["backward recursion"],
    },
    "forward_recursion": {
        "en": "Forward Recursion", "zh": "正推法",
        "note": "由第一個階段向後推；資源分配問題通常用呢個。",
        "page": "dpmk.html", "alt": ["forward recursion"],
    },
    "resource_allocation": {
        "en": "Resource Allocation Problem", "zh": "資源分配問題",
        "note": "有限資源分畀多個用途、以最大化總收益；DP 嘅典型例子。",
        "page": "dpmk.html", "alt": ["resource allocation"],
    },
    "markov_chain": {
        "en": "Markov Chain", "zh": "馬可夫鏈",
        "note": "下一個狀態嘅分佈只取決於現時狀態；作業 5 第 1 題。"
                "2018 舊版講義第 5 章。",
        "page": "dpmk.html", "alt": ["Markov", "Markov chain"],
    },
    "state_transition_matrix": {
        "en": "State Transition Matrix", "zh": "狀態轉移矩陣",
        "note": "以機率為元素、描述狀態之間轉移嘅矩陣 P。",
        "page": "dpmk.html", "alt": ["transition matrix"],
    },
    "steady_state_distribution": {
        "en": "Steady-state Distribution", "zh": "穩態分佈",
        "note": "長期-limit 各狀態嘅機率分佈；由 π = πP 解出。",
        "page": "dpmk.html", "alt": ["steady state", "stationary distribution"],
    },
    "markov_decision_process": {
        "en": "Markov Decision Process (MDP)", "zh": "馬可夫決策過程",
        "note": "狀態轉移具馬可夫性、而行動會影響回報嘅決策過程。",
        "page": "dpmk.html", "alt": ["MDP"],
    },
    "value_function": {
        "en": "Value Function", "zh": "價值函數",
        "note": "由某個狀態出發可以攞到嘅最大期望累積回報。",
        "page": "dpmk.html", "alt": ["value function"],
    },
    "policy": {
        "en": "Policy", "zh": "策略",
        "note": "由狀態決定行動嘅規則；MDP 最優化嘅成果。",
        "page": "dpmk.html", "alt": ["policy"],
    },

    # ---------------- 其他 / 一般 ----------------
    "feasible_region": {
        "en": "Feasible Region", "zh": "可行域",
        "note": "滿足所有約束嘅點嘅集合；圖形法入面就係嗰多邊形。",
        "page": "ch2-ip.html", "alt": ["feasible set", "feasible region"],
    },
    "objective_function": {
        "en": "Objective Function", "zh": "目標函數",
        "note": "要最大化（或最小化）嗰條式；記得明確引入 z 寫低個值。",
        "page": "ch2-ip.html", "alt": ["objective function"],
    },
    "constraint": {
        "en": "Constraint", "zh": "約束",
        "note": "限制可行解嘅條件；≤ 型、= 型、≥ 型各有唔同處理手法。",
        "page": "ch2-ip.html", "alt": ["constraints"],
    },
    "optimal_solution": {
        "en": "Optimal Solution", "zh": "最優解",
        "note": "令目標函數達到最佳值嘅可行解。",
        "page": "ch2-ip.html", "alt": ["optimum", "optimal solution"],
    },
    "dual_problem": {
        "en": "Dual Problem", "zh": "對偶問題",
        "note": "由原問題推導出嚟嘅線性規劃；分支定界第二步用對偶單純形法求解。",
        "page": "ch3-bnb.html", "alt": ["dual", "dual problem"],
    },
    "strict_convexity": {
        "en": "Strict Convexity", "zh": "嚴格凸性",
        "note": "嚴格凸函數保證任何駐點都係唯一嘅全局極小點。",
        "page": "ch0-background.html", "alt": ["strictly convex"],
    },
    "taylor_expansion": {
        "en": "Taylor Expansion", "zh": "泰勒展開",
        "note": "用局部多項式近似函數；牛頓法嘅理論基礎。",
        "page": "ch0-background.html", "alt": ["Taylor", "Taylor theorem"],
    },
    "golden_ratio": {
        "en": "Golden Ratio", "zh": "黃金比例",
        "note": "τ = (√5 − 1)/2 ≈ 0.618；黃金分割搜索嘅收縮比。",
        "page": "formulas.html", "alt": ["golden ratio", "tau"],
    },
}

# 由 p_dpmk.py 帶入嘅額外術語（馬可夫鏈同 MDP 專用）
from terms_extra import EXTRA_TERMS  # noqa: E402
TERMS.update(EXTRA_TERMS)


# 已出現過嘅術語 key（每頁用 term_first() 時重設）
_TERM_SEEN = set()


def reset_terms():
    """每個頁面 build 之前叫 reset_terms()，令「首次出現」重新計。"""
    _TERM_SEEN.clear()


def _lookup(key):
    return TERMS.get(key)


def term_en(key):
    """攞英文術語（查唔到就回傳 key 本身）。"""
    d = _lookup(key)
    return d["en"] if d else key


def term_zh(key):
    """攞中文術語（查唔到就回傳 key 本身）。"""
    d = _lookup(key)
    return d["zh"] if d else key


def term(key, zh=None, en=None, note=False):
    """輸出一個雙語術語標註。

    用法：
        term("big_m_constant")            → <span class="term">…English…中文…</span>
        term("big_m_constant", zh="大M")   → 覆寫中文
        term("custom", en="Foo", zh="柱")  → 直接俾一對中英文
        term("big_m_constant", note=True) → 額外加一行中文解釋

    查唔到 key 就原樣輸出 key，唔會 raise。
    """
    d = _lookup(key)
    e = en if en is not None else (d["en"] if d else key)
    z = zh if zh is not None else (d["zh"] if d else key)
    html = (f'<span class="term">'
            f'<span class="term__en">{e}</span>'
            f'<span class="term__zh">{z}</span>'
            f'</span>')
    if note:
        n = (d.get("note") if d else None)
        if n:
            html += f'<span class="term__note">{n}</span>'
    return html


def term_first(key, zh=None, en=None):
    """首次出現：英文＋中文；同一頁之後再出現：淨係中文。

    避免同一頁面重複太多英文，睇落亂。
    """
    d = _lookup(key)
    e = en if en is not None else (d["en"] if d else key)
    z = zh if zh is not None else (d["zh"] if d else key)
    if key in _TERM_SEEN:
        return f'<span class="term term--zh"><span class="term__zh">{z}</span></span>'
    _TERM_SEEN.add(key)
    return (f'<span class="term">'
            f'<span class="term__en">{e}</span>'
            f'<span class="term__zh">{z}</span>'
            f'</span>')


def termlist():
    """俾 glossary 頁用：[(key, dict), ...]，按英文名排序。"""
    return sorted(TERMS.items(), key=lambda kv: kv[1]["en"].lower())


def term_label(en, zh):
    """公式卡 / 答案框嘅標題：英文一行、中文一行。"""
    return (f'<span class="termlbl">'
            f'<span class="termlbl__en">{en}</span>'
            f'<span class="termlbl__zh">{zh}</span>'
            f'</span>')


def term_note(en, zh):
    """保留英文原文並加中文註解（用於數學條件名等）。"""
    return (f'<span class="termnote">'
            f'<span class="termnote__en">{en}</span>'
            f'<span class="termnote__zh">{zh}</span>'
            f'</span>')


# ------------------------------------------------------------------
#  標記展開：頁面 body 內可以直接寫 {{t:key}} / {{tn:key}} / {{lbl:En|中}}
#  build 完之後由 expand_terms() 換成真正嘅 HTML。
# ------------------------------------------------------------------
import re as _re

_T_MARK = _re.compile(r"\{\{t:([a-z0-9_]+)\}\}")
_TN_MARK = _re.compile(r"\{\{tn:([a-z0-9_]+)\}\}")
_LBL_MARK = _re.compile(r"\{\{lbl:([^|{}]+)\|([^|{}]+)\}\}")
_NOTE_MARK = _re.compile(r"\{\{note:([a-z0-9_]+)\}\}")


def expand_terms(html: str) -> str:
    """把 body 入面嘅術語標記換成雙語 span。

    {{t:key}}     → 英文＋中文
    {{tn:key}}    → 英文＋中文＋一行中文解釋
    {{lbl:En|中}} → 公式卡標題（英文一行、中文一行）
    {{note:key}}  → 淨係一行中文解釋
    """
    html = _T_MARK.sub(lambda m: term_first(m.group(1)), html)
    html = _TN_MARK.sub(lambda m: term(m.group(1), note=True), html)
    html = _LBL_MARK.sub(lambda m: term_label(m.group(1).strip(), m.group(2).strip()), html)

    def _note(m):
        d = TERMS.get(m.group(1))
        return f'<span class="term__note">{d["note"]}</span>' if d and d.get("note") else ""
    html = _NOTE_MARK.sub(_note, html)
    return html


# ------------------------------------------------------------------
#  試卷題目原文框（英文原文 ＋ 中文翻譯）
# ------------------------------------------------------------------
def qtext(parts, label="原題 English Original"):
    """試卷題目原文。

    parts = [(en_html, zh_html), ...]，每個 part 對應題目嘅一個小題。
    輸出：英文原文（襯線體，唔縮）＋ 中文解釋。
    """
    out = [f'<aside class="qtext"><p class="qtext__lbl">{label}</p>']
    for i, (en, zh) in enumerate(parts):
        n = chr(ord("a") + i)
        out.append(
            f'<div class="qtext__part">'
            f'<p class="qtext__en"><span class="qtext__n">({n})</span> {en}</p>'
            f'<p class="qtext__zh">{zh}</p>'
            f'</div>')
    out.append("</aside>")
    return "\n".join(out)


def qtitle(zh, en, marks=""):
    """題目標題：中文＋英文原文（考卷就係咁寫）。"""
    m = f' · {marks}' if marks else ""
    return (f'<span class="qtitle__zh">{zh}</span>'
            f'<span class="qtitle__en">{en}{m}</span>')


# ------------------------------------------------------------------