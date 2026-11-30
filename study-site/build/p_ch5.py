#!/usr/bin/env python3
"""Build ch5-nlp-nd.html — 講義第 3 章 §3.3：多維無約束最優化。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, docs, note, table, eq, formula, ans, trap, steps, rule, subhead,
                   term, term_first, term_label, term_note, reset_terms)

reset_terms()

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">第 3 章 · 非線性規劃 — §3.3 多維無約束最優化</p>
  <h1>下降法</h1>
  <p class="masthead__lede">
    兩個演算法支撑晒成章：最陡下降法，慢但永遠work；牛頓法，快但起點太遠就會崩。
    考試最鍾意問嘅題目，正正就係要求你從一個<em>刻意唔方便</em>嘅起點做
    <strong>一次</strong>牛頓迭代 —— 所以你必須清楚知道點樣補救。
  </p>
  <p class="masthead__note">
    <strong>呢章要點</strong>　考試通常淨係要求做一次迭代，所以唔使背公式，係要背清楚次序：
    先計梯度，再計 Hessian，然後先判斷 Hessian 正唔正定，最後至郁第一步。
  </p>
</div>

<div class="rule">最優性條件（Optimality Conditions）</div>

""" + table("", ["條件", "陳述"], [
    ["<strong>一階必要</strong>（First-order Necessary）", "如果 <span class='sym'>x<sup>*</sup></span> 係局部極小點且 <span class='sym'>f ∈ C¹(S)</span>，咁 <span class='sym'>∇f(x<sup>*</sup>) = 0</span>。"],
    ["<strong>二階必要</strong>（Second-order Necessary）", "如果 <span class='sym'>x<sup>*</sup></span> 係局部極小點且 <span class='sym'>f ∈ C²(S)</span>，咁 <span class='sym'>∇f(x<sup>*</sup>) = 0</span> 同 <span class='sym'>∇²f(x<sup>*</sup>)</span> 半正定。"],
    ["<strong>二階充分</strong>（Second-order Sufficient）", "如果 <span class='sym'>∇f(x<sup>*</sup>) = 0</span> 且 <span class='sym'>∇²f(x<sup>*</sup>)</span> 正定，咁 <span class='sym'>x<sup>*</sup></span> 係嚴格局部極小點。"],
], aligns=["l", "l"]) + r"""

<p>
  滿足 <span class="sym">∇f(x̄) = 0</span> 嘅點叫做<strong>{{t:stationary_point}}（駐點）</strong>。
  凸性喺呢度好重要：如果 <span class="sym">f</span> 係凸嘅，
  每個駐點都係全域極小點。
</p>

<div class="rule">§5.3 — 最陡下降法（Steepest Descent Method）</div>

<p>
  梯度係最陡上升嘅方向，所以 <span class="sym">−∇f(x)</span> 係最陡下降方向
  （{{t:descent_direction}}）。
  呢個方法沿住負梯度行，直到搵到 <span class="sym">f</span> 喺嗰條線上嘅最小值
  （即係做一個 {{t:line_search}}），然後重複。
</p>

""" + eq("{{lbl:Algorithm|演算法}}", """
<b>步驟 0。</b>輸入 <span class="sym">x<sup>(0)</sup></span>；令 <span class="sym">k := 0</span><br><br>
<b>步驟 1。</b>重複至 <span class="sym">‖∇f(x<sup>(k)</sup>)‖ ≤ ε</span>：<br>
&nbsp;&nbsp;(a) <span class="sym">d<sup>(k)</sup><sub>S</sub> = −∇f(x<sup>(k)</sup>)</span> &nbsp;<span style="color:var(--ink-ghost)">— 最陡下降方向</span><br>
&nbsp;&nbsp;(b) <span class="sym">φ<sup>(k)</sup>(α<sup>(k)</sup>) := f(x<sup>(k)</sup> + α<sup>(k)</sup>d<sup>(k)</sup><sub>S</sub>)</span>, &nbsp; <span class="sym">α<sup>(k)</sup> &gt; 0</span><br>
&nbsp;&nbsp;(c) 用任何一種一維搜索法（Line Search）搵 <span class="sym">φ<sup>(k)</sup></span> 嘅極小值 <span class="sym">α<sup>*</sup><sup>(k)</sup></span><br>
&nbsp;&nbsp;(d) <span class="sym">x<sup>(k+1)</sup> := x<sup>(k)</sup> + α<sup>*</sup><sup>(k)</sup>d<sup>(k)</sup><sub>S</sub></span><br>
&nbsp;&nbsp;(e) <span class="sym">k := k + 1</span><br><br>
<b>步驟 2。</b>輸出 <span class="sym">x<sup>*</sup></span> 同 <span class="sym">f(x<sup>*</sup>)</span>
""") + r"""

<p>
  一個演算法如果<strong>全域收斂</strong>（globally convergent），意思係：由任意起始點出發，
  都保證會產生一個收斂到某個 <span class="sym">∇f(x̄) = 0</span> 點嘅序列。
  最陡下降法係全域收斂嘅 —— 佢係所有有效下降法入面最簡單嘅，
  亦係其他方法分析嘅基礎。
</p>

<p>
  <strong>原型</strong>（<span class="sym">f(x) = (x<sub>2</sub> − x<sub>1</sub>²)² +
  (1 − x<sub>1</sub>)²</span>）：
</p>

""" + eq("{{lbl:Gradient|導數}}", """
∇f(x) = [ −4x<sub>1</sub>(x<sub>2</sub> − x<sub>1</sub>²) + 2(x<sub>1</sub> − 1), &nbsp; 2(x<sub>2</sub> − x<sub>1</sub>²) ]<sup>T</sup>
""") + r"""

""" + table("{{lbl:Steepest Descent Iteration Table|最陡下降迭代表}}",
    ["k", "x<sup>(k)</sup><sub>1</sub>", "x<sup>(k)</sup><sub>2</sub>", "f(x<sup>(k)</sup>)", "∇f", "α<sup>*</sup><sub>k</sub>"], [
    ["0", "0.500000", "−0.250000", "0.500000", "[0, 1]<sup>T</sup>", "0.5000"],
    ["1", "0.500000", "0.250000", "0.250000", "[1, 0]<sup>T</sup>", "0.1894"],
    ["2", "0.689400", "0.250000", "0.147200", "…", "…"],
], aligns=["c", "r", "r", "r", "l", "r"]) + r"""

<p>
  留意方向點樣喺坐標軸之間<em>交替</em>。呢種之字形路線係最陡下降法嘅特徵，
  亦係佢收斂慢嘅原因。
</p>

<div class="rule">§5.4 — 牛頓法（Newton-Raphson Method）</div>

<p>
  想法：將 <span class="sym">f</span> 局部近似成佢嘅二階泰勒展開
  （{{t:taylor_expansion}}，一個二次函數），
  然後準確咁最小化嗰個二次函數。
</p>

""" + formula("{{lbl:Method|方法}}", """
<span class="sym">q(x) = f(x<sup>(k)</sup>) + ∇f(x<sup>(k)</sup>)<sup>T</sup>(x − x<sup>(k)</sup>) + ½(x − x<sup>(k)</sup>)<sup>T</sup>∇²f(x<sup>(k)</sup>)(x − x<sup>(k)</sup>)</span><br><br>
<span class="sym">x<sup>(k+1)</sup> = x<sup>(k)</sup> − [∇²f(x<sup>(k)</sup>)]<sup>−1</sup> ∇f(x<sup>(k)</sup>)</span>
""", """
<strong>方向公式要寫得 exacte：</strong>（Newton Direction）
<span class="sym">d<sub>N</sub> = −[∇²f]<sup>−1</sup>∇f</span>。
注意係 <strong>Hessian 反乘梯度</strong>，唔係梯度 —— 呢個就係同最陡下降嘅分別。
""") + r"""

<p>
  <strong>定理。</strong>假設 <span class="sym">f ∈ C³</span>，而且喺局部極小點
  <span class="sym">x<sup>*</sup></span> 處 <span class="sym">∇²f(x<sup>*</sup>)</span> 正定。
  咁只要演算法起點夠近 <span class="sym">x<sup>*</sup></span>，
  牛頓法嘅收斂階至少為 <strong>2</strong>。
  如果 <span class="sym">f</span> 係正定二次函數，牛頓法<em>一步</em>就到極小點。
</p>

""" + eq("{{lbl:Algorithm (Pseudocode)|演算法（純形）}}", """
<b>步驟 0。</b>輸入 <span class="sym">x<sup>(0)</sup></span>；令 <span class="sym">k := 0</span><br><br>
<b>步驟 1。</b>重複至 <span class="sym">‖∇f(x<sup>(k)</sup>)‖ ≤ ε</span>：<br>
&nbsp;&nbsp;(a) 如果 <span class="sym">∇²f(x<sup>(k)</sup>)</span> <strong>唔係</strong>正定 → <strong>停止</strong>（見 §5.5.2）<br>
&nbsp;&nbsp;(b) <span class="sym">d<sup>(k)</sup><sub>N</sub> = −[∇²f(x<sup>(k)</sup>)]<sup>−1</sup>∇f(x<sup>(k)</sup>)</span><br>
&nbsp;&nbsp;(c) 如果 <span class="sym">f(x<sup>(k)</sup> + d<sup>(k)</sup><sub>N</sub>) ≥ f(x<sup>(k)</sup>)</span> → <strong>停止</strong>（見 §5.5.1）<br>
&nbsp;&nbsp;(d) <span class="sym">x<sup>(k+1)</sup> := x<sup>(k)</sup> + d<sup>(k)</sup><sub>N</sub></span><br>
&nbsp;&nbsp;(e) <span class="sym">k := k + 1</span><br><br>
<b>步驟 2。</b>輸出 <span class="sym">x<sup>*</sup></span> 同 <span class="sym">f(x<sup>*</sup>)</span>
""") + r"""

""" + trap("""
<p style="margin:0">
牛頓法有<strong>兩個</strong>崩壞嘅位。步驟 (a) 會喺 Hessian 唔正定（或奇異）時失敗；
步驟 (c) 會喺函數沿牛頓方向<em>上升</em>時失敗。
每個失敗都有自己嘅補救方法 ——
(c) 用線搜索，(a) 用修正 Hessian。呢兩點就係第 4 題嘅全部。
</p>
""") + r"""

<p>
  <strong>原型</strong> — <span class="sym">f(x) = (x<sub>2</sub> − x<sub>1</sub>²)² +
  (1 − x<sub>1</sub>)²</span>，由 <span class="sym">x<sup>(0)</sup> = [2, 2]<sup>T</sup></span> 開始，
  二次收斂：
</p>

""" + table("{{lbl:Newton Iteration Table|牛頓法迭代表}}",
    ["k", "x<sup>(k)</sup><sub>1</sub>", "x<sup>(k)</sup><sub>2</sub>", "f(x<sup>(k)</sup>)", "‖∇f(x<sup>(k)</sup>)‖"], [
    ["0", "2.00000000", "2.00000000", "5.0", "18.4"],
    ["1", "1.80000000", "3.20000000", "6.4e−1", "1.9"],
    ["2", "1.05925926", "0.57333333", "3.0e−1", "2.7"],
    ["3", "1.03100550", "1.06217406", "9.6e−4", "6.5e−2"],
    ["4", "1.00004942", "0.99914057", "9.2e−7", "4.4e−3"],
    ["5", "1.00000009", "1.00000019", "8.9e−15", "2.0e−7"],
    ["6", "1.00000000", "1.00000000", "8.1e−29", "4.1e−14"],
], aligns=["c", "r", "r", "r", "r"]) + r"""

<div class="rule">§5.5 — 兩個補救方法（Two Remedies）</div>

""" + subhead("5.1", "牛頓法 + 線搜索（Newton + Line Search）") + r"""

<p>
  加入 {{t:step_length}} <span class="sym">α<sup>*</sup><sub>k</sub></span>，
  應付因為非二次項而導致函數沿牛頓方向上升嘅情況。呢個就係步驟 (c) 嘅補救。
</p>

""" + formula("{{lbl:Form|形式}}", """
<span class="sym">x<sup>(k+1)</sup> = x<sup>(k)</sup> + α<sup>*</sup><sub>k</sub> d<sup>(k)</sup><sub>N</sub></span><br><br>
其中 <span class="sym">α<sup>*</sup><sub>k</sub> ∈ (0, 1]</span> 由任何一種一維線搜索法求得，令<br>
&nbsp;&nbsp;<span class="sym">f(x<sup>(k)</sup> + α<sup>*</sup><sub>k</sub> d<sup>(k)</sup><sub>N</sub>) &lt; f(x<sup>(k)</sup>)</span>
""", """
<strong>答題寫法：</strong>如果 <span class="sym">α = 1</span> 令函數下降，就直接用
<span class="sym">α = 1</span>；否則要逐步將 <span class="sym">α</span> 減半
（1, ½, ¼, …）直到下降為止，並寫低你試過嘅每個
<span class="sym">α</span> 同對應嘅函數值。
""") + r"""

""" + subhead("5.2", "牛頓法 + 線搜索 + 修正 Hessian（Modified Hessian）") + r"""

<p>
  完整嘅補救（{{t:modified_hessian}}）。如果 <span class="sym">∇²f(x<sup>(k)</sup>)</span> 唔正定（或奇異），
  就用 <span class="sym">∇²f(x<sup>(k)</sup>) + β<sub>k</sub>I</span> 取代，
  其中 <span class="sym">β<sub>k</sub></span> 係非負數。
</p>

""" + formula("形式", """
<span class="sym">x<sup>(k+1)</sup> = x<sup>(k)</sup> − α<sup>*</sup><sub>k</sub> [∇²f(x<sup>(k)</sup>) + β<sub>k</sub>I]<sup>−1</sup> ∇f(x<sup>(k)</sup>)</span>
""", """
呢個係兩個極端之間嘅折衷：<span class="sym">β<sub>k</sub></span> 極大就變成最陡下降法，
<span class="sym">β<sub>k</sub> = 0</span> 就變成純牛頓法。
""") + r"""

""" + eq("{{lbl:Algorithm|演算法}}", """
<b>步驟 0。</b>輸入 <span class="sym">x<sup>(0)</sup></span>；令 <span class="sym">k := 0</span><br><br>
<b>步驟 1。</b>重複至 <span class="sym">‖∇f(x<sup>(k)</sup>)‖ ≤ ε</span>：<br>
&nbsp;&nbsp;(a) 如果 <span class="sym">∇²f(x<sup>(k)</sup>)</span> 正定 → <span class="sym">β<sub>k</sub> := 0</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 否則搵 <span class="sym">β<sub>k</sub> &gt; 0</span> 使
<span class="sym">∇²f(x<sup>(k)</sup>) + β<sub>k</sub>I</span> 正定<br>
&nbsp;&nbsp;(b) <span class="sym">d<sup>(k)</sup> := −[∇²f(x<sup>(k)</sup>) + β<sub>k</sub>I]<sup>−1</sup>∇f(x<sup>(k)</sup>)</span><br>
&nbsp;&nbsp;(c) 如果 <span class="sym">f(x<sup>(k)</sup> + d<sup>(k)</sup>) &lt; f(x<sup>(k)</sup>)</span> → <span class="sym">α<sup>*</sup><sub>k</sub> := 1</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 否則搵 <span class="sym">0 &lt; α<sup>*</sup><sub>k</sub> ≤ 1</span> 使
<span class="sym">f(x<sup>(k)</sup> + α<sup>*</sup><sub>k</sub>d<sup>(k)</sup>) &lt; f(x<sup>(k)</sup>)</span><br>
&nbsp;&nbsp;(d) <span class="sym">x<sup>(k+1)</sup> := x<sup>(k)</sup> + α<sup>*</sup><sub>k</sub>d<sup>(k)</sup></span><br>
&nbsp;&nbsp;(e) <span class="sym">k := k + 1</span><br><br>
<b>步驟 2。</b>輸出 <span class="sym">x<sup>*</sup></span> 同 <span class="sym">f(x<sup>*</sup>)</span>
""") + r"""

<p>
  <strong>點樣搵 β<sub>k</sub>。</strong>一般嚟講
  <span class="sym">β<sub>k</sub></span> 係非負實數；
  但講義做法係取非負<em>整數</em>。由 <span class="sym">β = 1</span> 開始，
  一直加到修正後嘅 Hessian 正定為止。
</p>

<p>
  <strong>原型</strong>（Example 5.7）。由 <span class="sym">x<sup>(0)</sup> = [−2, 5]<sup>T</sup></span> 開始：
</p>

""" + eq("{{lbl:One Iteration, Full Detail|一次迭代，完整過程}}", """
∇²f(x<sup>(0)</sup>) = [[30, 8],[8, 2]] &nbsp;&nbsp;·&nbsp;&nbsp; 首領主子式 30 同 −4 ⇒ <strong>唔係正定</strong><br><br>
取 <span class="sym">β<sub>0</sub> = 1</span>：<br>
∇²f(x<sup>(0)</sup>) + β<sub>0</sub>I = [[31, 8],[8, 3]] &nbsp;&nbsp;·&nbsp;&nbsp; 主子式 31 同 29 ⇒ <strong>正定</strong><br><br>
<span class="sym">d<sup>0</sup> = [0.34482759, −1.58620690]<sup>T</sup></span><br>
<span class="sym">f(x<sup>(0)</sup>) = 10</span>, &nbsp; <span class="sym">f(x<sup>(0)</sup> + d<sup>0</sup>) = 7.5045 &lt; 10</span> ⇒ <span class="sym">α<sup>*</sup><sub>0</sub> = 1</span><br><br>
<span class="sym">x<sup>(1)</sup> = [−1.65517241, 3.41379310]<sup>T</sup></span>
""", "Example 5.7") + r"""

""" + table("{{lbl:Modified Hessian Iteration Table|修正 Hessian 迭代表}}",
    ["k", "x<sup>(k)</sup><sub>1</sub>", "x<sup>(k)</sup><sub>2</sub>", "f", "‖∇f‖", "β<sub>k</sub>", "α<sup>*</sup><sub>k</sub>"], [
    ["0", "−2.00000000", "5.00000000", "10.0", "2.8", "1", "1"],
    ["1", "−1.65517241", "3.41379310", "7.5", "1.6", "1", "1"],
    ["2", "−1.15279866", "1.85564127", "4.9", "2.2", "1", "1"],
    ["3", "−0.36488382", "0.29343403", "1.9", "2.5", "0", "0.5"],
    ["4", "0.63957528", "−0.51973463", "9.9e−1", "2.5", "0", "1"],
    ["5", "0.76570453", "0.57039484", "5.5e−2", "4.2e−1", "0", "1"],
    ["6", "0.99277525", "0.93404159", "2.7e−3", "2.2e−1", "0", "1"],
    ["7", "0.99932461", "0.99860679", "4.6e−7", "1.2e−3", "0", "1"],
    ["8", "0.99999994", "0.99999943", "2.1e−13", "1.9e−6", "0", "1"],
    ["9", "1.00000000", "1.00000000", "2.8e−27", "9.3e−14", "—", "—"],
], aligns=["c", "r", "r", "r", "r", "c", "c"]) + r"""

<div class="rule">答題流程 — “做一次牛頓迭代”嗰種題（One Newton Iteration）</div>

""" + steps([
    ("第一步：計 f、∇f、∇²f",
     "三個都要明確寫出嚟。考官就係喺度核你啱唔啱。"),
    ("第二步：測試 Hessian 正唔正定（Positive Definiteness Test）",
     "計首領主子式。如果 <span class=\"sym\">Δ₁ &gt; 0</span> 同 <span class=\"sym\">Δ₂ &gt; 0</span> 就係正定。"
     "二維情況：<span class=\"sym\">Δ₁ = a₁₁</span>，"
     "<span class=\"sym\">Δ₂ = a₁₁a₂₂ − a₁₂²</span>。"),
    ("第三步：如果唔正定，揀 β（Modified Hessian）",
     "取 <span class=\"sym\">β = 1</span>（或者令修正後正定嘅最小非負整數），"
     "砌 <span class=\"sym\">∇²f + βI</span>，再測一次首領主子式。"),
    ("第四步：計方向 d（Newton Direction）",
     "<span class=\"sym\">d = −[∇²f + βI]<sup>−1</sup>∇f</span>。"
     "<strong>要將反矩陣明確寫出嚟</strong> —— 官方解答就係咁寫，你都應該咁。"),
    ("第五步：測試函數有冇下降（Step Length Test）",
     "比較 <span class=\"sym\">f(x<sup>(0)</sup> + d)</span> 同 <span class=\"sym\">f(x<sup>(0)</sup>)</span>。"
     "如果下降，<span class=\"sym\">α* = 1</span>，"
     "<span class=\"sym\">x<sup>(1)</sup> = x<sup>(0)</sup> + d</span>；"
     "如果唔係，就將 <span class=\"sym\">α</span> 減半直到下降為止。"),
    ("第六步：寫答案",
     "寫出 <span class=\"sym\">x<sup>(1)</sup></span>，同埋你用咗嘅 "
     "<span class=\"sym\">α<sup>*</sup><sub>0</sub></span>。"),
]) + r"""

<div class="note note--exam">
  <p class="note__label">2526 嗰條題，縮細版</p>
  <p>
    第 4(d) 題由 <span class="sym">x<sup>(0)</sup> = [0.8, 0]<sup>T</sup></span> 開始。
    嗰度 <span class="sym">∇²f(x<sup>(0)</sup>) = [[2, −1.6],[−1.6, 2.28]]</span>
    嘅首領主子式係 2 同 2，所以佢<em>係</em>正定 ——
    <strong>唔需要修正 Hessian</strong> —— 但<em>需要</em>線搜索。
    用 <span class="sym">α = 1</span> 函數會上升（2.193 &gt; 1.64），
    所以試 <span class="sym">α = 0.5</span>，得到
    <span class="sym">x<sup>(1)</sup> = [0.144, −0.32]<sup>T</sup></span>。
  </p>
  <p style="margin:0">
    <strong>教訓：</strong>兩個補救方法都要測試，
    而且要預備好隨時用其中一個或者兩個都用。
    2122 同 1718 兩份終期試都需要修正 Hessian；2526 就只需要線搜索。
    你唔可以事先知道會用到邊個。
  </p>
</div>

<div class="rule">最陡下降 vs 牛頓 — 一定要分清楚（Steepest Descent vs Newton）</div>

""" + table("{{lbl:Steepest Descent vs Newton|最陡下降 vs 牛頓}}", ["", "最陡下降", "牛頓法"], [
    ["方向（Direction）", "<span class='sym'>d = −∇f(x)</span>", "<span class='sym'>d = −[∇²f(x)]<sup>−1</sup>∇f(x)</span>"],
    ["要計啲咩", "只有梯度（Gradient）", "梯度 <em>加</em> Hessian"],
    ["收斂", "慢（之字形）", "快（二次）"],
    ["會唔會崩", "唔會", "會（Hessian 唔正定或者步長太大）"],
    ["保證", "全域收斂", "起點夠近先保證"],
], aligns=["l", "l", "l"]) + r"""

<div class="rule">呢一章點樣出現喺考試</div>

""" + table("{{lbl:Appearances in Past Papers|呢一章點樣出現喺考試}}", ["試卷", "題目", "內容"], [
    ["<strong>2526 終期</strong>", "第 4 題 · 34 分",
     "四個部分：梯度同 Hessian；最陡下降配黃金分割線搜索；一次牛頓迭代（檢查 Hessian、檢查步長、搵 α）；修正 Hessian。"],
    ["2122 終期", "第 3 題 · 37 分",
     "三個駐點、Hessian 定性、線段上嘅最陡下降迭代（用斐波那契）、一次牛頓迭代。"],
    ["1718 終期", "第 3 題 · 70 分",
     "最長嗰條題。梯度、Hessian、三個候選點嘅分類，最陡下降同牛頓法。"],
    ["作業 4", "全部", "多維無約束嘅各種演算法練習。"],
], aligns=["l", "l", "l"]) + r"""

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/lec-ch05.pdf", "第 3 章 §3.3 — 多維無約束（講義）", "最陡下降、牛頓法、兩個補救方法"),
    ("assets/pdf/lec-ch05-2021.pdf", "第 3 章 §3.3 — 2021 版本", "補充例題"),
    ("assets/pdf/tut-05.pdf", "教程 5", "多維演算法練習"),
    ("assets/pdf/hw-4.pdf", "作業 4", "多維無約束最優化"),
    ("assets/pdf/hw-4-solutions.pdf", "作業 4 — 官方解答", ""),
]) + r"""

<div class="note note--key">
  <p class="note__label">下一步</p>
  <p style="margin:0">
    <a href="ch6-constrained.html"><strong>第 3 章 §3.4–3.5 — 約束最優化</strong></a>：
    拉格朗日乘子、KKT 條件，同埋切空間上面嘅二階判別。
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "ch5-nlp-nd.html"
    out.write_text(page(
        slug="ch5-nlp-nd.html",
        title="多維無約束最優化",
        crumb="<b>第 3 章 §3.3</b> · 非線性規劃 — 多維下降法",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
