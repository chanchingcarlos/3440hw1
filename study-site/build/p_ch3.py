#!/usr/bin/env python3
"""Build ch3-bnb.html — 第 2 章：列舉法與分支定界。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, docs, note, table, eq, formula, ans, trap, steps, rule, subhead,
                   term, term_first, term_label, term_note, reset_terms)

reset_terms()

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">第 2 章 · 整數規劃 — 列舉法與分支定界</p>
  <h1>列舉法與分支定界</h1>
  <p class="masthead__lede">
    呢一章攞分最多，亦最死板。方法只有一個：窮舉列舉，或者分支定界。
    兩者都要求你喺答題簿上面畫圖 —— 而畫圖嘅規定嚴格到
    比例尺用錯都係零分。呢一頁會一步步教你點樣做。
  </p>
  <p class="masthead__note">
    <strong>呢章要點</strong>　圖先於數：每個節點一張方格紙，用尺畫，標明 Z 值。
    計數方面，fathom 嘅理由一定要寫低，淨係抄上界數字唔會得分。
  </p>
</div>

<div class="note note--warn">
  <p class="note__label">呢四件事會令整張圖變 0 分</p>
  <ul style="margin-bottom:0">
    <li>比例尺唔係 <strong>2 厘米 = 1 單位</strong>。</li>
    <li>冇用尺畫約束邊界線同目標函數線。</li>
    <li>將幾個節點嘅圖疊埋一張（每個節點要一整張紙）。</li>
    <li>目標函數線冇註明其 <span class="sym">Z</span> 值。</li>
  </ul>
</div>

<div class="rule">第一部分 — 窮舉列舉（Exhaustive Enumeration）</div>

<p>
  方法：檢查<em>每一個</em>整數組合是否可行，可行嘅就計目標值。
  純 brute force，但完全機械化 ——
  如果你把表格砌得啱，考試嗰條題好易攞分。
  2526 第 2 題嘅原題就寫住
  <em>“Use exhaustive enumeration to determine the optimal solution(s)…”</em>，
  呢個詞就係 {{t:exhaustive_enumeration}}。
</p>

""" + steps([
    ("第一步：先計每個變數嘅上界",
     "在砌表<em>之前</em>，先由約束推導每個變數嘅上界。"),
]) + r"""

""" + eq("{{lbl:Upper Bounds|上界}}", """
x<sub>1</sub> ≤ min{ ⌊4/2⌋, ⌊5/3⌋ } = 1<br>
x<sub>2</sub> ≤ min{ ⌊4/1⌋, ⌊5/2⌋ } = 2<br>
x<sub>3</sub> ≤ min{ ⌊4/3⌋, ⌊5/2⌋ } = 1
""", "2526 第 2 題") + r"""

""" + steps([
    ("第二步：砌列舉表",
     "每個候選點一行。至少四欄：候選點、每條約束嘅左邊值、是否可行、"
     "同埋 <span class=\"sym\">z</span>。最優嗰行加星號。"),
    ("第三步：讀出答案",
     "最後明確寫出最優點同最優值，並講明係咪唯一解。"),
]) + r"""

<p>
  2526 考卷嗰張完整嘅表喺
  <a href="exam-final-2526.html#q2">逐題解</a> 嗰頁。留意官方解答將
  可行性欄<em>夾喺</em>目標值欄中間，唔係排喺最後 —— 咁樣睇起更順。
</p>

<div class="note note--key">
  <p class="note__label">點解窮舉列舉值得學</p>
  <p style="margin:0">
    有 <span class="sym">n</span> 個變數嘅 BIP 有 <span class="sym">2<sup>n</sup></span> 個候選點。
    一部 1000 核、10 GHz、每核每秒評估同比較 10<sup>10</sup> 個點嘅機器，
    要窮舉一個 80 個變數嘅 BIP 大約需要 <strong>3,830 年</strong>。
    呢個就係 {{t:branch_and_bound}} 存在嘅理由 ——
    亦都係考試要求你砌樹而唔係只係寫答案嘅原因。
  </p>
</div>

<div class="rule">第二部分 — 分支定界法（Branch-and-Bound）</div>

<p>
  第一個 {{t:branch_and_bound}} 演算法由 A. Land 同 G. Doig 喺 1960 年提出。
  概念係分治：原問題太大做唔到，就拆成細啲嘅子問題，
  直到每個都可以直接解決。
</p>

""" + subhead("2.1", "三個 ingredients（Branch / Bound / Fathom）") + r"""

""" + formula("{{lbl:Branching|分支}}", """
(P)&nbsp; Max z = c<sup>T</sup>x &nbsp;&nbsp; s.t. &nbsp; x ∈ X = X<sub>A</sub> ∪ X<sub>B</sub><br>
(PA) Max z = c<sup>T</sup>x &nbsp;&nbsp; s.t. &nbsp; x ∈ X<sub>A</sub><br>
(PB) Max z = c<sup>T</sup>x &nbsp;&nbsp; s.t. &nbsp; x ∈ X<sub>B</sub>
""", """
<strong>定理 1。</strong>如果 <span class="sym">z<sub>A</sub><sup>*</sup></span> 同
<span class="sym">z<sub>B</sub><sup>*</sup></span> 係 (PA) 同 (PB) 嘅最優值，
咁 <span class="sym">z<sup>*</sup> = max{z<sub>A</sub><sup>*</sup>, z<sub>B</sub><sup>*</sup>}</span>
就係 (P) 嘅最優值。
""") + r"""

""" + formula("{{lbl:Bounding|界定}}", """
(P) &nbsp; Max z = c<sup>T</sup>x &nbsp;&nbsp; s.t. &nbsp; x ∈ Ω ∩ Z<br>
(P̄) Max z = c<sup>T</sup>x &nbsp;&nbsp; s.t. &nbsp; x ∈ Ω
""", """
<strong>定理 2。</strong><span class="sym">z<sup>*</sup> ≤ z̄<sup>*</sup></span> ——
{{t:lp_relaxation}} 嘅值係一個上界。<br>
<strong>定理 3。</strong>如果鬆弛問題嘅最優解
<span class="sym">x̄<sup>*</sup></span> 本身係整數，咁佢就係原問題嘅最優解，
而且 <span class="sym">z<sup>*</sup> = z̄<sup>*</sup></span>。
""") + r"""

""" + subhead("2.2", "三個 fathom 測試（Fathoming Tests）") + r"""

""" + table("{{lbl:The Three Fathoming Tests|三個 fathom 測試}}", ["測試", "條件", "點解成立"], [
    ["<strong>1</strong>", "上界 ≤ 現有最佳解 <span class='sym'>z<sup>*</sup></span>",
     "呢個節點冇可能打敗我哋手上嘅解。"],
    ["<strong>2</strong>", "LP 鬆弛冇可行解",
     "子問題不可行，冇嘢可搵。"],
    ["<strong>3</strong>", "LP 鬆弛嘅最優解喺所有整數變數上都係整數",
     "我哋已經搵到呢個節點嘅最優解；"
     "呢個解就係 {{t:assumed_integer_solution}}。"],
], aligns=["c", "l", "l"]) + r"""

""" + trap("""
<p style="margin:0">
測試 3 令現有最佳解變大之後，<strong>必須返去對所有之前未 fathom 嘅節點
重新套用測試 1</strong>，用新嘅 <span class="sym">z<sup>*</sup></span>。
漏咗呢一步係好常見、而且代價好大嘅錯。
</p>
""") + r"""

""" + subhead("2.3", "演算法") + r"""

""" + formula("{{lbl:Initialization|初始化}}", """
• Set z<sup>*</sup> = −∞（現有最佳解嘅目標值）<br>
• 對原問題做界定、fathom 同最優性判斷<br>
• 如果未被 fathom，就當佢係第一次完整迭代嘅唯一子問題
""", """
初始化之後先做第一次完整迭代。之後每一輪都係：
<strong>分支 → 界定 → fathom</strong>。
""") + r"""

""" + formula("{{lbl:One Iteration|每一步迭代}}", """
<b>步驟 1 — 分支</b><br>
• 喺未 fathom 嘅子問題之中，揀上界最好嗰個，或者最近產生嗰個<br>
• 喺 LP 鬆弛解<em>唔係整數</em>嘅整數限制變數之中，揀
<strong>自然次序下第一個</strong>做分支變數<br>
• 設該變數為 <span class="sym">x<sub>j</sub></span>，值為
<span class="sym">x̄<sub>j</sub></span>。加入兩個約束<br>
&nbsp;&nbsp;&nbsp;&nbsp;x<sub>j</sub> ≤ ⌊x̄<sub>j</sub>⌋ &nbsp;&nbsp;同&nbsp;&nbsp;
x<sub>j</sub> ≥ ⌊x̄<sub>j</sub>⌋ + 1<br><br>
<b>步驟 2 — 界定</b><br>
• 對每個新子問題，解佢嘅 LP 鬆弛，取目標值做上界<br><br>
<b>步驟 3 — Fathom</b><br>
• 套用三個測試；任何一個測試 fathom 咗嘅子問題都丟棄<br><br>
<b>最優性判斷</b><br>
• 冇剩餘子問題就停；現有最佳解就係最優解。
  如果根本冇現有最佳解，即係問題冇可行解
""") + r"""

<div class="note note--key">
  <p class="note__label">兩個考試依賴嘅慣例</p>
  <ul style="margin-bottom:0">
    <li><strong>自然次序。</strong>永遠喺 LP 鬆弛解中<em>第一個</em>非整數嘅
      整數限制變數上分支，按 <span class="sym">x</span><sub>1</sub>、
      <span class="sym">x</span><sub>2</sub>、… 順序讀。
      唔可以揀自己最方便嗰個變數 —— 樹必須係可重現嘅。</li>
    <li><strong>最大化問題嘅上界。</strong>LP 鬆弛值係<em>上</em>界。
      當上界 ≤ 現有最佳解，就用測試 1 fathom 個節點。
      （最小化問題啲邏輯反轉。）</li>
  </ul>
</div>

""" + subhead("2.4", "做過嘅例子 1 — 講義嘅二維純整數問題") + r"""

""" + eq("{{lbl:Problem|問題}}", """
Max z = 5x<sub>1</sub> + 4x<sub>2</sub><br>
s.t. &nbsp; x<sub>1</sub> + x<sub>2</sub> ≤ 5<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 10x<sub>1</sub> + 6x<sub>2</sub> ≤ 45<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>1</sub>, x<sub>2</sub> ≥ 0, integer
""") + r"""

""" + steps([
    ("初始化（Initialization）",
     "設 <span class=\"sym\">z<sup>*</sup> = −∞</span>。LP 鬆弛得"
     "<span class=\"sym\">(x<sub>1</sub>, x<sub>2</sub>) = (3.75, 1.25)</span>，"
     "<span class=\"sym\">z = 23.75</span>。<br>"
     "<strong>測試 1</strong>：23.75 > −∞，失敗。<br>"
     "<strong>測試 2</strong>：可行，失敗。<br>"
     "<strong>測試 3</strong>：兩個變數都係分數，失敗。<br>"
     "<strong>未被 fathom。</strong>"),
    ("第 1 次迭代 — 喺 x₁ 上分支",
     "<span class=\"sym\">x<sub>1</sub> = 3.75</span> 係第一個非整數變數，"
     "所以分支：<strong>LP1</strong> 加 <span class=\"sym\">x<sub>1</sub> ≤ 3</span>，"
     "<strong>LP2</strong> 加 <span class=\"sym\">x<sub>1</sub> ≥ 4</span>。"),
    ("界定並 fathom LP1",
     "LP1 鬆弛最優解：<span class=\"sym\">(3, 2)</span>，<span class=\"sym\">z = 23</span>。<br>"
     "所有整數變數都係整數 ⇒ <strong>測試 3</strong>。因為 23 > −∞，"
     "更新現有最佳解：<span class=\"sym\">x<sup>*</sup> = (3, 2)</span>，"
     "<span class=\"sym\">z<sup>*</sup> = 23</span>。"),
    ("界定並 fathom LP2",
     "LP2 鬆弛最優解：<span class=\"sym\">(4, 5/6)</span>，"
     "<span class=\"sym\">z = 70/3 ≈ 23.33</span>。<br>"
     "測試 1：23.33 > 23，失敗。測試 2：可行，失敗。測試 3："
     "<span class=\"sym\">x<sub>2</sub></span> 係分數，失敗。<br>"
     "<strong>未被 fathom。</strong>"),
    ("第 2 次迭代 — 喺 x₂ 上分支",
     "只剩 LP2。<span class=\"sym\">x<sub>2</sub> = 5/6</span> 係分數 ⇒ "
     "<strong>LP3</strong> 加 <span class=\"sym\">x<sub>2</sub> ≤ 0</span>，"
     "<strong>LP4</strong> 加 <span class=\"sym\">x<sub>2</sub> ≥ 1</span>。"),
    ("Fathom LP3 同 LP4",
     "LP3：<span class=\"sym\">(4.5, 0)</span>，<span class=\"sym\">z = 22.5</span>。"
     "測試 1：22.5 ≤ 23 ⇒ <strong>用測試 1 fathom</strong>。<br>"
     "LP4：冇可行解 ⇒ <strong>用測試 2 fathom</strong>。"),
    ("結果",
     "冇剩餘子問題 ⇒ <span class=\"sym\">x<sup>*</sup> = (3, 2)</span>，"
     "<span class=\"sym\">z<sup>*</sup> = 23</span>。最優而且唯一。"),
]) + r"""

""" + ans("""
<p><strong>最優解：</strong>x* = (3, 2)，唯一</p>
<p><strong>目標值：</strong>z* = 23</p>
""") + r"""

""" + subhead("2.5", "做過嘅例子 2 — 現有最佳解會變嘅情況") + r"""

<p>
  講義第二個例子更有教育意義，因為現有最佳解會喺樹嘅<em>中途</em>改變。
  模型：max <span class="sym">z = 8x<sub>1</sub> + 5x<sub>2</sub></span>，
  約束 <span class="sym">x<sub>1</sub> + x<sub>2</sub> ≤ 6</span> 同
  <span class="sym">9x<sub>1</sub> + 5x<sub>2</sub> ≤ 45</span>。
</p>

""" + table("{{lbl:Node Table|節點表}}", ["節點", "額外約束", "LP 最優解", "z", "結果"], [
    ["LP0", "—", "(3.75, 2.25)", "41.25", "喺 x₁ 上分支"],
    ["LP1", "x₁ ≤ 3", "(3, 3)", "39", "整數 ⇒ 測試 3；現有最佳解 → 39"],
    ["LP2", "x₁ ≥ 4", "(4, 1.8)", "41", "41 > 39 ⇒ 未 fathom；喺 x₂ 上分支"],
    ["LP3", "x₁≥4, x₂ ≤ 1", "(40/9, 1)", "365/9 ≈ 40.56", "未 fathom；喺 x₁ 上分支"],
    ["LP4", "x₁≥4, x₂ ≥ 2", "—", "—", "不可行 ⇒ 測試 2"],
    ["LP5", "x₁≥4, x₂≤1, x₁ ≤ 4", "(4, 1)", "37", "37 ≤ 39 ⇒ 測試 1"],
    ["LP6", "x₁≥4, x₂≤1, x₁ ≥ 5", "(5, 0)", "40", "整數 ⇒ 測試 3；現有最佳解 → 40"],
], aligns=["c", "l", "l", "r", "l"]) + r"""

<p>
  留意現有最佳解嘅次序：<strong>39 → 39 → 40</strong>。最終答案係
  <span class="sym">x<sup>*</sup> = (5, 0)</span>，<span class="sym">z<sup>*</sup> = 40</span>。
  因為現有最佳解喺樹嘅後段先由 39 升到 40，
  LP5（上界 37）無論如何都會喺 37 ≤ 39 嗰陣被測試 1 fathom。
</p>

""" + subhead("2.6", "MIP 嘅情況 — 同唔可以跳過嘅重新檢查") + r"""

<p>
  講義嘅 MIP 例子里面，現有最佳解喺 LP5 <em>上升</em>，
  呢個逼使你要對另一個仲活住嘅節點重新套用測試 1。
</p>

""" + table("{{lbl:Node Table|節點表}}", ["節點", "額外約束", "LP 最優解", "z", "結果"], [
    ["LP0", "—", "(1.25, 1.5, 1.75, 0)", "14.25", "喺 x₁ 上分支"],
    ["LP1", "x₁ ≤ 1", "(1, 1.2, 1.8, 0)", "14.2", "未 fathom；喺 x₂ 上分支"],
    ["LP2", "x₁ ≥ 2", "—", "—", "不可行 ⇒ 測試 2"],
    ["LP3", "x₁≤1, x₂ ≤ 1", "(5/6, 1, 11/6, 0)", "85/6 ≈ 14.17", "未 fathom；喺 x₁ 上分支"],
    ["LP4", "x₁≤1, x₂ ≥ 2", "(5/6, 2, 11/6, 0)", "73/6 ≈ 12.17", "未 fathom"],
    ["LP5", "x₁≤1, x₂≤1, x₁ ≤ 0", "(0, 0, 2, 0.5)", "13.5", "整數 ⇒ 測試 3；現有最佳解 → 13.5"],
    ["LP6", "x₁≤1, x₂≤1, x₁ ≥ 1", "—", "—", "不可行 ⇒ 測試 2"],
], aligns=["c", "l", "l", "r", "l"]) + r"""

""" + trap("""
<p style="margin:0">
<strong>學生會跳過嗰一步。</strong>
LP5 將 <span class="sym">z<sup>*</sup></span> 設成 13.5 之後，
要返去對 LP4 重新套用<strong>測試 1</strong>：佢嘅上界係 12.17，
而 12.17 ≤ 13.5，所以 LP4 而家被 fathom。
冇呢次重新檢查，樹就係唔完整，答案亦都錯。
</p>
""") + r"""

<div class="rule">點樣畫棵樹（Drawing the B&B Tree）</div>

<p>
  每個節點都必須帶住同樣三樣資料：<strong>LP 最優解</strong>、
  <strong>目標值</strong>、<strong>fathom 結論</strong>。
  分支約束要寫喺連接邊上面。
</p>

""" + table("{{lbl:Node Labels|節點標籤}}", ["節點標籤", "向考官傳達嘅訊息"], [
    ["LP<i>k</i>", "該節點嘅 LP 鬆弛最優解：點同目標值。"],
    ["IP<i>k</i>", "該節點嘅整數規劃結論：現有最佳解，或者被 fathom 嘅原因。"],
    ["邊上標籤", "產生呢個子節點嘅分支約束 — 例如 <span class='sym'>x</span><sub>1</sub> ≤ 3。"],
    ["fathom 原因", "邊個測試殺死咗呢個節點：測試 1（上界 ≤ 現有最佳解）、"
     "測試 2（不可行），定測試 3（整數）。"],
], aligns=["l", "l"]) + r"""

<p>
  用官方解答嘅排版：父節點喺上面，子節點喺下面，
  現有最佳解寫喺每棵子樹嘅底部。2121–22 份卷嘅解答用方格畫咗一棵好靚嘅樹 ——
  <a href="assets/pdf/final-2122-solutions.pdf">打開佢</a>，模仿嗰個結構。
</p>

<div class="rule">2526 考卷實際問咗啲咩（What 2526 Actually Asked）</div>

<div class="grid grid--2">
  <div class="card">
    <p class="card__tag">第 2 題 · 16 分</p>
    <h3>窮舉列舉</h3>
    <p>三個變數，上界細。先計 {{t:exhaustive_enumeration}} 嘅上界，
      然後砌一張乾淨嘅列舉表，
      有可行性欄，最優嗰行加星。答案：
      <span class="sym">x<sup>*</sup> = (1, 1, 0)</span>，<span class="sym">z<sup>*</sup> = 8</span>。</p>
    <a class="card__link" href="exam-final-2526.html#q2">完整解答</a>
  </div>
  <div class="card">
    <p class="card__tag">作業 1 · 畫圖版</p>
    <h3>作業 1 第 1 題</h3>
    <p>要求<em>用方格紙同尺手畫</em>出每個 {{t:lp_relaxation}}，
      再加埋二維 PIP 同五維 BIP 嘅分支定界樹（後者用電腦 LP 求解器）。</p>
    <a class="card__link" href="assets/pdf/hw-1.pdf">打開作業</a>
  </div>
  <div class="card">
    <p class="card__tag">2122 終期 · 第 1 題 · 26 分</p>
    <h3>純方格紙嗰條題</h3>
    <p>一個二維 {{t:pure_integer_programming}} 嘅完整 {{t:branch_and_bound}} 樹，
      每個節點（包括不可行嗰啲）
      都要一張獨立嘅圖。值 26 分 —— 比過去三年任何一條單題都多。</p>
    <a class="card__link" href="assets/pdf/final-2122-solutions.pdf">打開解答</a>
  </div>
  <div class="card">
    <p class="card__tag">1718 期中 · 第 2 題 · 40 分</p>
    <h3>一棵樹 40 分</h3>
    <p>同樣格式，問題改成有二維 {{t:integer_programming}} 加一個 ≥ 約束 ——
      留意下界約束會改變可行域嘅形狀，圖上要畫出箭嘴方向。</p>
    <a class="card__link" href="assets/pdf/midterm-1718.pdf">打開試卷</a>
  </div>
</div>

<div class="rule">答題順序 — 分支定界題必做嘅 8 步（Eight Steps for a B&B Question）</div>

""" + steps([
    ("寫出原問題同初始化（Formulation & Initialization）",
     "<span class=\"sym\">z<sup>*</sup> = −∞</span>。然後做第一次界定同 fathom。"),
    ("每個新節點先寫束縛（Node Constraints）",
     "將父節點嘅束縛同新加嗰條分支約束一齊寫出，唔好淨係寫新嗰條。"),
    ("解 LP 鬆弛，寫出點同 z 值（LP Relaxation）",
     "兩個都要寫。z 值要寫成準確分數或足夠位數。"),
    ("逐個寫三個測試嘅結果（Three Tests）",
     "寫“Test 1: bound 23.33 &gt; z* = 23 ⇒ failed”先有分。"
     "淨係寫個數字唔夠。"),
    ("如果測試 3 通過，更新現有最佳解（Incumbent）",
     "寫明新嘅 <span class=\"sym\">x<sup>*</sup></span> 同 <span class=\"sym\">z<sup>*</sup></span>。"
     "呢個就係 {{t:incumbent}}。"),
    ("記住重新檢查（Re-test other Nodes）",
     "現有最佳解一變大，就返去對其他活住嘅節點重新套測試 1。"),
    ("揀下一個分支變數（Branch Variable）",
     "自然次序下第一個非整數變數。記低你揀咗邊個同點解。"),
    ("最後寫結論",
     "“No subproblems remain, so the optimal solution is x* = (…), z* = …”。"),
]) + r"""

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/lec-ch02.pdf", "第 2 章 — 整數規劃（講義）", "§2.4 分支定界，附完整二維 PIP 同 MIP 例子"),
    ("assets/pdf/hw-1.pdf", "作業 1", "第 1 題 PIP 用圖形法分支定界；第 2 題 BIP 配 LP 求解器輸出"),
]) + r"""

<div class="note note--key">
  <p class="note__label">下一步</p>
  <p style="margin:0">
    <a href="ch2-ip.html">第 2 章 建模</a> ·
    <a href="ch0-background.html">第 3 章 數學基礎</a> ·
    <a href="exam-final-2526.html">2526 逐題解</a> ·
    <a href="formulas.html">公式速查表</a>
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "ch3-bnb.html"
    out.write_text(page(
        slug="ch3-bnb.html",
        title="列舉法與分支定界",
        crumb="<b>第 2 章</b> · 整數規劃 — 分支定界",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
