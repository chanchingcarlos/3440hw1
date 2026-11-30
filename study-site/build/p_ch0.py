#!/usr/bin/env python3
"""Build ch0-background.html — 第 3 章：數學基礎。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, docs, note, table, eq, formula, ans, trap, steps, rule, subhead,
                   tool, definite_checker, kcards, term, term_first, term_label,
                   term_note, reset_terms)

reset_terms()

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">第 3 章 · 非線性規劃 — §3.1 數學基礎</p>
  <h1>數學基礎</h1>
  <p class="masthead__lede">
    集合、凸性、微積分、泰勒定理，同埋判斷矩陣正定嘅三個方法。
    第二部分每一條題都要用到呢度嘅工具 —— 特別係 Sylvester 準則，
    佢係決定一個駐點係咪嚴格局部極小嘅唯一工具。
  </p>
  <p class="masthead__note">
    <strong>呢章要點</strong>　呢章本身唔會出大題，但係其他章嘅證明題全部靠佢。
    記住 Sylvester 準則要寫“首領主子式”而唔係“所有主子式”——呢個係最常見扣分位。
  </p>
</div>

<div class="rule">§3.1 — 集合（Sets）</div>

""" + table("", ["記號", "定義"], [
    ["{a, b}", "剛好包含兩個元素嘅集合"],
    ["(a, b)", "{x : a &lt; x &lt; b} — 開區間"],
    ["[a, b]", "{x : a ≤ x ≤ b} — 閉區間"],
    ["(a, b]", "{x : a &lt; x ≤ b}"],
    ["[a, b)", "{x : a ≤ x &lt; b}"],
    ["ℝ<sup>n</sup>", "{[x<sub>1</sub>,…,x<sub>n</sub>]<sup>T</sup> : −∞ &lt; x<sub>j</sub> &lt; +∞}"],
], aligns=["l", "l"]) + r"""

""" + subhead("3.1", "考試會問嘅性質") + r"""

<p>
  當題目問“S 係開定閉？有界？凸？內部係咩？”，
  通常只想要一個簡短嘅分類，唔使過程。呢啲要記熟：
</p>

""" + table("{{lbl:Set Properties|集合性質}}", ["性質", "判斷方法", "例子"], [
    ["<strong>開集</strong>", "S 內每個點都係一個完全包含喺 S 內嘅球嘅中心",
     "ℝ<sup>n</sup>、∅、(a, b) 係開嘅。(a, b] <em>唔係</em>。"],
    ["<strong>閉集</strong>", "補集 S′ 係開嘅",
     "ℝ<sup>n</sup>、∅、[a, b] 係閉嘅。(a, b) <em>唔係</em>。"],
    ["<strong>內部</strong>", "S 內可以作為球心嘅點嘅集合",
     "int(a, b) = (a, b)；int(a, b] = (a, b)；int[a, b) = (a, b)。"],
    ["<strong>有界</strong>", "可以被一個半徑夠大嘅球包含",
     "(a, b) 同 [a, b] 都係有界嘅。"],
    ["<strong>緊緻</strong>", "閉而且有界",
     "[a, b] 係緊緻嘅。"],
    ["<strong>凸（Convex）</strong>", "對所有 λ ∈ [0, 1]，λx̄ + (1−λ)x̂ ∈ S",
     "{x : Ax ≤ b} 係凸嘅。"],
], aligns=["l", "l", "l"]) + r"""

""" + trap("""
<p style="margin:0">
只有 ℝ<sup>n</sup> 同 ∅ 先至同時開又閉。
如果題目問“開定閉定兩者都定都唔係”，除非係呢兩個特例，
否則答案<em>唔係</em>“兩者都”。另外要記住：
<strong>凸唔要求集合閉</strong> —— 開區間都係凸嘅。
</p>
""") + r"""

""" + subhead("3.2", "凸函數與凹函數（Convex and Concave Functions）") + r"""

""" + formula("{{lbl:Definition (univariate)|定義（單變數）}}", """
<span class="sym">f</span> 係<strong>凸（Convex）</strong> ⟺
<span class="sym">f(λx̄ + (1−λ)x̂) ≤ λf(x̄) + (1−λ)f(x̂)</span>，對所有 <span class="sym">0 &lt; λ &lt; 1</span><br>
<span class="sym">f</span> 係<strong>嚴格凸（Strictly Convex）</strong> ⟺ 將 <span class="sym">≤</span> 換成 <span class="sym">&lt;</span><br>
<span class="sym">f</span> 係<strong>凹</strong> ⟺ <span class="sym">−f</span> 係凸（等價地，<span class="sym">≤</span> 換成 <span class="sym">≥</span>）
""", """
<strong>答題要寫嘅句式：</strong>
“<span class="sym">f</span> is strictly convex since <span class="sym">f″(x) &gt; 0</span>
for all <span class="sym">x</span>”。呢句照抄就得。
""") + r"""

""" + formula("{{lbl:Tests to Remember|要記嘅測試}}", """
<b>單變數</b>（如果 <span class="sym">f″</span> 處處存在）：<br>
&nbsp;&nbsp;凸 ⟺ <span class="sym">f″(x) ≥ 0</span> &nbsp;·&nbsp;
嚴格凸如果 <span class="sym">f″(x) &gt; 0</span>（充分但非必要）<br>
&nbsp;&nbsp;凹 ⟺ <span class="sym">f″(x) ≤ 0</span> &nbsp;·&nbsp;
嚴格凹如果 <span class="sym">f″(x) &lt; 0</span>（充分但非必要）<br><br>
<b>多變數</b>（如果所有二階偏導都存在）：<br>
&nbsp;&nbsp;凸 ⟺ <span class="sym">∇²f(x)</span> 對所有 <span class="sym">x</span> 半正定（PSD）<br>
&nbsp;&nbsp;嚴格凸如果 <span class="sym">∇²f(x)</span> 對所有 <span class="sym">x</span> 正定（PD，充分但非必要）<br>
&nbsp;&nbsp;凹 ⟺ <span class="sym">∇²f(x)</span> 對所有 <span class="sym">x</span> 半負定<br>
&nbsp;&nbsp;嚴格凹如果 <span class="sym">∇²f(x)</span> 對所有 <span class="sym">x</span> 負定（充分但非必要）
""", """
單變數嗰啲係<strong>等價</strong>；多變數嘅“嚴格”情形只係充分條件。
考試會利用呢點：它要求你用 {{t:hessian_matrix}} 正定去證明嚴格凸 —— 咁做係啱嘅。
""") + r"""

<p>
  <strong>分類例子</strong>（講義）：<span class="sym">f(x) = x<sup>2</sup></span> 同
  <span class="sym">f(x) = x<sup>4</sup></span> 喺 ℝ 上係嚴格凸嘅；
  <span class="sym">f(x) = x</span> 同時係凸又係凹，但嚴格而言兩者都唔係；
  <span class="sym">f(x) = |x|</span> 係凸嘅，但<em>唔係</em>嚴格凸。
</p>

<div class="rule">§3.4 — 對稱矩陣嘅定性（Definiteness of Symmetric Matrices）</div>

<p>
  呢個係第二部分最多被用到嘅工具。總共有三個測試：
  {{t:positive_definite}}、{{t:positive_semidefinite}}、{{t:indefinite}}。
  最重要嘅係知道每條題目要求邊一個，同埋每個測試究竟要求啲咩。
  呢三個定性分別係 {{t:positive_definite}}、{{t:positive_semidefinite}}、{{t:indefinite}}。
</p>

""" + table("{{lbl:Three Tests|三個定性測試}}", ["測試", "正定 iff", "半正定 iff", "代價"], [
    ["<strong>特徵值</strong>（Eigenvalues）",
     "所有特徵值都係實而且正",
     "所有特徵值都係實而且非負",
     "要計特徵多項式"],
    ["<strong>首領主子式</strong><br>（Sylvester's Criterion）",
     "所有<em>首領</em>主子式都為正（Leading Principal Minors）：<br>a<sub>11</sub> &gt; 0，左上 2×2 行列式 &gt; 0，…",
     "—（一般情況唔適用）",
     "<strong>最易用</strong> —— 唔使計特徵值"],
    ["<strong>主子式</strong>（All Principal Minors）",
     "所有主子式都為正",
     "所有主子式都非負",
     "指數級；很少用"],
], aligns=["l", "l", "l", "l"]) + r"""

""" + formula("{{lbl:Leading Principal Minors Test|首領主子式測試}}", """
A（實對稱）係<strong>正定</strong> ⟺<br>
&nbsp;&nbsp; a<sub>11</sub> &gt; 0,&nbsp;&nbsp;
det[[a<sub>11</sub>, a<sub>12</sub>],[a<sub>21</sub>, a<sub>22</sub>]] &gt; 0,&nbsp;&nbsp;… ,&nbsp;&nbsp;
det[[a<sub>11</sub>,…,a<sub>1n</sub>],[…, …], […, a<sub>nn</sub>]] &gt; 0
""", """
<strong>二維情況（考試最常用）：</strong>
正定 ⟺ <span class="sym">a<sub>11</sub> &gt; 0</span> 且
<span class="sym">a<sub>11</sub>a<sub>22</sub> − a<sub>12</sub>² &gt; 0</span>。
""") + r"""

""" + tool("2×2 Hessian Positive Definiteness Checker", definite_checker(), "互動工具", """
考試成日都要判斷一個 2×2 對稱矩陣係正定、半正定、定係不定。
填入三個數，佢即刻會幫你計行列式同畀結論，
仲會話你知呢個結論對答題簿有咩意義（正定 → 嚴格凸 → 係極小點）。
""") + r"""

""" + trap("""
<p style="margin:0">
<strong>首領</strong>主子式（左上角 <span class="sym">k×k</span> 子矩陣，按次序嘅行列式）
測試正定；<strong>所有</strong>主子式（刪走對應行列得到嘅任何子矩陣）
測試半正定。常見錯誤係引用“all principal minors”去答一條要求
{{t:sylvesters_criterion}} 嘅題目 —— 亦都常見有個矩陣通得過一個測試但通唔過另一個。
</p>
""") + r"""

<p>
  <strong>負定</strong>用將正定測試套落 <span class="sym">−A</span> 嚟測試。
  如果一個矩陣既唔係半正定又唔係半負定，就係 <strong>{{t:indefinite}}（不定）</strong>。
</p>

""" + eq("{{lbl:Worked Example — Indefinite|做過嘅例子 — 不定}}", """
f(x) = 3x<sub>1</sub><sup>2</sup> + 4x<sub>1</sub>x<sub>2</sub> + x<sub>2</sub><sup>2</sup><br><br>
∇²f = [[6, 4],[4, 2]] &nbsp;&nbsp;·&nbsp;&nbsp; 特徵值 8 同 0 &nbsp;→&nbsp; 半正定
""", "Example 3.17") + r"""

""" + eq("{{lbl:Worked Example — Strictly Concave|做過嘅例子 — 嚴格凹}}", """
f(x) = x<sub>1</sub>x<sub>2</sub> − x<sub>2</sub><sup>2</sup> − 2x<sub>2</sub><sup>2</sup>
係 ℝ<sup>2</sup> 上嘅<em>嚴格凹</em>函數
""", "Example 3.16") + r"""

<div class="rule">§3.2 — 微積分溫習（Calculus Revision）</div>

<p>講義嘅微分表，按你會用到嘅次序排：</p>

""" + eq("{{lbl:Derivatives|導數表}}", """
d/dx c = 0 &nbsp;&nbsp;·&nbsp;&nbsp; d/dx cx = c &nbsp;&nbsp;·&nbsp;&nbsp; d/dx x<sup>c</sup> = cx<sup>c−1</sup><br><br>
d/dx e<sup>x</sup> = e<sup>x</sup> &nbsp;&nbsp;·&nbsp;&nbsp; d/dx c<sup>x</sup> = c<sup>x</sup> ln c &nbsp;(c &gt; 0)<br>
d/dx ln x = 1/x &nbsp;(x &gt; 0) &nbsp;&nbsp;·&nbsp;&nbsp; d/dx log<sub>c</sub> x = 1/(x ln c)<br>
d/dx x<sup>x</sup> = x<sup>x</sup>[1 + ln x]<br><br>
d/dx sin x = cos x &nbsp;&nbsp;·&nbsp;&nbsp; d/dx cos x = −sin x &nbsp;&nbsp;·&nbsp;&nbsp; d/dx tan x = sec²x<br>
d/dx sec x = sec x tan x &nbsp;&nbsp;·&nbsp;&nbsp; d/dx csc x = −csc x cot x &nbsp;&nbsp;·&nbsp;&nbsp; d/dx cot x = −csc²x
""") + r"""

""" + eq("{{lbl:Product and Quotient Rules|乘積法則與商法則}}", """
d/dx [f·g] = f′g + fg′<br>
d/dx [f/g] = (f′g − fg′)/g², &nbsp; g ≠ 0<br>
d/dx f(g(x)) = [df/dg](g(x)) · g′(x)<br>
d/dx [f(g(x))·h(x)] = f(g(x))·[f′(g(x))·g′(x) + ln(f(x))·h′(x)]
""") + r"""

<div class="note note--key">
  <p class="note__label">最值得背嘅一條恆等式</p>
  <p style="margin:0">
    <span style="font-family:var(--mono);font-size:0.9em">d/dx [f(g(x))·h(x)] = f(g(x))[f′(g(x))·g′(x) + ln(f(x))·h′(x)]</span>
    喺課程本身嘅例題入面出現過。如果你喺一條乘積題度卡住，
    其中一個因數本身又係 <span class="sym">x</span> 嘅函數，就用呢條。
  </p>
</div>

""" + subhead("3.3", "泰勒定理") + r"""

""" + formula("{{lbl:Taylor Expansion|泰勒展開（二階）}}", """
<span class="sym">f(x) = P<sub>k</sub>(x) + R<sub>k</sub>(x)</span><br><br>
<span class="sym">P<sub>k</sub>(x) = f(c) + f′(c)(x−c) + f″(c)/2! · (x−c)² + … + f<sup>(k)</sup>(c)/k! · (x−c)<sup>k</sup></span><br>
<span class="sym">R<sub>k</sub>(x) = f<sup>(k+1)</sup>(h(x))/(k+1)! · (x−c)<sup>k+1</sup></span>
""", """
<strong>用嘅地方：</strong>牛頓法就係將 <span class="sym">f</span> 局部近似成二次函數，
然後準確咁最小化嗰個二次函數。見
<a href="ch5-nlp-nd.html">第 3 章 §3.3</a>。
""") + r"""

""" + eq("{{lbl:Multivariate Form|多變數形式}}", """
<b>一階</b>（f ∈ C²(S)）: &nbsp; P<sub>1</sub>(x) = f(c) + ∇f(c)<sup>T</sup>(x − c)<br>
<b>二階</b>（f ∈ C³(S)）: &nbsp; P<sub>2</sub>(x) = f(c) + ∇f(c)<sup>T</sup>(x − c) + ½(x − c)<sup>T</sup>∇²f(c)(x − c)
""") + r"""

<p>
  <strong>做過嘅例子</strong>（Example 3.13）。取
  <span class="sym">f(x) = x<sub>1</sub><sup>3</sup> + 5x<sub>1</sub><sup>2</sup>x<sub>2</sub> +
  7x<sub>1</sub>x<sub>2</sub><sup>2</sup> + 2x<sub>2</sub><sup>3</sup></span>，
  <span class="sym">c = [−2, 3]<sup>T</sup></span>：
</p>

""" + eq("{{lbl:Value at c|在 c 處嘅值}}", """
f(c) = −20, &nbsp; ∇f(c) = [15, −10]<sup>T</sup>, &nbsp; ∇²f(c) = [[18, 22],[22, 8]]<br><br>
P<sub>2</sub>(x) = −20 + [15, −10][x<sub>1</sub>+2, x<sub>2</sub>−3]<sup>T</sup> + ½[x<sub>1</sub>+2, x<sub>2</sub>−3][[18,22],[22,8]][x<sub>1</sub>+2, x<sub>2</sub>−3]<sup>T</sup>
""", "Example 3.13") + r"""

<p>
  檢查：<span class="sym">f(−1.9, 3.2) = −19.755</span> 而
  <span class="sym">P<sub>2</sub>(−1.9, 3.2) = −19.81</span> —— 準確到 3 位數字。
  考試要求嘅正正就係呢類比較，然後再答近似達到幾多個有效數字。
</p>

<div class="rule">§3.5 — 最優化概念（Optimality Concepts）</div>

""" + eq("{{lbl:Definitions|定義}}", """
<b>Weierstrass 定理。</b>連續 f 喺緊緻集合 S 上一定取到最小值。<br><br>
<b>局部極小點（Local Minimizer）。</b>存在 <span class="sym">ε &gt; 0</span> 使得對所有
<span class="sym">x ∈ S ∩ N<sub>ε</sub>(x*)</span> 都有 <span class="sym">f(x) ≥ f(x*)</span>。<br>
<b>{{t:strict_local_minimizer}}。</b>對所有 <span class="sym">x ∈ S ∩ N<sub>ε</sub>(x*)</span>、
<span class="sym">x ≠ x*</span> 都有 <span class="sym">f(x) &gt; f(x*)</span>。<br>
<b>全域極小點（Global Minimizer）。</b>對所有 <span class="sym">x ∈ S</span> 都有 <span class="sym">f(x) ≥ f(x*)</span>。<br>
<b>嚴格全域極小點。</b>全域兼嚴格局部。
""") + r"""

<p>
  <strong>全域最優性有保證嘅情況：</strong>{{t:feasible_region}} 係凸嘅<em>而且</em>
  目標函數係凸嘅。其他所有情況，理論只會搵到<em>局部</em>極小點 ——
  呢個正正就係二階條件之所以重要嘅原因。
</p>

""" + eq("{{lbl:General Iterative Scheme|一般迭代格式}}", """
<b>步驟 1。</b>由一個可行解 <span class="sym">x ∈ S</span> 開始。<br>
<b>步驟 2。</b>檢查停止準則（例如最優性條件）是否滿足。滿足就停。<br>
<b>步驟 3。</b>移到一個更好嘅可行解，返回步驟 2。
""") + r"""

<div class="rule">呢一章點樣出現喺考試（How This Appears in the Exam）</div>

""" + table("", ["位置", "考咗啲咩"], [
    ["1718 期中第 4 題（32 分）",
     "集合性質（開/閉/有界/凸/內部）、梯度、Hessian、<span class='sym'>∇²f(1,0)</span> 嘅特徵值同定性、"
     "二階泰勒近似（Taylor Expansion），以及近似達到幾多個有效數字。"],
    ["作業 2 第 4–6 題",
     "同樣三個主題當成獨立題目：集合分析、特徵值同三個測試各自嘅定性、泰勒展開。"],
    ["每一條二階條件",
     "Sylvester 準則就係決定一個駐點係咪嚴格局部極小嘅工具。"],
], aligns=["l", "l"]) + r"""

<div class="rule">答題流程 — 正定性判斷（Definiteness Procedure）</div>

""" + steps([
    ("第一步：計 Hessian",
     "逐個二階偏導，砌成對稱矩陣。記得對稱位置要一致。"),
    ("第二步：睇題目要邊個測試",
     "如果題目指定 Sylvester 準則，就用首領主子式；"
     "如果題目問特徵值，就計特徵多項式。"),
    ("第三步：二維情況用最短路",
     "<span class=\"sym\">a₁₁ &gt; 0</span> 且 <span class=\"sym\">a₁₁a₂₂ − a₁₂² &gt; 0</span> ⟹ 正定。"
     "只需兩個判斷。"),
    ("第四步：寫結論句",
     "“Its leading principal minors are 3 and 55. Both are positive, "
     "so ∇²f is positive definite by Sylvester's criterion.”"),
    ("第五步：連返去最優性",
     "如果係二階充分性，寫埋“Hence x* is a "
     "{{t:strict_local_minimizer}}.”"),
]) + r"""

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/lec-ch03.pdf", "第 3 章 — 數學基礎（講義，59 頁）", "集合 · 微積分 · 凸性 · 定性測試 · 最優化概念"),
    ("assets/pdf/tut-03.pdf", "教程 3", "基礎練習"),
    ("assets/pdf/hw-2.pdf", "作業 2", "凸性證明、特徵值、泰勒近似"),
    ("assets/pdf/hw-2-solutions.pdf", "作業 2 — 官方解答", ""),
    ("assets/pdf/midterm-1718.pdf", "1717–18 期中考", "第 4 題全部都係呢啲內容"),
]) + r"""

<div class="note note--key">
  <p class="note__label">下一步</p>
  <p style="margin:0">
    工具箱齊晒，去
    <a href="ch4-nlp-1d.html"><strong>第 3 章 §3.2 — 一維無約束最優化</strong></a>，
    嗰度住咗六種線搜索法。呢個係 2017 年至今<em>每份</em>考卷都出現嘅課題。
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "ch0-background.html"
    out.write_text(page(
        slug="ch0-background.html",
        title="數學基礎",
        crumb="<b>第 3 章</b> · 非線性規劃 — 數學基礎",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
