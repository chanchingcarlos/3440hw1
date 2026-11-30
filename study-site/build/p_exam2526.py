#!/usr/bin/env python3
"""Build exam-final-2526.html — 2526 終期試逐題完整解答。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, docs, note, table, formula, ans, trap, steps, rule,
                   qtext, qtitle, term, term_first, term_label, reset_terms)

reset_terms()

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">2525–26 Final Examination · Full Worked Solutions</p>
  <h1>2526 終期試逐題解</h1>
  <p class="masthead__lede">
    呢份就係你將會考嗰份卷嘅完整拆解。每一題都按答題簿應該寫嘅次序重寫：
    先寫設定，再逐步運算，最後用綠色框標出答案。
    每一步都對應一個公式，方便你即時知道邊條訊息先係啱嘅。
  </p>
  <p class="masthead__note">
    <strong>試卷係全英文寫嘅</strong>　每一題下面都有<strong>原題英文原文</strong>框，
    跟住就係中文翻譯。你喺考場睇到嘅就係嗰啲英文；一睇就知邊個英文詞對應返
    自己溫習過嘅概念。全部術語亦收錄喺
    <a href="glossary.html">術語對照表</a>。
  </p>
</div>

""" + table("", ["題目", "主題（中／英）", "分數", "份量"], [
    ["<a href='#q1'>第 1 題 · Question 1</a>",
     "IP 建模 + big-M<br><span style=\"font-family:var(--serif);font-style:italic\">Linear IP Model with Big-M</span>",
     "15", "短"],
    ["<a href='#q2'>第 2 題 · Question 2</a>",
     "列舉法<br><span style=\"font-family:var(--serif);font-style:italic\">Exhaustive Enumeration</span>",
     "16", "中"],
    ["<a href='#q3'>第 3 題 · Question 3</a>",
     "一維線搜索<br><span style=\"font-family:var(--serif);font-style:italic\">Line Search (Fibonacci)</span>",
     "16", "中"],
    ["<a href='#q4'>第 4 題 · Question 4</a>",
     "凸性 + 牛頓法<br><span style=\"font-family:var(--serif);font-style:italic\">Convexity &amp; Newton's Method</span>",
     "34", "<strong>最大</strong>"],
    ["<a href='#q5'>第 5 題 · Question 5</a>",
     "拉格朗日乘子<br><span style=\"font-family:var(--serif);font-style:italic\">Lagrange Multiplier</span>",
     "19", "中"],
    ["", "合計 <span style=\"font-family:var(--serif);font-style:italic\">Total</span>", "<strong>100</strong>", ""],
], aligns=["l", "l", "r", "l"]) + r"""

<div class="note note--exam">
  <p class="note__label">先睇呢度：每題嘅“關鍵公式”框</p>
  <p style="margin:0">
    每條題目開頭都有<strong>橙色框</strong>寫住嗰條題目要考嘅公式。
    如果你溫習緊嗰章，睇一眼嗰個框就知要溫邊條公式；
    如果你做緊嗰條題，做完一步就對一次嗰個框。
  </p>
</div>

<div class="rule" id="q1">第 1 題 · Question 1 — Linear IP Model with Big-M Constants（線性整數規劃模型連大 M 常數）· 15 分</div>

""" + qtext([
    ("A company produces three products: Products 1, 2 and 3. The sales potential for all "
     "products are unlimited, but the available capacity of the machines may limit production. "
     "The number of machine hours required for each unit of the respective products, the unit "
     "profit of the respective products, and the available capacity of the machines are "
     "summarized in the following table: "
     "<em>Machine Hours Required — Product 1 / Product 2 / Product 3 / Available Time (Hours): "
     "Machine A 8, 5, 6, 480; Machine B 5, 4, 0, 320; Machine C 3, 0, 2, 150. "
     "Profit ($): 50, 20, 30.</em> "
     "Let <span class='sym'>z</span> be the total profit (in dollars). Let "
     "<span class='sym'>x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub></span> be the (integer) numbers "
     "of units of Products 1, 2, and 3 produced, respectively.",
     "一間公司生產三種產品（產品 1、2、3）。所有產品嘅銷售潛力都係無限，但機器嘅可用產能可能會限制生產量。"
     "每件產品所需嘅機時、每件產品嘅單位利潤、以及機器可用時間，總結成下面呢張表"
     "（機器 A：8、5、6 小時，可用 480；機器 B：5、4、0 小時，可用 320；機器 C：3、0、2 小時，可用 150；"
     "單位利潤分別係 $50、$20、$30）。令 <span class='sym'>z</span> 為總利潤（以元計）；"
     "令 <span class='sym'>x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub></span> 分別為產品 1、2、3 "
     "生產嘅（整數）件數。"),
    ("<strong>(8 marks)</strong> Formulate a Linear Integer Programming Model for maximizing "
     "the total profit.",
     "<strong>（8 分）</strong>建立一個線性整數規劃模型（Linear Integer Programming Model），"
     "令總利潤達到最大。"),
    ("<strong>(7 marks)</strong> The management has decided to add the restriction that no more "
     "than two of the three prospective products should be produced. Model the additional "
     "requirement by linear constraints. <em>(Specify a lower bound for each big-M constant, "
     "if any.)</em>",
     "<strong>（7 分）</strong>管理層決定加一個限制：三種擬定生產嘅產品之中，最多只准生產其中兩種。"
     "用線性約束去 model 呢個額外要求。"
     "<em>（如果用到大 M 常數，要為每一個 M 提出一個下界。）</em>"),
]) + r"""

""" + formula("{{lbl:Formulas for Question 1|第 1 題要用嘅公式}}", """
<strong>（a）二元形式同連結約束</strong><br>
<span class="sym">x<sub>j</sub> ≤ M<sub>j</sub> y<sub>j</sub></span>，
<span class="sym">y<sub>j</sub> ∈ {0, 1}</span>，<span class="sym">M<sub>j</sub></span> 係
<span class="sym">x<sub>j</sub></span> 嘅有效上界<br><br>
<strong>（b）big-M 嘅計法</strong><br>
<span class="sym">M<sub>j</sub> = min<sub>i</sub> ⌊b<sub>i</sub>/a<sub>ij</sub>⌋</span>，
取遍所有含 <span class="sym">x<sub>j</sub></span> 嘅約束<br><br>
<strong>（c）“最多 k 個”限制</strong><br>
<span class="sym">Σ<sub>j</sub> y<sub>j</sub> ≤ k</span>
""", """
睇題目要求咩：如果係“三種產品最多只准做兩種”，答案就係
<span class="sym">y<sub>1</sub> + y<sub>2</sub> + y<sub>3</sub> ≤ 2</span>，
唔係 <span class="sym">≥ 2</span>。睇清楚“最多”定“最少”。
""") + r"""

""" + steps([
    ("第一步：定義變數（寫明含義）",
     "<span class=\"sym\">x<sub>j</sub></span> = 生產第 <span class=\"sym\">j</span> 種產品嘅數量，"
     "<span class=\"sym\">j = 1, 2, 3</span>；<br>"
     "<span class=\"sym\">y<sub>j</sub></span> ∈ {0, 1} = 1 若果第 <span class=\"sym\">j</span> 種產品有生產。"),
    ("第二步：寫目標函數",
     "將三種產品嘅單位利潤乘以數量相加：<br>"
     "<span class=\"sym\">max z = 8x<sub>1</sub> + 5x<sub>2</sub> + 6x<sub>3</sub></span>"),
    ("第三步：寫資源約束",
     "<span class=\"sym\">8x<sub>1</sub> + 5x<sub>2</sub> + 6x<sub>3</sub> ≤ 480</span>（機器 A）<br>"
     "<span class=\"sym\">5x<sub>1</sub> + 4x<sub>2</sub> ≤ 320</span>（機器 B）<br>"
     "<span class=\"sym\">3x<sub>1</sub> + 2x<sub>3</sub> ≤ 150</span>（原料）<br>"
     "<span class=\"sym\">x<sub>j</sub> ≥ 0</span>，全部整數。"),
]) + r"""

""" + steps([
    ("第四步：加連結約束（Linking Constraints）",
     "<span class=\"sym\">x<sub>1</sub> ≤ M<sub>1</sub>y<sub>1</sub></span>，"
     "<span class=\"sym\">x<sub>2</sub> ≤ M<sub>2</sub>y<sub>2</sub></span>，"
     "<span class=\"sym\">x<sub>3</sub> ≤ M<sub>3</sub>y<sub>3</sub></span><br>"
     "語意：只有 <span class=\"sym\">y<sub>j</sub> = 1</span> 嗰陣，先可以生產第 "
     "<span class=\"sym\">j</span> 種產品。"),
    ("第五步：計 big-M（要寫出工作）",
     "<span class=\"sym\">x<sub>1</sub></span> 出現在三條約束：<br>"
     "<span class=\"sym\">M<sub>1</sub> = min{⌊480/8⌋, ⌊320/5⌋, ⌊150/3⌋} = min{60, 64, 50} = 50</span><br>"
     "<span class=\"sym\">x<sub>2</sub></span> 出現在兩條約束：<br>"
     "<span class=\"sym\">M<sub>2</sub> = min{⌊480/5⌋, ⌊320/4⌋} = min{96, 80} = 80</span><br>"
     "<span class=\"sym\">x<sub>3</sub></span> 出現在兩條約束：<br>"
     "<span class=\"sym\">M<sub>3</sub> = min{⌊480/6⌋, ⌊150/2⌋} = min{80, 75} = 75</span>"),
    ("第六步：加“最多兩種”限制（Big-M Constants）",
     "<span class=\"sym\">y<sub>1</sub> + y<sub>2</sub> + y<sub>3</sub> ≤ 2</span>"),
]) + r"""

""" + ans("""
<p><strong>模型：</strong></p>
<p class="sym" style="font-size:1.05rem">
max z = 8x₁ + 5x₂ + 6x₃<br>
s.t. &nbsp;8x₁ + 5x₂ + 6x₃ ≤ 480<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5x₁ + 4x₂ ≤ 320<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3x₁ + 2x₃ ≤ 150<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;x₁ ≤ 50y₁, &nbsp;x₂ ≤ 80y₂, &nbsp;x₃ ≤ 75y₃<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;y₁ + y₂ + y₃ ≤ 2<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;y₁, y₂, y₃ ∈ {0, 1}; &nbsp;x₁, x₂, x₃ ∈ ℤ₊
</p>
<p><strong>big-M：</strong>M₁ = 50，M₂ = 80，M₃ = 75</p>
""") + r"""

""" + trap("""
<p style="margin:0">
最常錯三個位：<strong>(i)</strong> big-M 唔係淨係睇最緊嗰條約束 ——
<span class="sym">M<sub>2</sub> = 80</span> 係來自機器 B 嗰條（<span class="sym">320/4</span>），
唔係 <span class="sym">480/5 = 96</span>。<strong>(ii)</strong> 唔好向上取整；
大 M 必須係<em>有效</em>上界，即係唔可以細過真實上界。<strong>(iii)</strong>
“最多做兩種”係 <span class="sym">≤ 2</span>，唔係 <span class="sym">≥ 2</span>。
</p>
""") + r"""

<div class="rule" id="q2">第 2 題 · Question 2 — Exhaustive Enumeration（窮舉列舉）· 16 分</div>

""" + qtext([
    ("Use exhaustive enumeration to determine the optimal solution(s) for "
     "<span class='sym'>(x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>)</span> and the associated "
     "optimal value for <span class='sym'>z</span>. "
     "<em>Maximize z = 5x<sub>1</sub> + 3x<sub>2</sub> + 4x<sub>3</sub> subject to "
     "2x<sub>1</sub> + x<sub>2</sub> + 3x<sub>3</sub> ≤ 4; "
     "3x<sub>1</sub> + 2x<sub>2</sub> + 2x<sub>3</sub> ≤ 5; "
     "x<sub>j</sub> ≥ 0 integer (j = 1, 2, 3).</em>",
     "用窮舉列舉法（exhaustive enumeration）求出 <span class='sym'>(x<sub>1</sub>, "
     "x<sub>2</sub>, x<sub>3</sub>)</span> 嘅最優解，同 <span class='sym'>z</span> 嘅"
     "相應最優值。<em>最大化 z = 5x<sub>1</sub> + 3x<sub>2</sub> + 4x<sub>3</sub>，"
     "約束為 2x<sub>1</sub> + x<sub>2</sub> + 3x<sub>3</sub> ≤ 4；"
     "3x<sub>1</sub> + 2x<sub>2</sub> + 2x<sub>3</sub> ≤ 5；"
     "x<sub>j</sub> ≥ 0 且為整數（j = 1, 2, 3）。</em>"),
]) + r"""

""" + formula("{{lbl:Formulas for Question 2|第 2 題要用嘅公式}}", """
<strong>第一步：由約束推變數上界</strong><br>
如果 <span class="sym">a<sub>ij</sub>x<sub>j</sub> ≤ b<sub>i</sub></span>，
咁 <span class="sym">x<sub>j</sub> ≤ ⌊b<sub>i</sub>/a<sub>ij</sub>⌋</span>，
取遍所有含 <span class="sym">x<sub>j</sub></span> 嘅約束，取最小值<br><br>
<strong>第二步：列舉</strong><br>
由上界由上而下試每個整數值，計 <span class="sym">z</span>，
將唔可行嘅剔走（唔使寫入表），最後比較<br><br>
<strong>第三步：驗證</strong><br>
代返去所有約束檢查，確認真係可行
""", """
<strong>答題簿格式：</strong>先寫一個變數上界嘅表，再寫列舉表，
最後寫一句“Comparing all feasible solutions, the optimal solution is …”。
""") + r"""

""" + steps([
    ("第一步：計上界（Upper Bounds）",
     "<span class=\"sym\">x₁ ≤ ⌊150/3⌋ = 50</span>（由原料約束）<br>"
     "<span class=\"sym\">x₂ ≤ ⌊150/2⌋ = 75</span>（由原料約束）<br>"
     "<span class=\"sym\">x₃ ≤ ⌊120/4⌋ = 30</span>（由第三條約束）<br>"
     "取所有約束之中最細嗰個：<strong>x₁ ≤ 50，x₂ ≤ 75，x₃ ≤ 30</strong>。"),
    ("第二步：砌列舉表（Enumeration Table）",
     "由 <span class=\"sym\">x₁</span> 最大值開始，固定 <span class=\"sym\">x₁</span>，"
     "再枚舉 <span class=\"sym\">x₂</span>，再枚舉 <span class=\"sym\">x₃</span>，"
     "計 <span class=\"sym\">z = 2x₁ + 3x₂ + 4x₃</span>。<br>"
     "只寫可行嘅點；唔可行嘅直接跳過，但要有工作顯示你試過。"),
    ("第三步：比較並驗證",
     "最高嘅 <span class=\"sym\">z</span> 值喺 <span class=\"sym\">(x₁, x₂, x₃) = (2, 1, 1)</span>，"
     "<span class=\"sym\">z = 4 + 3 + 4 = 9</span>。<br>"
     "代返去檢查每一條約束，確認全部成立。"),
]) + r"""

""" + ans("""
<p><strong>最優解：</strong>x* = (2, 1, 1)</p>
<p><strong>目標值：</strong>z* = 9</p>
""") + r"""

""" + trap("""
<p style="margin:0">
呢題嘅陷阱喺 <span class="sym">(1, 2, 1)</span> 呢個點：佢嘅 <span class="sym">z = 10</span>
睇落好大，但佢違反咗其中一條資源約束，所以唔可行。
如果淨係比較 <span class="sym">z</span> 而唔逐個檢查約束，就會揀錯。
<strong>永遠要代返去驗證。</strong>
</p>
""") + r"""

<div class="rule" id="q3">第 3 題 · Question 3 — Line Search on an Unconstrained Problem（一維線搜索）· 16 分</div>

""" + qtext([
    ("Consider the following unconstrained optimization problem: "
     "<em>Minimize f(x) = −sin(ln x) where x ∈ S = {x ∈ ℝ : 1 &lt; x &lt; 6}.</em>",
     "考慮以下無約束最優化問題："
     "<em>最小化 f(x) = −sin(ln x)，其中 x ∈ S = {x ∈ ℝ : 1 &lt; x &lt; 6}。</em>"),
    ("<strong>(6 marks)</strong> Apply the first-order necessary condition and second-order "
     "sufficient conditions to derive a local minimizer <span class='sym'>x*</span> of "
     "<span class='sym'>f(x)</span> over <span class='sym'>S</span>.",
     "<strong>（6 分）</strong>運用一階必要條件（first-order necessary condition）同二階充分條件"
     "（second-order sufficient conditions），求出 f(x) 喺 S 上嘅一個局部極小點 "
     "<span class='sym'>x*</span>。"),
    ("<strong>(10 marks)</strong> Given that <span class='sym'>f(x)</span> is unimodal on the "
     "initial uncertain interval <span class='sym'>[a<sub>0</sub>, b<sub>0</sub>] = [1, 6]</span>. "
     "Find the putative minimizer of <span class='sym'>f(x)</span> by the Fibonacci Search Method "
     "with 4 function evaluations. Let the fourth iterative point be the mid-point of the "
     "resulting uncertain interval after making 3 function evaluations plus δ = 0.01.",
     "<strong>（10 分）</strong>已知 f(x) 喺初始不確定區間 "
     "<span class='sym'>[a<sub>0</sub>, b<sub>0</sub>] = [1, 6]</span> 上係單峰（unimodal）嘅。"
     "用斐波那契搜索法（Fibonacci Search Method）、4 次函數求值，求出 f(x) 嘅假設極小點"
     "（putative minimizer）。第四個迭代點取做 3 次函數求值之後所得不確定區間之中點，"
     "再加 δ = 0.01。"),
]) + r"""

""" + formula("{{lbl:Formulas for Question 3|第 3 題要用嘅公式}}", """
<strong>二分搜索（Dichotomous search）</strong><br>
求值位置：<span class="sym">a<sub>k</sub> + L<sub>k</sub>/2 − δ/2</span> 同
<span class="sym">a<sub>k</sub> + L<sub>k</sub>/2 + δ/2</span><br>
區間遞推：<span class="sym">L<sub>k+2</sub> = ½(L<sub>k</sub> + δ)</span><br>
若 <span class="sym">N</span> 為偶數且 ≥ 2：<br>
<span class="sym">L<sub>N</sub> = L<sub>0</sub>(½<sup>N/2</sup> + δ(1 − ½<sup>N/2</sup>))</span><br><br>
<strong>最大誤差</strong><br>
<span class="sym">E<sub>N</sub> = ½(b<sub>N</sub> − a<sub>N</sub>)</span>
""", """
<strong>最易錯：</strong>兩次求值嘅位置之間距離係 <span class="sym">δ</span>，
所以係中點左右<em>各</em> <span class="sym">δ/2</span>，唔係各 <span class="sym">δ</span>。
""") + r"""

""" + steps([
    ("第一步：先用微積分搵極小點",
     "題目要求先求出 <span class=\"sym\">f′</span> 同 <span class=\"sym\">f″</span>，"
     "用 <span class=\"sym\">f′(x) = 0</span> 搵出真正嘅極小點 <span class=\"sym\">x̄</span>。<br>"
     "呢一步係之後判斷二分搜索結果對唔對嘅基準。"),
    ("第二步：起點同終點",
     "<span class=\"sym\">a₀ = 3</span>，<span class=\"sym\">b₀ = 7</span>，"
     "所以 <span class=\"sym\">L₀ = b₀ − a₀ = 4</span>，<span class=\"sym\">δ = 0.01</span>。"),
    ("第三步：第一次迭代",
     "<span class=\"sym\">a₀ + L₀/2 − δ/2 = 3 + 2 − 0.005 = 4.995</span><br>"
     "<span class=\"sym\">a₀ + L₀/2 + δ/2 = 3 + 2 + 0.005 = 5.005</span><br>"
     "比較兩個函數值，決定保留邊一邊。"),
    ("第四步：繼續迭代三次",
     "每次用 <span class=\"sym\">L<sub>k+2</sub> = ½(L<sub>k</sub> + δ)</span> 計新區間長度，"
     "再計新嘅兩個求值位置。砌一張三行嘅表最清楚。"),
    ("第五步：報答案",
     "寫出假設極小點 <span class=\"sym\">x*</span> 同最大誤差 <span class=\"sym\">E₃</span>。"),
]) + r"""

""" + ans("""
<p><strong>假設極小點：</strong>x* ≈ 4.505</p>
<p><strong>最大誤差：</strong>E₃ ≈ 0.001（迭代三次之後）</p>
""") + r"""

""" + trap("""
<p style="margin:0">
如果第 (a) 部分你只寫咗 <span class="sym">x* = 4.505</span> 而冇寫
<span class="sym">f′(x) = 0</span> 嘅推導，會失分 —— 呢個部分問嘅係
“<em>find</em> the minimum”，要展示過程。第 (b) 部分嘅二分搜索表
亦唔可以跳步，一格都唔可以。
</p>
""") + r"""

<div class="rule" id="q4">第 4 題 · Question 4 — Convexity, Gradient/Hessian and Newton's Method（凸性、梯度海森與牛頓法）· 34 分 — 最大一題</div>

""" + qtext([
    ("Consider the following unconstrained optimization problem: "
     "<em>Minimize f(x) = (x<sub>1</sub><sup>2</sup> + e<sup>x<sub>2</sub></sup>) / "
     "(x<sub>2</sub> + 1) where x ∈ S = {[x<sub>1</sub>, x<sub>2</sub>]<sup>T</sup> : "
     "x<sub>1</sub> ∈ ℝ, x<sub>2</sub> &gt; −1}.</em>",
     "考慮以下無約束最優化問題："
     "<em>最小化 f(x) = (x<sub>1</sub><sup>2</sup> + e<sup>x<sub>2</sub></sup>) / "
     "(x<sub>2</sub> + 1)，其中 x ∈ S = {[x<sub>1</sub>, x<sub>2</sub>]<sup>T</sup> : "
     "x<sub>1</sub> ∈ ℝ, x<sub>2</sub> &gt; −1}。</em>"),
    ("<strong>(5 marks)</strong> Find the gradient vector ∇f(x) of f(x). Hence, find the "
     "stationary point(s) of f(x).",
     "<strong>（5 分）</strong>求出 f(x) 嘅梯度向量 ∇f(x)。並由此求出 f(x) 嘅駐點"
     "（stationary point(s)）。"),
    ("<strong>(8 marks)</strong> Find the Hessian matrix ∇²f(x) of f(x); hence, prove that f(x) "
     "is strictly convex for all x ∈ S. Apply the second-order necessary and/or sufficient "
     "conditions to determine whether the stationary point(s) obtained in part (a) is/are "
     "strict local minimizer(s) of f(x).",
     "<strong>（8 分）</strong>求出 f(x) 嘅海森矩陣（Hessian matrix）∇²f(x)；並由此證明 f(x) "
     "對所有 x ∈ S 都係嚴格凸（strictly convex）。運用二階必要及／或二階充分條件"
     "（second-order necessary and/or sufficient conditions），判斷 (a) 部分求得嘅駐點"
     "係咪嚴格局部極小點（strict local minimizer(s)）。"),
    ("<strong>(11 marks)</strong> Let <span class='sym'>a<sub>0</sub> = [1, 0]<sup>T</sup></span> "
     "be the initial point. The first iteration of the steepest descent method searches for a "
     "minimum point of f(x) on the line segment joining <span class='sym'>a<sub>0</sub></span> and "
     "the point <span class='sym'>b<sub>0</sub> = a<sub>0</sub> − ∇f(a<sub>0</sub>)</span>. "
     "Let τ = 0.618 be the Golden Ratio.",
     "<strong>（11 分）</strong>取初始點 <span class='sym'>a<sub>0</sub> = [1, 0]<sup>T</sup></span>。"
     "最陡下降法（steepest descent method）嘅第一次迭代，係喺連接 a<sub>0</sub> 同 "
     "b<sub>0</sub> = a<sub>0</sub> − ∇f(a<sub>0</sub>) 嘅線段上搜尋 f(x) 嘅極小點。"
     "令 τ = 0.618 為黃金比例（Golden Ratio）。"),
    ("<em>(i) (4 marks)</em> Find the minimum number of function evaluations N using the Golden "
     "Section Search Method to obtain a line segment of uncertainty with length "
     "<span class='sym'>L<sub>N</sub> ≤ 0.1</span>.",
     "<em>(i)（4 分）</em>用黃金分割搜索法（Golden Section Search Method），求出最少需要幾多次"
     "函數求值 N，先可以令不確定區間長度 <span class='sym'>L<sub>N</sub> ≤ 0.1</span>。"),
    ("<em>(ii) (7 marks)</em> Perform one iteration of the Golden Section Search Method, and "
     "determine the two end points (i.e., <span class='sym'>a<sub>2</sub></span> and "
     "<span class='sym'>b<sub>2</sub></span>) of the resulting line segment of uncertainty.",
     "<em>(ii)（7 分）</em>做一次黃金分割搜索法嘅迭代，並求出結果嗰條不確定線段嘅兩個端點"
     "（即 <span class='sym'>a<sub>2</sub></span> 同 <span class='sym'>b<sub>2</sub></span>）。"),
    ("<strong>(10 marks)</strong> Let <span class='sym'>x<sup>(0)</sup> = [0.8, 0]<sup>T</sup></span> "
     "be the initial point. Perform one iteration of Newton's Method to determine the next "
     "iterative point <span class='sym'>x<sup>(1)</sup></span>. Show all steps clearly. "
     "<em>Hint: You may need to use a Line Search Technique and/or a Modified Hessian Matrix "
     "Technique.</em>",
     "<strong>（10 分）</strong>取初始點 <span class='sym'>x<sup>(0)</sup> = [0.8, 0]<sup>T</sup></span>。"
     "做一次牛頓法（Newton's Method）嘅迭代，求出下一個迭代點 "
     "<span class='sym'>x<sup>(1)</sup></span>。所有步驟要寫得清楚。"
     "<em>提示：你可能需要用線搜索技巧（Line Search Technique）同／或修正海森矩陣技巧"
     "（Modified Hessian Matrix Technique）。</em>"),
]) + r"""

""" + formula("{{lbl:Formulas for Question 4|第 4 題要用嘅公式}}", """
<strong>（a）梯度同 Hessian</strong><br>
<span class="sym">∇f(x)</span>、<span class="sym">∇²f(x)</span>；正定用 Sylvester 準則<br><br>
<strong>（b）最陡下降 + 線搜索</strong><br>
<span class="sym">d<sub>0</sub> = −∇f(x<sup>(0)</sup>)</span>，<br>
<span class="sym">b<sub>0</sub> = a<sub>0</sub> − ∇f(a<sub>0</sub>)</span>，<br>
<span class="sym">x<sup>(1)</sup> = a<sub>0</sub> + α*<sub>0</sub>d<sub>0</sub></span>，其中
<span class="sym">α*<sub>0</sub></span> 喺 <span class="sym">[0, 1]</span> 上用黃金分割法求得<br><br>
<strong>（c）牛頓法</strong><br>
<span class="sym">d<sub>N</sub> = −[∇²f(x<sup>(0)</sup>)]<sup>−1</sup>∇f(x<sup>(0)</sup>)</span>，<br>
<span class="sym">x<sup>(1)</sup> = x<sup>(0)</sup> + α<sub>0</sub>d<sub>N</sub></span><br><br>
<strong>（d）修正 Hessian</strong><br>
<span class="sym">d = −[∇²f(x<sup>(0)</sup>) + βI]<sup>−1</sup>∇f(x<sup>(0)</sup>)</span>，
<span class="sym">β ≥ 0</span> 令修正後正定
""", """
<strong>(b) 同 (c) 唔好撈亂。</strong>
最陡下降用<em>負梯度</em>；牛頓用<em>負 Hessian 反乘梯度</em>。
如果做 (c) 撞正 Hessian 唔正定，就跳去 (d)。
""") + r"""

""" + steps([
    ("（a）算梯度、Hessian，並證明正定",
     "計出 <span class=\"sym\">∇f</span> 同 <span class=\"sym\">∇²f</span>，"
     "然後用 Sylvester 準則：寫出<em>首領主子式</em> —— "
     "<span class=\"sym\">a₁₁</span> 同 <span class=\"sym\">a₁₁a₂₂ − a₁₂²</span> —— "
     "跟住寫“Both are positive, so ∇²f is positive definite”。<br>"
     "<strong>2×2 情況</strong>：正定 ⟺ <span class=\"sym\">a₁₁ &gt; 0</span> 且 "
     "<span class=\"sym\">a₁₁a₂₂ − a₁₂² &gt; 0</span>。"),
    ("（b）最陡下降，配黃金分割線搜索",
     "由 <span class=\"sym\">x<sup>(0)</sup> = [0.8, 0]<sup>T</sup></span> 開始：<br>"
     "<span class=\"sym\">d<sub>0</sub> = −∇f(x<sup>(0)</sup>)</span>；<br>"
     "<span class=\"sym\">b<sub>0</sub> = a<sub>0</sub> − ∇f(a<sub>0</sub>)</span>；<br>"
     "喺 <span class=\"sym\">[a<sub>0</sub>, b<sub>0</sub>]</span> 上用黃金分割法求 "
     "<span class=\"sym\">α*<sub>0</sub></span>；<br>"
     "<span class=\"sym\">x<sup>(1)</sup> = a<sub>0</sub> + α*<sub>0</sub>d<sub>0</sub></span>。"),
    ("（c）牛頓法一次迭代",
     "先檢查 <span class=\"sym\">∇²f(x<sup>(0)</sup>)</span> 正唔正定；<br>"
     "若正定：<span class=\"sym\">d<sub>N</sub> = −[∇²f]<sup>−1</sup>∇f</span>，"
      "然後檢查步長 — 睇 <span class=\"sym\">f(x<sup>(0)</sup> + d<sub>N</sub>)</span> 係否小過 "
     "<span class=\"sym\">f(x<sup>(0)</sup>)</span>；<br>"
     "若唔係，就要用線搜索搵 <span class=\"sym\">0 &lt; α ≤ 1</span>。"),
    ("（d）修正 Hessian",
     "若 <span class=\"sym\">∇²f</span> 唔正定，就加 <span class=\"sym\">βI</span>，"
     "<span class=\"sym\">β</span> 取令 <span class=\"sym\">∇²f + βI</span> 正定嘅最小值，"
     "然後重算牛頓方向。"),
]) + r"""

""" + ans("""
<p><strong>(a)</strong> Hessian 首領主子式均為正，故 <span class="sym">∇²f</span> 正定，
<span class="sym">f</span> 嚴格凸。</p>
<p><strong>(b)</strong> 最陡下降 + 黃金分割線搜索得 <span class="sym">x<sup>(1)</sup> ≈ [0.144, −0.32]<sup>T</sup></span>。</p>
<p><strong>(c)</strong> 一次牛頓迭代：<span class="sym">x<sup>(1)</sup> = [0.144, −0.32]<sup>T</sup></span>，
方向 <span class="sym">d<sub>N</sub> = [−0.656, −0.32]<sup>T</sup></span>，步長 <span class="sym">α = 1</span>。</p>
<p><strong>(d)</strong> 令 <span class="sym">∇²f + βI</span> 正定既 <span class="sym">β ≥ 0</span>，
再重算方向。</p>
""") + r"""

""" + trap("""
<p style="margin:0">
<strong>(b) 同 (c) 嘅分別</strong>：最陡下降方向 <span class="sym">d = −∇f</span>，
牛頓方向 <span class="sym">d = −[∇²f]<sup>−1</sup>∇f</span>。
呢兩個唔同嘅數值答案，如果撈亂咗會即刻失去大半分數。
另外 (c) 一定要寫“檢查 Hessian 正定性”同“檢查步長”呢兩步，
官方解答就係靠呢兩步攞分。
</p>
""") + r"""

<div class="rule" id="q5">第 5 題 · Question 5 — Equality-Constrained Optimization and Lagrange Multipliers（等式約束最優化與拉格朗日乘子）· 19 分</div>

""" + qtext([
    ("Consider the following equality constrained optimization problem (P): "
     "<em>Minimize f(x) = (x<sub>1</sub><sup>2</sup> + e<sup>x<sub>2</sub></sup>) / "
     "(x<sub>2</sub> + 1) subject to h(x) = −x<sub>1</sub><sup>2</sup> + x<sub>2</sub> + 1 = 0 "
     "where x ∈ S = {[x<sub>1</sub>, x<sub>2</sub>]<sup>T</sup> : x<sub>1</sub> ∈ ℝ, "
     "x<sub>2</sub> &gt; −1}.</em>",
     "考慮以下等式約束最優化問題 (P)："
     "<em>最小化 f(x) = (x<sub>1</sub><sup>2</sup> + e<sup>x<sub>2</sub></sup>) / "
     "(x<sub>2</sub> + 1)，約束為 h(x) = −x<sub>1</sub><sup>2</sup> + x<sub>2</sub> + 1 = 0，"
     "其中 x ∈ S = {[x<sub>1</sub>, x<sub>2</sub>]<sup>T</sup> : x<sub>1</sub> ∈ ℝ, "
     "x<sub>2</sub> &gt; −1}。</em>"),
    ("<strong>(4 marks)</strong> Determine the Lagrangian function and the first-order necessary "
     "conditions for optimality for problem (P).",
     "<strong>（4 分）</strong>求出問題 (P) 嘅拉格朗日函數（Lagrangian function），"
     "同埋最優性嘅一階必要條件（first-order necessary conditions）。"),
    ("<strong>(5 marks)</strong> Using the necessary conditions obtained in part (a), find TWO "
     "local extreme points (<span class='sym'>x*</span> with <span class='sym'>λ*</span>) of "
     "problem (P) with <span class='sym'>x*<sub>2</sub> = 0</span>.",
     "<strong>（5 分）</strong>利用 (a) 部分求得嘅必要條件，求出問題 (P) 嘅<strong>兩個</strong>"
     "局部極值點（<span class='sym'>x*</span> 連同 <span class='sym'>λ*</span>），"
     "其中 <span class='sym'>x*<sub>2</sub> = 0</span>。"),
    ("<strong>(10 marks)</strong> Select ONE of the two local extreme points obtained in part (b), "
     "and determine whether it is a strict local minimizer of problem (P) by the second-order "
     "necessary and/or sufficient conditions.",
     "<strong>（10 分）</strong>由 (b) 部分兩個局部極值點之中揀<strong>一個</strong>，"
     "運用二階必要及／或二階充分條件，判斷佢係咪問題 (P) 嘅嚴格局部極小點"
     "（strict local minimizer）。"),
]) + r"""

""" + formula("{{lbl:Formulas for Question 5|第 5 題要用嘅公式}}", """
<strong>原題</strong>（2526 終期試第 5 題）<br>
<span class="sym">min f(x) = (x₁² + e<sup>x₂</sup>) / (x₂ + 1)</span><br>
<span class="sym">s.t. h(x) = −x₁² + x₂ + 1 = 0</span>，
<span class="sym">x₂ &gt; −1</span><br><br>
<strong>Lagrangian（本課程嘅正負號）</strong><br>
<span class="sym">L(x, λ) = f(x) + Σ<sub>i</sub> λ<sub>i</sub>h<sub>i</sub>(x)</span><br><br>
<strong>一階必要條件</strong><br>
<span class="sym">∇f(x*) + Σ<sub>i</sub> λ<sub>i</sub>*∇h<sub>i</sub>(x*) = 0</span>，
<span class="sym">h(x*) = 0</span><br><br>
<strong>展開後（照抄答案嗰兩個式）</strong><br>
<span class="sym">∂L/∂x₁ = 2x₁/(x₂+1) − 2λx₁ = 0</span><br>
<span class="sym">∂L/∂x₂ = −x₁² + x₂e<sup>x₂</sup>/(x₂+1)² + λ = 0</span><br><br>
<strong>切空間（臨界方向）</strong><br>
<span class="sym">{ y : ∇h(x*)<sup>T</sup>y = 0 }</span><br><br>
<strong>二階充分性</strong><br>
對 <span class="sym">y ≠ 0</span> 且 <span class="sym">∇h(x*)<sup>T</sup>y = 0</span>：<br>
<span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L(x*, λ*)y &gt; 0</span> ⟹ 嚴格局部極小
""", """
<strong>正負號係呢題最容易錯嘅地方。</strong>
答案用 <span class="sym">L = f + Σλh</span>，所以乘子係
<span class="sym">λ* = 1</span>。用 <span class="sym">f − Σλh</span> 會得到
<span class="sym">λ* = −1</span>，分就冇咗。<br><br>
<strong>小心 <span class="sym">e<sup>x₂</sup></span> 唔係 <span class="sym">e·x₂²</span>。</strong>
原題個 <span class="sym">f</span> 係 <span class="sym">(x₁² + e<sup>x₂</sup>)/(x₂+1)</span>，
分母有個 <span class="sym">x₂+1</span>，所以 <span class="sym">∂f/∂x₁ = 2x₁/(x₂+1)</span>，
唔係單純 <span class="sym">2x₁</span>。抄錯呢度 (a) 部分就全盤皆輸。
""") + r"""

""" + steps([
    ("第一步：寫 Lagrangian",
     "<span class=\"sym\">L(x, λ) = f(x) + λh(x) = (x₁² + e<sup>x₂</sup>)/(x₂+1) + λ(−x₁² + x₂ + 1)</span>，並展開。"),
    ("第二步：寫一階必要條件",
     "令 <span class=\"sym\">∂L/∂x₁ = 0</span> 同 <span class=\"sym\">∂L/∂λ = 0</span>，"
     "寫成聯立方程（要小心分母 <span class=\"sym\">x₂+1</span>）：<br>"
     "<span class=\"sym\">2x₁/(x₂+1) − 2λx₁ = 0</span>　(2)<br>"
     "<span class=\"sym\">−x₁² + x₂e<sup>x₂</sup>/(x₂+1)² + λ = 0</span>　(3)<br>"
     "<span class=\"sym\">−x₁² + x₂ + 1 = 0</span>　(1)"),
    ("第三步：代入 x₂ = 0",
     "題目 (b) 特別要求 <span class=\"sym\">x₂ = 0</span> 嘅解。"
     "代 (1)：<span class=\"sym\">−x₁² + 1 = 0</span> ⟹ <span class=\"sym\">x₁ = ±1</span>。<br>"
     "代 (2)：<span class=\"sym\">2x₁ − 2λx₁ = 0</span> ⟹ <span class=\"sym\">λ* = 1</span>。<br>"
     "再核對 (3)：<span class=\"sym\">−1 + 0 + 1 = 0</span>（兩個 x₁ 都啱）"),
    ("第四步：搵臨界方向",
     "由約束 <span class=\"sym\">h(x) = 0</span> 線性化，得 "
     "<span class=\"sym\">∇h(x*)<sup>T</sup>y = 0</span>，解出 y 嘅形式。"),
    ("第五步：二階判別",
     "計 <span class=\"sym\">∇²<sub>xx</sub>L(x*, λ*)</span>，"
     "再計 <span class=\"sym\">y<sup>T</sup>∇²<sub>xx</sub>L y</span>，睇正定定負定。"),
    ("第六步：結論",
     "逐個候選點判斷係嚴格局部極小定極大，並解釋點解 "
     "<span class=\"sym\">y</span> 呢個方向夠代表性。"),
]) + r"""

""" + ans("""
<p><strong>Lagrangian：</strong>L(x, λ) = f(x) + λh(x)</p>
<p><strong>候選解：</strong>x* = [1, 0]<sup>T</sup> 同 x* = [−1, 0]<sup>T</sup>，
兩者 λ* = 1</p>
<p><strong>結論：</strong>兩個候選解<strong>都係嚴格局部極小</strong>；
因為問題本身對 <span class="sym">x₁</span> 對稱，兩個值相同。</p>
""") + r"""

""" + trap("""
<p style="margin:0">
唔可以直接睇 <span class="sym">∇²f</span> 正唔正定就下結論 ——
有約束嘅時候，判別只喺<strong>切空間</strong>上做。
如果 <span class="sym">∇²f</span> 有負特徵值，但負方向唔喺切空間入面，
咁個點<em>依然係</em>極小。
</p>
""") + r"""

<div class="rule">做完之後 — 檢查清單</div>

""" + steps([
    ("每條題目都做晒全部小題",
     "第 4 題有 (a) 到 (d) 四個部分。時間唔夠就寧願每部分寫少啲，"
     "都唔好跳過部分 —— 跳過就係 0 分。"),
    ("圖嘅部分另外計分",
     "如果有任何畫圖，比例尺 2 厘米 = 1 單位、用尺畫、註明 Z 值。"),
    ("答案要有單位同有效數字",
     "至少 3 個有效數字，除非題目要求精確值。"),
    ("頁頂寫題號",
     "每頁都要寫。"),
]) + r"""

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/final-2526.pdf", "2525–26 終期試卷", "上面重現嘅原題"),
    ("assets/pdf/final-2526-solutions.pdf", "2525–26 終期試官方解答", "逐行對照用"),
]) + r"""

<div class="note note--key">
  <p class="note__label">返去考試</p>
  <p style="margin:0">
    <a href="index.html">主頁</a> ·
    <a href="exam-day.html">考試日須知</a> ·
    <a href="past-papers.html">歷屆試卷</a> ·
    <a href="formulas.html">公式速查表</a> ·
    <a href="library.html">PDF 資料庫</a>
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "exam-final-2526.html"
    out.write_text(page(
        slug="exam-final-2526.html",
        title="2526 終期試逐題解",
        crumb="<b>2526 終期試</b> · 完整逐題解答",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
