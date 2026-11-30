#!/usr/bin/env python3
"""Build ch6-constrained.html — 講義第 3 章 §3.4–3.5：約束最優化。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, docs, note, table, eq, formula, ans, trap, steps, rule, subhead,
                   tool, kkt_helper, kcards, term, term_first, term_label, term_note,
                   reset_terms)

reset_terms()

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">第 3 章 · 非線性規劃 — §3.4–3.5 約束最優化</p>
  <h1>拉格朗日乘子與 KKT</h1>
  <p class="masthead__lede">
    考試最後一題，亦係最容易做錯嘅一題。一階條件係機械動作；
  呢章嘅核心係 {{t:lagrange_multiplier}}（Lagrange Multiplier）、
  {{t:kkt_conditions}}（KKT Conditions），同埋 {{t:tangent_space}}（Tangent Space）。
    分數係喺二階條件賺返嚟 —— 因為二階條件只可以喺<em>臨界方向</em>上做，
    即係留喺約束面上嘅方向。
  </p>
  <p class="masthead__note">
    <strong>呢章要點</strong>　一階條件寫完未算完，二階先係分數所在。
    二階測試只可以喺臨界方向做，唔可以將 Hessian 成體嚟測 —— 呢個位一錯，成題冇分。
  </p>
</div>

<div class="rule">§6.1 — 等式約束（Equality Constraints）</div>

""" + eq("{{lbl:Problem|問題}}", """
Min f(x) &nbsp; s.t. &nbsp; h(x) = 0<br><br>
其中 f, h<sub>1</sub>,…,h<sub>m</sub> : ℝ<sup>n</sup> ↦ ℝ
""") + r"""

""" + formula("{{lbl:Lagrange Theorem — First-order Necessary Conditions|拉格朗日定理 — 一階必要條件}}", """
假設 f, h<sub>1</sub>,…,h<sub>m</sub> ∈ C¹，<span class="sym">x<sup>*</sup></span> 係
f 喺 <span class="sym">h(x) = 0</span> 之下嘅局部極值點，並滿足正則性條件（regularity condition）。
咁存在唯一 <span class="sym">λ<sup>*</sup> ∈ ℝ<sup>m</sup></span> 使得<br><br>
&nbsp;&nbsp; <span class="sym">∇f(x<sup>*</sup>) + Σ<sub>i=1</sub><sup>m</sup> λ<sup>*</sup><sub>i</sub> ∇h<sub>i</sub>(x<sup>*</sup>) = 0</span><br><br>
連同 m 個約束 <span class="sym">h(x<sup>*</sup>) = 0</span>。<br><br>
即是 n + m 個（一般係非線性）方程，n + m 個未知數（<span class="sym">x<sup>*</sup></span>, <span class="sym">λ<sup>*</sup></span>）。
""", """
<strong>答題要寫：</strong>逐個分量寫出
<span class="sym">∂L/∂x<sub>i</sub> = 0</span>，再寫
<span class="sym">∂L/∂λ = 0</span>。然後話“Solving these n + m equations gives …”。
""") + r"""

""" + formula("Lagrangian", """
<span class="sym">L(x, λ) = f(x) + Σ<sub>i=1</sub><sup>m</sup> λ<sub>i</sub> h<sub>i</sub>(x)</span><br><br>
條件變成：<br>
&nbsp;&nbsp; <span class="sym">∇<sub>x</sub>L(x<sup>*</sup>, λ<sup>*</sup>) = 0</span> &nbsp;&nbsp;(n 個方程)<br>
&nbsp;&nbsp; <span class="sym">∇<sub>λ</sub>L(x<sup>*</sup>, λ<sup>*</sup>) = 0</span> &nbsp;&nbsp;(m 個方程)<br>
等價地&nbsp; <span class="sym">∇L(x<sup>*</sup>, λ<sup>*</sup>) = 0</span>
""", """
<strong>正負號要睇清楚。</strong>呢門課用 <strong><span class="sym">+</span>λh(x)</strong>
  （即 {{t:lagrangian}} 嘅 + 慣例）。
有啲教科書用 <strong><span class="sym">−</span>λh(x)</strong>，會令每個乘子嘅符號反轉。
考試答案全程用 <span class="sym">+</span> 慣例 ——
例如 2526 份卷喺 <span class="sym">x<sup>*</sup> = [±1, 0]<sup>T</sup></span>
得到 <span class="sym">λ<sup>*</sup> = 1</span>。用一套就一路用落去；
兩個混埋就係最常見嘅失分原因。
""") + r"""

""" + tool("Lagrangian / KKT Helper — 自動行一次", kkt_helper(), "互動工具", """
填入 <span class="sym">f(x₁,x₂)</span> 同 <span class="sym">h(x₁,x₂)</span>
（用 <code>x1</code>、<code>x2</code> 代表兩個變數，<code>e</code> 當自然對數底數用，
括號、<code>^</code> 次方、<code>sin/cos/exp/ln/sqrt</code> 都支援），
佢會自動行牛頓法搵出所有候選點、計出每個點嘅 λ、
再喺<strong>臨界方向</strong>上做二階測試。

預設就係 2526 終期試第 5 題嗰條題目：
<span class="sym">f = (x₁² + e<sup>x₂</sup>) / (x₂ + 1)</span>，
<span class="sym">h = −x₁² + x₂ + 1</span>。
如果想重現第 5 題 (b) 嘅“<span class="sym">x₂ = 0</span>”嗰個條件，
喺“鎖定 x₂”填 <strong>0</strong>，就會搵到
<span class="sym">(1, 0)</span> 同 <span class="sym">(−1, 0)</span>，
兩個 <span class="sym">λ* = 1</span>，都係嚴格局部極小。
""") + r"""

""" + subhead("6.1", "二階必要條件") + r"""

""" + eq("{{lbl:Second-order Necessary Conditions|二階必要條件}}", """
假設 f, h<sub>1</sub>,…,h<sub>m</sub> ∈ C²，<span class="sym">x<sup>*</sup></span> 係
f 喺 <span class="sym">h(x) = 0</span> 之下嘅局部極小點，咁存在唯一
<span class="sym">λ<sup>*</sup></span> 使得：<br><br>
&nbsp;&nbsp;1. <span class="sym">∇f(x<sup>*</sup>) + Σλ<sup>*</sup><sub>i</sub>∇h<sub>i</sub>(x<sup>*</sup>) = 0</span><br>
&nbsp;&nbsp;2. <span class="sym">h(x<sup>*</sup>) = 0</span><br>
&nbsp;&nbsp;3. <span class="sym">y<sup>T</sup>[∇²f(x<sup>*</sup>) + Σλ<sup>*</sup><sub>i</sub>∇²h<sub>i</sub>(x<sup>*</sup>)]y ≥ 0</span><br><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;對所有滿足以下條件嘅 <span class="sym">y ∈ ℝ<sup>n</sup></span>：<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(a) <span class="sym">y ≠ 0</span>, &nbsp;(b)
<span class="sym">∇h<sub>i</sub>(x<sup>*</sup>)<sup>T</sup>y = 0</span> for i = 1,…,m
""") + r"""

""" + eq("{{lbl:Second-order Sufficient Conditions|二階充分條件}}", """
假設 f, h<sub>1</sub>,…,h<sub>m</sub> ∈ C²。如果存在 <span class="sym">λ<sup>*</sup> ∈ ℝ<sup>m</sup></span> 使得<br><br>
&nbsp;&nbsp;1. <span class="sym">∇L(x<sup>*</sup>, λ<sup>*</sup>) = 0</span><br>
&nbsp;&nbsp;2. <span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L(x<sup>*</sup>, λ<sup>*</sup>)y &gt; 0</span><br><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;對所有滿足以下條件嘅 <span class="sym">y ∈ ℝ<sup>n</sup></span>：<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(a) <span class="sym">y ≠ 0</span>, &nbsp;(b)
<span class="sym">∇h<sub>i</sub>(x<sup>*</sup>)<sup>T</sup>y = 0</span> for i = 1,…,m<br><br>
咁 <span class="sym">x<sup>*</sup></span> 係 f 喺 <span class="sym">h(x) = 0</span> 之下嘅
<strong>{{t:strict_local_minimizer}}</strong>。
""") + r"""

""" + trap("""
<p style="margin:0">
二階測試<strong>唔係</strong>對所有方向做 —— 只可以對
<strong>臨界（切）方向</strong>做（{{t:critical_direction}}），即係滿足
<span class="sym">∇h(x<sup>*</sup>)<sup>T</sup>y = 0</span> 嘅方向。
如果將 Hessian <em>成體</em>去測就錯咗：
Lagrangian 嘅 Hessian 喺解度點經常係不定，甚至負定，
而嗰個完全冇問題 —— 因為不可行方向根本無關重要。
</p>
""") + r"""

""" + subhead("6.2", "點樣寫出臨界方向（Critical Direction / Tangent Space）") + r"""

<p>
  喺 <span class="sym">n</span> 維度有 <span class="sym">m</span> 個等式約束，
  臨界方向構成一個 <span class="sym">(n − m)</span> 維子空間 ——
  呢個就係 {{t:tangent_space}}（切空間）。
  喺考試用嘅二維一約束情況，條件
  <span class="sym">∇h(x<sup>*</sup>)<sup>T</sup>y = 0</span> 簡化成一個線性關係，
  直接參數化就得。
</p>

""" + formula("{{lbl:Exam Pattern — 2526 Q5|考試模式 — 2526 第 5 題}}", """
<span class="sym">∇h(x<sup>*</sup>) = [−2x<sup>*</sup><sub>1</sub>, 1]<sup>T</sup></span><br><br>
對 <span class="sym">(x<sup>*</sup><sub>1</sub>, x<sup>*</sup><sub>2</sub>) = (1, 0)</span>：&nbsp;
<span class="sym">∇h = [−2, 1]<sup>T</sup></span><br>
&nbsp;&nbsp; <span class="sym">0 = y<sup>T</sup>∇h = [y<sub>1</sub>, y<sub>2</sub>][−2, 1]<sup>T</sup> = −2y<sub>1</sub> + y<sub>2</sub></span>
&nbsp; ⇒ &nbsp; <span class="sym">y<sub>2</sub> = 2y<sub>1</sub></span><br><br>
所以臨界方向係 <span class="sym">y = [y<sub>1</sub>, 2y<sub>1</sub>]<sup>T</sup></span>，
其中 <span class="sym">y<sub>1</sub> ≠ 0</span>。<br><br>
然後&nbsp;
<span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L y = [y<sub>1</sub>, 2y<sub>1</sub>][0, −2; −2, 3][y<sub>1</sub>; 2y<sub>1</sub>] = 4y<sub>1</sub>² &gt; 0</span>
⇒ 嚴格局部極小點
""", """
<strong>最易被跳過嗰一步：</strong>你必須將約束關係代入二次型，
然後證明結果對<em>所有</em>臨界方向都係正，
唔係只係搵一個方便嘅 <span class="sym">y</span> 睇下就得。
上面 <span class="sym">4y<sub>1</sub>² &gt; 0</span> 就係“對所有
<span class="sym">y<sub>1</sub> ≠ 0</span>”呢個意思。
""") + r"""

""" + subhead("6.3", "做過嘅例子 — Example 6.1") + r"""

""" + eq("{{lbl:Worked Example 6.1|做過嘅例子}}", """
Min f(x) = x<sub>1</sub>² + x<sub>2</sub>² &nbsp; s.t. &nbsp; h(x) = x<sub>1</sub> + x<sub>2</sub> − 1 = 0<br><br>
L(x, λ) = x<sub>1</sub>² + x<sub>2</sub>² + λ(x<sub>1</sub> + x<sub>2</sub> − 1)<br>
∇L = [2x<sub>1</sub> + λ, &nbsp; 2x<sub>2</sub> + λ, &nbsp; x<sub>1</sub> + x<sub>2</sub> − 1]<sup>T</sup><br>
∇²<sub>xx</sub>L = [[2, 0],[0, 2]]<br><br>
解 <span class="sym">∇L = 0</span> 得&nbsp; <span class="sym">x<sup>*</sup> = [0.5, 0.5]<sup>T</sup></span>,
&nbsp; <span class="sym">λ<sup>*</sup> = −1</span><br><br>
<span class="sym">∇²<sub>xx</sub>L(x<sup>*</sup>, λ<sup>*</sup>) = [[2, 0],[0, 2]]</span> 正定
⇒ <span class="sym">x<sup>*</sup> = [0.5, 0.5]<sup>T</sup></span> 係嚴格局部極小點。
""", "Example 6.1") + r"""

<div class="rule">§6.2 — 不等式約束（Inequality Constraints / KKT Conditions）</div>

""" + eq("{{lbl:Problem|問題}}", """
Min f(x) &nbsp; s.t. &nbsp; h(x) = 0 &nbsp; 同埋 g(x) ≤ 0<br><br>
其中 f, h<sub>1</sub>,…,h<sub>m</sub>, g<sub>1</sub>,…,g<sub>r</sub> ∈ C¹
""") + r"""

""" + eq("{{lbl:KKT First-order Necessary Conditions|KKT 一階必要條件}}", """
假設 <span class="sym">x<sup>*</sup></span> 係滿足正則性條件嘅局部極值點。
咁存在唯一 <span class="sym">λ<sup>*</sup> ∈ ℝ<sup>m</sup></span> 同
<span class="sym">μ<sup>*</sup> ∈ ℝ<sup>r</sup></span> 使得：<br><br>
&nbsp;&nbsp;1. <span class="sym">∇f(x<sup>*</sup>) + Σ<sub>i</sub> λ<sup>*</sup><sub>i</sub>∇h<sub>i</sub>(x<sup>*</sup>) + Σ<sub>j</sub> μ<sup>*</sup><sub>j</sub>∇g<sub>j</sub>(x<sup>*</sup>) = 0</span><br>
&nbsp;&nbsp;2. <span class="sym">μ<sup>*</sup><sub>j</sub>g<sub>j</sub>(x<sup>*</sup>) = 0</span>, &nbsp; for j = 1,…,r<br>
&nbsp;&nbsp;3. <span class="sym">μ<sup>*</sup><sub>j</sub> ≥ 0</span>, &nbsp; for j = 1,…,r<br><br>
注意：如果 <span class="sym">g<sub>j</sub>(x<sup>*</sup>) &lt; 0</span>（約束<em>唔起作用</em>），
咁 <span class="sym">μ<sup>*</sup><sub>j</sub> = 0</span> —— 呢個就係
{{t:complementary_slackness}}。
""") + r"""

""" + eq("{{lbl:The Lagrangian|拉格朗日函數}}", """
L(x, λ, μ) = f(x) + Σ<sub>i</sub> λ<sub>i</sub>h<sub>i</sub>(x) + Σ<sub>j</sub> μ<sub>j</sub>g<sub>j</sub>(x)
""") + r"""

<p>
  {{t:complementary_slackness}} <span class="sym">μ<sub>j</sub>g<sub>j</sub>(x) = 0</span> 係 KKT 嘅核心：
  佢話一個約束鬆嘅時候乘子係<em>零</em>，
  而乘子只可以喺約束<em>剛好綁住</em>嗰陣先可能非零。
</p>

""" + eq("{{lbl:Second-order Necessary Conditions (KKT)|二階必要條件（KKT）}}", """
令 <span class="sym">A(x<sup>*</sup>) = { j : g<sub>j</sub>(x<sup>*</sup>) = 0</span> 為
<strong>{{t:binding_constraint}}（起作用約束）</strong>嘅集合。咁存在 <span class="sym">λ<sup>*</sup></span>,
<span class="sym">μ<sup>*</sup></span> 使得：<br>
&nbsp;&nbsp;1. <span class="sym">g(x<sup>*</sup>) ≤ 0</span>, &nbsp; 2. <span class="sym">h(x<sup>*</sup>) = 0</span>,
&nbsp; 3. <span class="sym">∇<sub>x</sub>L(x<sup>*</sup>, λ<sup>*</sup>, μ<sup>*</sup>) = 0</span><br>
&nbsp;&nbsp;4. <span class="sym">μ<sup>*</sup><sub>j</sub>g<sub>j</sub>(x<sup>*</sup>) = 0</span>,
&nbsp; 5. <span class="sym">μ<sup>*</sup><sub>j</sub> ≥ 0</span><br>
&nbsp;&nbsp;6. <span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L(x<sup>*</sup>, λ<sup>*</sup>, μ<sup>*</sup>)y ≥ 0</span><br><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;對所有 <span class="sym">y ≠ 0</span> 滿足<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(b) <span class="sym">∇h<sub>i</sub>(x<sup>*</sup>)<sup>T</sup>y = 0</span> for i = 1,…,m<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(c) <span class="sym">∇g<sub>j</sub>(x<sup>*</sup>)<sup>T</sup>y = 0</span> for
<span class="sym">j ∈ A(x<sup>*</sup>)</span>
""") + r"""

""" + eq("{{lbl:Second-order Sufficient Conditions (KKT)|二階充分條件（KKT）}}", """
同上，但改成：<br><br>
&nbsp;&nbsp;5. <span class="sym">μ<sup>*</sup><sub>j</sub> &gt; 0</span> for
<span class="sym">j ∈ A(x<sup>*</sup>)</span>, &nbsp;
<span class="sym">μ<sup>*</sup><sub>j</sub> = 0</span> for <span class="sym">j ∉ A(x<sup>*</sup>)</span><br>
&nbsp;&nbsp;6. <span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L(x<sup>*</sup>, λ<sup>*</sup>, μ<sup>*</sup>)y &gt; 0</span>
對所有臨界方向 <span class="sym">y</span><br><br>
咁 <span class="sym">x<sup>*</sup></span> 係<strong>{{t:strict_local_minimizer}}</strong>。
""") + r"""

""" + trap("""
<p style="margin:0">
<strong>正負號喺呢度更加重要。</strong>
用 <span class="sym">L = f + μg</span> 同 <span class="sym">g(x) ≤ 0</span>，
最小化問題嘅乘子必須滿足 <span class="sym">μ ≥ 0</span>。
如果你嘅 Lagrangian 用 <span class="sym">−μg</span>，就變成
<span class="sym">μ ≤ 0</span>。喺答案第一行寫低你用邊套慣例，
之後一直用 —— 包括 Hessian，
嗰度 <span class="sym">λ</span> 同 <span class="sym">μ</span> 項係以
<span class="sym">∇²f + Σλ<sub>i</sub>∇²h<sub>i</sub> + Σμ<sub>j</sub>∇²g<sub>j</sub></span> 進入。
</p>
""") + r"""

""" + subhead("6.4", "做過嘅例子 — 約束唔起作用嘅 KKT（Inactive Constraint）") + r"""

<p>
  呢個係你作業 3 同作業 5 解答用過嘅模式，值得照抄。
  取 <span class="sym">f(x) = x<sub>1</sub>² + x<sub>2</sub>²[ln x<sub>2</sub>]²</span>，
  約束 <span class="sym">g(x) = 2x<sub>1</sub>² + 4x<sub>2</sub>² − 1 ≤ 0</span>：
</p>

""" + eq("{{lbl:KKT System of Equations|KKT 方程組}}", """
L(x, μ) = x<sub>1</sub>² + x<sub>2</sub>²[ln x<sub>2</sub>]² + μ(2x<sub>1</sub>² + 4x<sub>2</sub>² − 1)<br><br>
(1) 2x<sub>1</sub>² + 4x<sub>2</sub>² − 1 ≤ 0<br>
(2) 2x<sub>1</sub>(1 + 2μ) = 0<br>
(3) 2x<sub>2</sub> ln x<sub>2</sub>[ln x<sub>2</sub> + 1] + 8μx<sub>2</sub> = 0<br>
(4) μ(2x<sub>1</sub>² + 4x<sub>2</sub>² − 1) = 0<br>
(5) μ ≥ 0, &nbsp; x<sub>2</sub> > 0
""") + r"""

""" + eq("{{lbl:Case Analysis by μ|分情況討論}}", """
<b>情況 A：μ* = 0。</b> (2) ⇒ <span class="sym">x<sub>1</sub> = 0</span>。
(3) ⇒ <span class="sym">ln x<sub>2</sub>[ln x<sub>2</sub> + 1] = 0</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;⇒ <span class="sym">x<sub>2</sub> = 1</span> 或
<span class="sym">x<sub>2</sub> = e<sup>−1</sup></span>。
&nbsp; (0, 1) 唔合格：<span class="sym">g(0,1) = 3 &gt; 0</span>。<br>
&nbsp;&nbsp;&nbsp;&nbsp;⇒ <strong>x<sup>a</sup> = [0, e<sup>−1</sup>]<sup>T</sup>, μ<sup>a</sup> = 0</strong>
&nbsp;&nbsp;(約束<strong>唔起作用</strong>)<br><br>
<b>情況 B：g(x*) = 0。</b> 因為 <span class="sym">μ* ≥ 0</span>，(2) 得出
<span class="sym">x<sub>1</sub> = 0</span>；然後 <span class="sym">g = 0</span> 得出
<span class="sym">x<sub>2</sub> = ½</span>。<br>
&nbsp;&nbsp;&nbsp;&nbsp;(3) 得出 <span class="sym">μ* = −ln x<sub>2</sub>[ln x<sub>2</sub>+1]/4 = ln2(1−ln2)/4 ≈ 0.0532 &gt; 0</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;⇒ <strong>x<sup>b</sup> = [0, ½]<sup>T</sup>, μ<sup>b</sup> = ln2(1−ln2)/4</strong>
&nbsp;&nbsp;(約束<strong>起作用</strong>)
""") + r"""

""" + eq("{{lbl:Second-order Test Conclusions|二階判別結論}}", """
∇²<sub>xx</sub>L(x, μ) = [[2 + 4μ, 0],[0, 2[ln x<sub>2</sub>]² + 6 ln x<sub>2</sub> + 2 + 8μ]]<br><br>
<b>喺 x<sup>a</sup> = [0, e<sup>−1</sup>]<sup>T</sup>, μ = 0：</b>&nbsp;
<span class="sym">∇²<sub>xx</sub>L = [[2, 0],[0, −2]]</span><br>
&nbsp;&nbsp;冇起作用約束，所以<em>所有</em> <span class="sym">y ≠ 0</span> 都係臨界方向。
取 <span class="sym">y = [0, 1]<sup>T</sup></span>：<br>
&nbsp;&nbsp;<span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L y = −2 &lt; 0</span> ⇒ 二階必要條件<strong>不成立</strong><br>
&nbsp;&nbsp;⇒ <span class="sym">x<sup>a</sup></span> <strong>唔係</strong>局部極小點<br><br>
<b>喺 x<sup>b</sup> = [0, ½]<sup>T</sup>, μ ≈ 0.0532：</b>&nbsp;
<span class="sym">∇g(x<sup>b</sup>) = [0, 4]<sup>T</sup></span><br>
&nbsp;&nbsp;臨界方向滿足 <span class="sym">4y<sub>2</sub> = 0</span> ⇒
<span class="sym">y = [t, 0]<sup>T</sup></span>, <span class="sym">t ≠ 0</span><br>
&nbsp;&nbsp;<span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L y = [2 + ln2(1−ln2)]t² &gt; 0</span>，而且 <span class="sym">μ &gt; 0</span><br>
&nbsp;&nbsp;⇒ <span class="sym">x<sup>b</sup></span> 係<strong>嚴格局部極小點</strong>
""") + r"""

""" + ans("""
<p><strong>候選解：</strong>x<sup>a</sup> = [0, e<sup>−1</sup>]<sup>T</sup>（μ = 0，約束唔起作用）
同 x<sup>b</sup> = [0, ½]<sup>T</sup>（μ ≈ 0.0532，約束起作用）</p>
<p><strong>結論：</strong>只有 x<sup>b</sup> = [0, ½]<sup>T</sup> 係嚴格局部極小點。</p>
""") + r"""

<div class="rule">答題流程 — 可以寫喺手背嗰個決策程序</div>

""" + steps([
    ("第一步：寫 Lagrangian（Lagrangian Function）",
     "明確寫出 <span class=\"sym\">L(x, λ, μ) = f(x) + Σλ<sub>i</sub>h<sub>i</sub>(x) + Σμ<sub>j</sub>g<sub>j</sub>(x)</span>。"),
    ("第二步：微分",
     "計 <span class=\"sym\">∇<sub>x</sub>L</span> 同 <span class=\"sym\">∇²<sub>xx</sub>L</span>。"
     "Hessian 第 (c) 部分要用，唔好跳過。"),
    ("第三步：寫低條件",
     "等式：<span class=\"sym\">∇L = 0</span> 加 <span class=\"sym\">h(x) = 0</span>。"
     "不等式：再加 <span class=\"sym\">g ≤ 0</span>、<span class=\"sym\">μg = 0</span>、<span class=\"sym\">μ ≥ 0</span>。"),
    ("第四步：搵所有候選點（Candidate Solutions）",
     "解方程組。<strong>按每條不等式約束起唔起作用拆情況</strong> —— "
     "<span class=\"sym\">μ = 0</span>（唔起作用）定 <span class=\"sym\">g = 0</span>（起作用）。"
     "每個候選點都要驗證是否符合約束。"),
    ("第五步：搵臨界方向（Critical Direction）",
     "計 <span class=\"sym\">∇h(x<sup>*</sup>)</span>（同起作用不等式嘅 "
     "<span class=\"sym\">∇g<sub>j</sub>(x<sup>*</sup>)</span>）。"
     "臨界方向 y 滿足 <span class=\"sym\">∇h(x<sup>*</sup>)<sup>T</sup>y = 0</span>。"),
    ("第六步：計二次型（Quadratic Form）",
     "只喺臨界方向上代入 <span class=\"sym\">y<sup>T</sup>∇²<sub>xx</sub>L y</span>。"
     "到處都正 ⇒ 嚴格局部極小；有某處負 ⇒ 唔係局部極小點。"),
]) + r"""

<div class="rule">一頁總結 — 呢五步就夠應付全章（One-page Summary）</div>

""" + kcards([
    ("① 符號慣例", "呢門課用 <strong>+λh(x)</strong>。用一套就一路用落去，唔好中途轉。", "copper"),
    ("② 一階條件", "等式：<strong>∇L = 0</strong> + <strong>h(x) = 0</strong>。n+m 個方程、n+m 個未知數。", "copper"),
    ("③ 唔等式要拆情況", "每條約束分 <strong>μ = 0</strong>（唔起作用）同 <strong>g = 0</strong>（起作用）兩種，逐個搵。", "copper"),
    ("④ 臨界方向", "只喺滿足 <strong>∇h(x*)ᵀy = 0</strong> 嘅方向上做二階測試 —— 唔係全方向。", "copper"),
    ("⑤ 二次型要對所有 y（Quadratic Form）", "寫成 <strong>ky² &gt; 0</strong> 咁就證明咗“對所有”；只驗一個 y 唔夠。", "copper"),
    ("⑥ 充分 vs 必要", "<strong>&gt; 0</strong> = 嚴格局部極小（充分）；<strong>≥ 0</strong> = 二階必要；<strong>= 0</strong> = 判斷唔到。", "copper"),
]) + r"""

<div class="rule">呢一章點樣出現喺考試</div>

""" + table("{{lbl:Appearances in Past Papers|呢一章點樣出現喺考試}}", ["試卷", "題目", "類型"], [
    ["<strong>2526 終期</strong>", "第 5 題 · 19 分", "等式約束：Lagrangian、兩個局部極值點、對其中一個做二階測試"],
    ["2122 終期", "第 4 題 · 21 分", "等式約束配三次式 — 三個局部極值點，測其中一個"],
    ["1718 終期", "第 3(d) 題 · 21 分", "<strong>不等式</strong>約束：KKT 一階條件，然後二階"],
    ["作業 3 第 2 題", "50 分", "不等式：按 μ 分情況嘅 KKT"],
    ["作業 5 第 1–4 題", "50 分", "兩條等式約束同兩條不等式約束"],
], aligns=["l", "l", "l"]) + r"""

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/lec-ch06.pdf", "第 3 章 §3.4–3.5 — 約束最優化（講義，40 頁）", "拉格朗日定理、二階條件、KKT"),
    ("assets/pdf/tut-06.pdf", "教程 6", "約束最優化練習"),
    ("assets/pdf/hw-3.pdf", "作業 3", "第 2 題就係上面嗰個 KKT 分情況例子"),
    ("assets/pdf/hw-5.pdf", "作業 5", "四條約束問題，等式同不等式都有"),
    ("assets/pdf/hw-5-solutions.pdf", "作業 5 — 官方解答", ""),
    ("assets/pdf/my-hw5-answers.pdf", "你自己嘅作業 5 答案", "手寫解答"),
    ("assets/pdf/final-2526-solutions.pdf", "2526 終期試 — 解答", "第 5 題就係最後一題嘅範本"),
]) + r"""

<div class="note note--key">
  <p class="note__label">你行到咗課程嘅盡頭</p>
  <p style="margin:0">
    約束最優化（§3.4–3.5）完成咗非線性規劃成章。而家返去
    <a href="exam-final-2526.html"><strong>2526 終期試逐題解</strong></a>，
    喺限時情況下做完五條題，然後用
    <a href="formulas.html"><strong>公式速查表</strong></a> 做最後溫習。
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "ch6-constrained.html"
    out.write_text(page(
        slug="ch6-constrained.html",
        title="約束最優化",
        crumb="<b>第 3 章 §3.4–3.5</b> · 約束最優化 — 拉格朗日與 KKT",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
