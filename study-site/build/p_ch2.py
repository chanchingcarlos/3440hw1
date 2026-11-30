#!/usr/bin/env python3
"""Build ch2-ip.html — 第 2 章：整數規劃建模。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, docs, note, table, eq, formula, ans, trap, steps, rule, subhead,
                   tool, big_m_calc, kcards, term, term_first, term_label, term_note,
                   reset_terms)

reset_terms()

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">第 2 章 · 整數規劃 — 建模</p>
  <h1>整數規劃 — 建模</h1>
  <p class="masthead__lede">
    將一個故事變成一個模型，係一件有固定次序嘅機械工作。次序學一次，分數就自然跟住嚟。
    呢一頁講三種整數規劃嘅分別、課程要求嘅九種建模技巧，
    同埋點樣推導出一個經得起查嘅 big-M 常數。
  </p>
  <p class="masthead__note">
    <strong>呢章要點</strong>　建模分數唔係靠運氣，靠次序：先講變數語意，再寫目標，
    最後先處理 big-M。big-M 每個都要寫低點計出嚟，唔可以淨係擺個數字。
  </p>
</div>

<div class="note note--exam">
  <p class="note__label">考官想見到啲咩</p>
  <ul style="margin-bottom:0">
    <li><strong>每個變數都要明確定義</strong>，連語意一齊寫。
      “令 <span class="sym">x<sub>ij</sub></span> = 由倉庫 <span class="sym">j</span> 運出產品
      <span class="sym">i</span> 嘅件數”拎開頭嗰啲分；淨係列一串變數冇分。</li>
    <li><strong>每個 big-M 都要有理據。</strong> 題目會寫“specify a lower bound for each
      big-M constant, if any”——一個數字冇工作，零分。要寫
      <span class="sym">M<sub>1</sub></span> = min{480/8, 320/5, 150/3} = 50。</li>
    <li><strong>模型必須保持線性。</strong> 變數乘變數係唔准嘅 ——
      正正係二元變數同 {{t:big_m_constant}} 存在嘅理由。</li>
  </ul>
</div>

<div class="rule">整數規劃嘅三種類型</div>

<div class="grid grid--3">
  <div class="card">
    <p class="card__tag">Binary Integer Programming (BIP) / 0–1 IP</p>
    <h3>二元整數規劃</h3>
    <p>全部變數只取 0 或 1。用嚟建模<em>邏輯</em>條件 ——
      某個項目揀唔揀、某部機分配唔分配、某條約束適唔適用。</p>
  </div>
  <div class="card">
    <p class="card__tag">Pure Integer Programming (PIP)</p>
    <h3>純整數規劃</h3>
    <p>全部變數都係整數（但唔一定係 0 或 1）。指派同運輸問題通常係呢類。
      分支定界就係用呢一類，配連續嘅分支界限。</p>
  </div>
  <div class="card">
    <p class="card__tag">Mixed Integer Programming (MIP)</p>
    <h3>混合整數規劃</h3>
    <p>只有部分變數係整數，其餘係連續、可除。實際上最常見 ——
      生產量係整數，但流量唔一定係。</p>
  </div>
</div>

<p style="margin-top:1.1rem">
  呢三種加埋 {{t:integer_programming}} 就係本課程第一部分嘅全部內容。
  2526 終期試第 1 題嘅原題寫住
  <em>“Formulate a Linear Integer Programming Model”</em>，即係要你砌一個
  {{t:linear_integer_programming}} 模型；
  第 2 題就係 {{t:exhaustive_enumeration}} 嘅應用。
</p>

<div class="note note--key">
  <p class="note__label">考試上真正重要嘅分別</p>
  <p style="margin:0">
    二元變數只可以係 <strong>0 或 1</strong>，所以一個二元變數
    <em>永遠唔應該</em>由一個分數解四捨五入得到。
    對二元變數本身做 {{t:lp_relaxation}} 係冇意思嘅，
    而且四捨五入會摧毀佢所編碼嘅邏輯。
    呢個就係講義裏面 Example 2.5 問“如果
    <span class="sym">x</span><sub>1</sub> = 0.123，應該向上定向下取整？”
    答案係 <strong>兩個都唔啱</strong> —— 錯嘅係模型，唔係取整。
  </p>
</div>

<div class="rule">九種建模技巧（Nine IP Modelling Techniques）</div>

<p>
  九種技巧覆蓋咗課程會問嘅絕大部分建模題。每一種都有一個<strong>固定嘅要求句式</strong>、
  一個<strong>標準式</strong>，同一個<strong>做過嘅例子</strong>。
  最重要嘅係記熟要求句式 —— 題目就係用呢啲句式寫出嚟。
</p>

""" + subhead("2.1", "二元選擇 — 一切嘅基礎") + r"""

<p>
  只要一個決策係“是”或“否”，就引入一個
  {{t:indicator_variable}}（Indicator Variable，二元變數）：
</p>

""" + formula("{{lbl:Binary Indicator Variable|二元變數}}", """
<span class="sym">y<sub>j</sub> = 1</span> 若決策 <span class="sym">j</span> 為“是”；
<span class="sym">y<sub>j</sub> = 0</span> 若決策 <span class="sym">j</span> 為“否”
""", """
目標函數裡面仍然可以出現<em>原本</em>嘅連續變數（例如
<span class="sym">x<sub>j</sub></span>，件數）。二元變數只記錄
<em>活動發唔發生</em>；數量則留在 <span class="sym">x<sub>j</sub></span>。
呢種配對就係固定成本同 {{t:either_or_constraint}} 能夠成立嘅原因。
""") + r"""

""" + subhead("2.2", "變數之間嘅關係") + r"""

""" + table("{{lbl:Relations Between Variables|變數之間嘅關係}}", ["要求", "約束"], [
    ["組入面最少有 <em>K</em> 個係“是”", "<span class='sym'>Σ<sub>j=1</sub><sup>N</sup> y<sub>j</sub> ≥ K</span>"],
    ["組入面<em>剛好</em> <em>K</em> 個係“是”", "<span class='sym'>Σ<sub>j=1</sub><sup>N</sup> y<sub>j</sub> = K</span>"],
    ["組入面最多 <em>K</em> 個可以係“是”", "<span class='sym'>Σ<sub>j=1</sub><sup>N</sup> y<sub>j</sub> ≤ K</span>"],
    ["<span class='sym'>y</span><sub>2</sub> 只可以喺 <span class='sym'>y</span><sub>1</sub> 為“是”時出現",
     "<span class='sym'>y</span><sub>2</sub> ≤ <span class='sym'>y</span><sub>1</sub>"],
    ["<span class='sym'>y</span><sub>1</sub> 為“是”就一定要 <span class='sym'>y</span><sub>2</sub>",
     "<span class='sym'>y</span><sub>1</sub> ≤ <span class='sym'>y</span><sub>2</sub>"],
], aligns=["l", "l"]) + r"""

<p>
  <strong>做過嘅例子 — 帶地點依賴嘅資本預算</strong>（Example 2.12）。
  California Manufacturing Company 會喺 LA 或 SF 或兩地都起廠，最多起一個倉庫，
  而倉庫只可以起喺有廠嘅地點。
</p>

""" + eq("{{lbl:Model|模型}}", """
Max z = 9y<sub>1</sub> + 5y<sub>2</sub> + 6y<sub>3</sub> + 4y<sub>4</sub><br>
s.t. &nbsp; 6y<sub>1</sub> + 3y<sub>2</sub> + 5y<sub>3</sub> + 2y<sub>4</sub> ≤ 10 &nbsp;<span style="color:var(--ink-ghost)">(資本)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; y<sub>1</sub> + y<sub>2</sub> ≥ 1 &nbsp;<span style="color:var(--ink-ghost)">(最少一間廠)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; y<sub>3</sub> + y<sub>4</sub> ≤ 1 &nbsp;<span style="color:var(--ink-ghost)">(最多一個倉庫)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; −y<sub>1</sub> + y<sub>3</sub> ≤ 0 &nbsp;<span style="color:var(--ink-ghost)">(冇 LA 廠就唔可以有 LA 倉庫)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; −y<sub>2</sub> + y<sub>4</sub> ≤ 0 &nbsp;<span style="color:var(--ink-ghost)">(冇 SF 廠就唔可以有 SF 倉庫)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; y<sub>j</sub> binary
""", "Example 2.12") + r"""

""" + subhead("2.3", "一個函數有 k 個可能取值 — Discrete Value Selection") + r"""

<p>
  當一個數量可以取幾個離散值其中之一，就每個值配一個二元變數，
  加一個選擇約束（Disjunctive / Selection Constraint）。
</p>

""" + formula("{{lbl:Standard Form|標準式（Discrete Value Selection）}}", """
<span class="sym">g(x<sub>1</sub>,…,x<sub>n</sub>) = b<sub>1</sub></span> 或
<span class="sym">b<sub>2</sub></span> 或 … 或 <span class="sym">b<sub>k</sub></span><br><br>
等價於<br><br>
<span class="sym">g(x) = Σ<sub>i=1</sub><sup>k</sup> b<sub>i</sub> y<sub>i</sub></span><br>
<span class="sym">Σ<sub>i=1</sub><sup>k</sup> y<sub>i</sub> = 1</span><br>
<span class="sym">y<sub>i</sub></span> binary
""", """
<strong>關鍵：</strong>兩個條件缺一不可 ——
只寫 <span class="sym">g(x) = Σb<sub>i</sub>y<sub>i</sub></span> 而唔寫
<span class="sym">Σy<sub>i</sub> = 1</span>，就會容許同時揀兩個值。
""") + r"""

""" + subhead("2.4", "固定成本問題") + r"""

<p>
  固定成本問題嘅目標函數係咁嘅樣（Fixed-Charge Problem）：只要生產過就有收益
  <span class="sym">cx</span>，但一開始生產就要付一筆設定費
  <span class="sym">k</span>。
</p>

""" + formula("{{lbl:Big-M Constant|大 M 常數}}", """
Max z = cx − ky<br>
s.t. （同原本嘅線性約束一樣）<br>
&nbsp;&nbsp;&nbsp;&nbsp; x ≥ 0<br>
&nbsp;&nbsp;&nbsp;&nbsp; x ≤ My<br>
&nbsp;&nbsp;&nbsp;&nbsp; y binary
""", """
<strong>點樣揀 M。</strong> M 必須大過等於 <span class="sym">x</span> 最大嘅可行值，
但越小越好。太大會令 LP 鬆弛（LP Relaxation）變鬆（分支定界時上界質素變差）；
太細就會切走可行解。
""") + r"""

<p>
  <strong>做過嘅例子 — The Cloth Company</strong>（Example 2.14）。
  生產恤衫、短褲同長褲，每種都要租機器，每週租金固定。
</p>

""" + eq("{{lbl:Model|模型}}", """
Max z = 6x<sub>1</sub> + 4x<sub>2</sub> + 7x<sub>3</sub> − 200y<sub>1</sub> − 150y<sub>2</sub> − 160y<sub>3</sub><br>
s.t. &nbsp; 3x<sub>1</sub> + 2x<sub>2</sub> + 6x<sub>3</sub> ≤ 150 &nbsp;<span style="color:var(--ink-ghost)">(人工)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 4x<sub>1</sub> + 3x<sub>2</sub> + 4x<sub>3</sub> ≤ 120 &nbsp;<span style="color:var(--ink-ghost)">(布料)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>1</sub> ≤ M<sub>1</sub> y<sub>1</sub><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>2</sub> ≤ M<sub>2</sub> y<sub>2</sub><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>3</sub> ≤ M<sub>3</sub> y<sub>3</sub><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub> ≥ 0, integer<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; y<sub>1</sub>, y<sub>2</sub>, y<sub>3</sub> binary
""", "Example 2.14") + r"""

<p><strong>big-M 嘅計法。</strong>每個都係喺所有含該變數嘅約束之中，取最細嗰個：</p>

""" + table("{{lbl:Computing M|計 big-M}}", ["變數", "包含佢嘅約束", "上界", "M"], [
    ["<span class='sym'>x</span><sub>1</sub>（恤衫）", "3x<sub>1</sub> ≤ 150; 4x<sub>1</sub> ≤ 120",
     "min{150/3, 120/4} = min{50, 30}", "<strong>30</strong>"],
    ["<span class='sym'>x</span><sub>2</sub>（短褲）", "3x<sub>2</sub> ≤ 150; 4x<sub>2</sub> ≤ 120",
     "min{150/2, 120/3} = min{75, 40}", "<strong>40</strong>"],
    ["<span class='sym'>x</span><sub>3</sub>（長褲）", "6x<sub>3</sub> ≤ 150; 4x<sub>3</sub> ≤ 120",
     "min{150/6, 120/4} = min{25, 30}", "<strong>25</strong>"],
], aligns=["l", "l", "l", "r"]) + r"""

""" + trap("""
<p style="margin:0">
留意要小心：<span class="sym">x</span><sub>1</sub> 嘅約束緊嘅係
<em>布料</em>，唔係人工。取兩個比值之中較細嗰個，
就係令 {{t:feasible_region}} 保持緊緻嘅關鍵。呢個位係 2526 第 1 題嘅原型，
公式一樣，只係數字唔同。
</p>
""") + r"""

""" + subhead("2.5", "Either-or Constraint（互斥約束）") + r"""

<p>
  當兩條約束之中<strong>至少有一條</strong>必須成立（另一條可以成立，但唔一定）——
  呢個就係 {{t:either_or_constraint}}：
</p>

""" + formula("{{lbl:Standard Form|標準式（Either-or）}}", """
<span class="sym">g<sub>1</sub>(x) ≤ b<sub>1</sub></span> 或
<span class="sym">g<sub>2</sub>(x) ≤ b<sub>2</sub></span><br><br>
<span class="sym">g<sub>1</sub>(x) ≤ b<sub>1</sub> + My</span><br>
<span class="sym">g<sub>2</sub>(x) ≤ b<sub>2</sub> + M(1 − y)</span><br>
<span class="sym">y</span> binary
""", """
呢度 M 必須令 <span class="sym">g<sub>1</sub>(x) ≤ b<sub>1</sub> + M</span> 同
<span class="sym">g<sub>2</sub>(x) ≤ b<sub>2</sub> + M</span> 對每個可行
<span class="sym">x</span> 都成立。如果兩條約束嘅右邊項唔同，
兩個 M 可以唔同 —— 講義有時會分開寫。
""") + r"""

""" + subhead("2.6", "用於經濟數量嘅 Either-or") + r"""

<p>
  一個常見特例：某件產品要麼完全唔生產，要麼就生產一個有經濟意義嘅數量
  （Economic Quantity）。
</p>

""" + formula("{{lbl:Standard Form|標準式（Economic Quantity）}}", """
<span class="sym">x = 0</span> 或 <span class="sym">x ≥ k > 0</span><br><br>
<span class="sym">x ≤ My</span><br>
<span class="sym">k − x ≤ M(1 − y)</span><br>
<span class="sym">x ≥ 0</span>, &nbsp; <span class="sym">y</span> binary
""", """
第一條 <span class="sym">x ≤ My</span> 保證唔生產嗰陣
<span class="sym">x = 0</span>；第二條保證一生產就至少要 <span class="sym">k</span>。
兩條一齊先係完整嘅意思。
""") + r"""

<p>
  <strong>做過嘅例子</strong>（Example 2.15）。資源分配問題，
  每件產品最少要 1000 件先有經濟效益。
</p>

""" + eq("{{lbl:Model|模型}}", """
Max z = 2x<sub>1</sub> + 3x<sub>2</sub> + 4x<sub>3</sub><br>
s.t. &nbsp; 2x<sub>1</sub> + 5x<sub>2</sub> + 8x<sub>3</sub> ≤ 6000 &nbsp;<span style="color:var(--ink-ghost)">(鋼)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 30x<sub>1</sub> + 25x<sub>2</sub> + 40x<sub>3</sub> ≤ 60000 &nbsp;<span style="color:var(--ink-ghost)">(人工)</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>1</sub> ≤ M<sub>1</sub> y<sub>1</sub> &nbsp;&nbsp;&nbsp; 1000 − x<sub>1</sub> ≤ M<sub>1</sub>(1 − y<sub>1</sub>)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>2</sub> ≤ M<sub>2</sub> y<sub>2</sub> &nbsp;&nbsp;&nbsp; 1000 − x<sub>2</sub> ≤ M<sub>2</sub>(1 − y<sub>2</sub>)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>3</sub> ≤ M<sub>3</sub> y<sub>3</sub> &nbsp;&nbsp;&nbsp; 1000 − x<sub>3</sub> ≤ M<sub>3</sub>(1 − y<sub>3</sub>)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; x<sub>j</sub> ≥ 0, integer; &nbsp; y<sub>j</sub> binary
""", "Example 2.15") + r"""

""" + table("{{lbl:Computing M|計 big-M}}", ["變數", "緊約束", "M"], [
    ["<span class='sym'>x</span><sub>1</sub>", "2x<sub>1</sub> ≤ 6000; 30x<sub>1</sub> ≤ 60000",
     "min{6000/2, 60000/30} = <strong>2000</strong>"],
    ["<span class='sym'>x</span><sub>2</sub>", "5x<sub>2</sub> ≤ 6000; 25x<sub>2</sub> ≤ 60000",
     "min{6000/5, 60000/25} = <strong>1200</strong>"],
    ["<span class='sym'>x</span><sub>3</sub>", "8x<sub>3</sub> ≤ 6000; 40x<sub>3</sub> ≤ 60000",
     "min{6000/8, 60000/40} = <strong>1000</strong>"],
], aligns=["l", "l", "l"]) + r"""

""" + subhead("2.7", "N 選 K 個 — k-out-of-N Constraint") + r"""

<p>當 N 條候選約束之中<strong>剛好 K 條</strong>必須成立：</p>

""" + formula("{{lbl:Standard Form|標準式（k-out-of-N）}}", """
<span class="sym">g<sub>i</sub>(x) ≤ b<sub>i</sub> + M(1 − y<sub>i</sub>)</span>, &nbsp; i = 1, …, N<br>
<span class="sym">Σ<sub>i=1</sub><sup>N</sup> y<sub>i</sub> = K</span><br>
<span class="sym">y<sub>i</sub></span> binary
""", """
用同一個 M 對所有約束都成立嘅前提係：每個
<span class="sym">g<sub>i</sub>(x) − b<sub>i</sub></span> 喺 {{t:feasible_region}} 上面都有同一個 M 做上界。
如果唔係，就要逐個計 M。
""") + r"""

""" + subhead("2.8", "If-then Constraint（條件約束）") + r"""

<p>當一個條件觸發另一個條件：</p>

""" + formula("{{lbl:Standard Form|標準式（If-then）}}", """
<span class="sym">h(x) > 0</span> ⇒ <span class="sym">g(x) ≥ 0</span><br><br>
<span class="sym">−g(x) ≤ My</span><br>
<span class="sym">h(x) ≤ M(1 − y)</span><br>
<span class="sym">y</span> binary
""", """
讀法：<span class="sym">y = 1</span> 嗰陣，第一條變成
<span class="sym">−g(x) ≤ M</span>（鬆緊）而第二條變成
<span class="sym">h(x) ≤ 0</span>（即觸發咗）。
<span class="sym">y = 0</span> 嗰陣就相反。M 必須令
<span class="sym">−g(x) ≤ M</span> 同 <span class="sym">h(x) ≤ M</span>
對所有可行解都成立。
""") + r"""

<p>
  <strong>做過嘅例子</strong>（Example 2.16）。喺資本預算問題入面，
  如果揀咗項目 1，就唔可以再揀其他項目。M = 4：
</p>

""" + eq("{{lbl:Model|模型}}", """
y<sub>2</sub> + y<sub>3</sub> + y<sub>4</sub> + y<sub>5</sub> ≤ M y<sub>6</sub><br>
y<sub>1</sub> ≤ M(1 − y<sub>6</sub>)<br>
y<sub>6</sub> binary
""", "Example 2.16") + r"""

""" + subhead("2.9", "一般整數變數嘅二元表示 — Binary Representation") + r"""

<p>
  任何有界整數變數都可以用二進制寫，咁就將
  {{t:pure_integer_programming}} 變成 {{t:binary_integer_programming}}。
  呢招間中有用，但會令變數數目膨脹 —— 只喺題目要求時先用。
</p>

""" + formula("{{lbl:Binary Representation|二元表示等價關係}}", """
<span class="sym">0 ≤ x ≤ u</span>, integer &nbsp;&nbsp;⇔&nbsp;&nbsp;
<span class="sym">x = Σ<sub>i=0</sub><sup>N</sup> 2<sup>i</sup> y<sub>i</sub></span>,
&nbsp; <span class="sym">y<sub>i</sub></span> binary<br>
其中 N 揀到啱 <span class="sym">2<sup>N</sup> ≤ u &lt; 2<sup>N+1</sup></span>
""", """
例：<span class="sym">0 ≤ x<sub>1</sub> ≤ 5</span> ⟹
<span class="sym">x<sub>1</sub> = y<sub>0</sub> + 2y<sub>1</sub> + 4y<sub>2</sub></span>；
<span class="sym">0 ≤ x<sub>2</sub> ≤ 10</span> ⟹
<span class="sym">x<sub>2</sub> = y<sub>3</sub> + 2y<sub>4</sub> + 4y<sub>5</sub> + 8y<sub>6</sub></span>。
""") + r"""

<div class="rule">答題流程 — 由題目到模型（Formulation Procedure）</div>

""" + steps([
    ("讀題：搵出所有決策變數",
     "每一個“有冇”“邊個”“幾多”都對應一個變數。"
     "先寫低變數同佢嘅意思，之後先寫任何式。"),
    ("寫目標函數",
     "全部收益減全部成本。如果有“或者”嘅成分，"
     "就要加入大 M 成本或者成個目標函數分段處理。"),
    ("逐條抄寫資源約束",
     "每條資源一行，右邊寫可用量。唔好漏。"),
    ("處理邏輯條件",
     "對住上表逐個對：either-or → 加 y 同大 M；"
     "if-then → 用 <span class=\"sym\">x ≤ My</span>；"
     "k-out-of-N → 加 <span class=\"sym\">Σy ≤ k</span>。"),
    ("計 big-M，逐個寫工作",
     "對每個變數，取所有含佢嘅約束嘅最小比值；"
     "呢個就係 {{t:big_m_constant}} 嘅正確定義。"),
    ("檢查：模型線性嗎？變數都定義咗嗎？",
     "如果見到 <span class=\"sym\">x<sub>i</sub>x<sub>j</sub></span>，"
     "就代表你寫錯咗，要用二元變數改寫。"),
]) + r"""

<div class="rule">big-M 計算器 — 填數即刻知道 M 要幾大</div>

""" + tool("big-M Constant / IP 建模助手", big_m_calc(), "互動工具", """
輸入你條約束嘅左邊（用 <code>x₁</code>、<code>x₂</code> 代表變數）同各變數嘅上下界，
佢會話你知呢條係 ≤ 定 ≥ 型、要唔要用 big-M，
同埋 <strong>M 嘅最細安全值</strong>。

用嘅時候記住：<strong>M 要夠大令約束自動滿足，但唔好離譜</strong>。
2526 嗰條題就係因為咁，M₁ = 50、M₂ = 80、M₃ = 75 全部都有理據。
""") + r"""

<div class="rule">對照速查</div>

<div class="grid grid--2">
  <div class="card">
    <p class="card__tag">記號</p>
    <h3>考官預期嘅符號</h3>
    <p style="margin-bottom:.6rem"><span class="sym">z</span> = 總利潤（或總成本） &nbsp;·&nbsp;
    <span class="sym">x<sub>j</sub></span> = 活動 <em>j</em> 嘅數量 &nbsp;·&nbsp;
    <span class="sym">y<sub>j</sub></span> = 活動 <em>j</em> 嘅二元指示（Binary Indicator Variable） &nbsp;·&nbsp;
    <span class="sym">M</span> = big-M 常數（Big-M Constant）</p>
    <p style="margin:0">永遠要明確引入 <span class="sym">z</span> 做
      {{t:objective_function}} 值。
      呢個值一個分，而且令模型易明。</p>
  </div>
  <div class="card">
    <p class="card__tag">2526 嗰條題</p>
    <h3>big-M 完整推導</h3>
    <p>考試第 1(b) 題要求你加一個“最多兩種產品”嘅限制，
      同時為每個 M 提出理據。點解
      <span class="sym">M<sub>1</sub>&nbsp;=&nbsp;50</span>、
      <span class="sym">M<sub>2</sub>&nbsp;=&nbsp;80</span>、
      <span class="sym">M<sub>3</sub>&nbsp;=&nbsp;75</span> 嘅完整推導，
      見 <a href="exam-final-2526.html#q1">2526 逐題解</a>。</p>
  </div>
</div>

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/lec-ch02.pdf", "第 2 章 — 整數規劃（講義，131 頁）", "§2.1 類型 · §2.2 觀點 · §2.3 建模技巧"),
    ("assets/pdf/lec-ch02-TORA.pdf", "第 2 章 — TORA 課本配套", "同一啲例題嘅軟件練習"),
    ("assets/pdf/tut-01.pdf", "教程 1", "整數規劃基礎"),
    ("assets/pdf/tut-02.pdf", "教程 2", "IP 建模技巧"),
    ("assets/pdf/hw-1.pdf", "作業 1 — IP 建模", "連聲明表格"),
    ("assets/pdf/hw-1-solutions.pdf", "作業 1 — 官方解答", ""),
]) + r"""

<div class="note note--key">
  <p class="note__label">下一步</p>
  <p style="margin:0">
    模型只係本章一半。繼續去
    <a href="ch3-bnb.html"><strong>列舉法與分支定界</strong></a>，
    嗰度會將你啱啱建好嘅模型求解 —— 亦都係方格紙規定真正生效嘅地方。
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "ch2-ip.html"
    out.write_text(page(
        slug="ch2-ip.html",
        title="整數規劃 — 建模",
        crumb="<b>第 2 章</b> · 整數規劃 — 建模",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
