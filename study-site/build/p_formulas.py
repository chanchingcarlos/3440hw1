#!/usr/bin/env python3
"""Build formulas.html — 全科公式速查表。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import page, docs, note, table, formula, ans, trap, steps, rule, filter_bar

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">參考 · 公式速查 · 印呢一張就得</p>
  <h1>公式與演算法速查表</h1>
  <p class="masthead__lede">
    全科每一條公式、常數同演算法規則，集中喺一頁。印出嚟帶住 ——
    呢個係你唔想喺 1:40 份卷喺手、發覺線搜索嗰張表砌唔出嚟嗰陣，
    最想攞到手邊嗰樣嘢。
  </p>
</div>

""" + filter_bar("搜尋公式、變數名、關鍵字…  例如“斐波那契”、“KKT”、“big-M”") + r"""

<div class="note note--warn">
  <p class="note__label">用之前請先睇呢段</p>
  <p style="margin:0">
    呢啲係<strong>吳博士喺講義同官方考試解答所使用嘅慣例</strong>，唔係教科書上唯一嘅寫法。
    特別要留意：Lagrangian 嘅正負號、黃金分割搜索線嘅方向。
    如果你喺答卷中途轉用另一套慣例，你嘅乘子同搜索點就會全部計錯。
  </p>
</div>

<div class="rule">第一部分 — 整數規劃（Integer Programming）</div>

""" + formula("{{lbl:Big-M Constant — Upper Bound|大 M 常數 — 上界}}", """
<span class="sym">x<sub>j</sub> ≤ M<sub>j</sub> y<sub>j</sub></span>，&nbsp;
<span class="sym">y<sub>j</sub> ∈ {0, 1}</span><br>
其中&nbsp;
<span class="sym">M<sub>j</sub> = min<sub>i</sub> ⌊ b<sub>i</sub> / a<sub>ij</sub> ⌋</span>，
取遍所有含 <span class="sym">x<sub>j</sub></span> 嘅約束，再加上 <span class="sym">x<sub>j</sub></span>
本身嘅任何顯式上界。
""", """
<strong>工作模式。</strong> 如果 <span class="sym">x<sub>j</sub></span> 出現喺
<span class="sym">8x<sub>1</sub> + 5x<sub>2</sub> + 6x<sub>3</sub> ≤ 480</span>、
<span class="sym">5x<sub>1</sub> + 4x<sub>2</sub> ≤ 320</span> 同
<span class="sym">3x<sub>1</sub> + 2x<sub>3</sub> ≤ 150</span>，咁
<span class="sym">M<sub>1</sub> = min{⌊480/8⌋, ⌊320/5⌋, ⌊150/3⌋} = min{60, 64, 50} = 50</span>，
<span class="sym">M<sub>2</sub> = min{⌊480/5⌋, ⌊320/4⌋} = min{96, 80} = 80</span>，
<span class="sym">M<sub>3</sub> = min{⌊480/6⌋, ⌊150/2⌋} = min{80, 75} = 75</span>。
一定要向下取整，一定要取<em>所有</em>約束嘅最小值，唔係淨係睇最緊嗰條。
""") + r"""

""" + formula("{{lbl:Five Standard IP Forms|五種標準建模形式}}", """
<strong>Either-or（互斥）：</strong>
<span class="sym">x<sub>1</sub> ≤ M + M(1 − y)</span>，&nbsp;
<span class="sym">x<sub>2</sub> ≤ M y</span>（兩者最多只有一個可以為正）<br>
<strong>If–then：</strong>
<span class="sym">x<sub>i</sub> = 0 ⟹ y<sub>j</sub> = 1</span> 變成
<span class="sym">x<sub>i</sub> ≤ M y<sub>j</sub></span><br>
<strong>k-out-of-N：</strong>
<span class="sym">Σ<sub>j∈S</sub> y<sub>j</sub> ≥ k</span>，配合
<span class="sym">Σ<sub>j∈S</sub> y<sub>j</sub> ≤ |S|</span>；“最多 k 個”版本就係
<span class="sym">Σ y<sub>j</sub> ≤ k</span><br>
<strong>Consecutive ones：</strong>
<span class="sym">y<sub>i</sub> − y<sub>i+1</sub> ≥ 0</span> 迫使
<span class="sym">y<sub>i</sub> ≥ y<sub>i+1</sub></span>，即係一開始做就要繼續做落去<br>
<strong>Disjunctive：</strong> 加 <span class="sym">Σ y<sub>j</sub> = 1</span> 同
<span class="sym">x<sub>j</sub> ≤ M<sub>j</sub> y<sub>j</sub></span>
""", """
五種之中，either-or 同 if-then 最高頻。記住 if-then 唔係加多一個約束咁簡 ——
你要將“如果 A 則 B”轉成 <span class="sym">x<sub>i</sub> ≤ M y<sub>j</sub></span>，
即係話 A 唔成立嗰陣，B 就一定要成立。
""") + r"""

<div class="rule">分支定界 — 演算法順序（Branch-and-Bound Algorithm）</div>

""" + formula("{{lbl:Step 0 — Initialization|步驟 0 — 初始化}}", """
<span class="sym">z* = −∞</span>（現有最佳解嘅目標值）。對原問題做 bounding、
fathoming 同最優性判斷；如果未被 fathom，就當佢係第一次完整迭代嘅唯一子問題。
""", """初始化之後先做第一次完整迭代。之後每一輪都係：分支 → 界定 → fathom。""") + r"""

""" + formula("{{lbl:Step 1 — Branching|步驟 1 — 分支（選父結點、選分支變數）}}", """
揀<strong>上界最好</strong>或者<strong>最近產生</strong>嘅子問題。
喺所有整數變數之中，揀 LP 鬆弛解<strong>唔係整數</strong>嘅嗰啲，
取<strong>自然次序</strong>（<span class="sym">x<sub>1</sub></span>、<span class="sym">x<sub>2</sub></span>……）
<em>第一個</em>做分支變數 <span class="sym">x<sub>j</sub></span>，其 LP 值為
<span class="sym">x̄<sub>j</sub></span>。產生兩個子問題：
<span class="sym">x<sub>j</sub> ≤ ⌊x̄<sub>j</sub>⌋</span> 同
<span class="sym">x<sub>j</sub> ≥ ⌈x̄<sub>j</sub>⌉</span>。
""", """
<strong>最易錯嘅位：</strong>分支變數一定係“第一個唔整數”，唔係最大嗰個、
亦唔係最接近整數嗰個。如果 LP 解 <span class="sym">x<sub>1</sub> = 3.75</span>、
<span class="sym">x<sub>2</sub> = 5/6</span>，咁就係 <span class="sym">x<sub>1</sub></span> 做分支。
""") + r"""

""" + formula("{{lbl:Step 2 — Bounding|步驟 2 — 界定（計上界）}}", """
解每個新子問題嘅 LP 鬆弛（LP Relaxation；兩個變數用圖形法，其他用對偶單純形法）。
鬆弛問題嘅最優值就係該子問題嘅<strong>上界</strong>。
""", """鬆弛解同時用嚟做三件事：計上界、做 fathom 測試、決定下一個分支變數。""") + r"""

""" + formula("{{lbl:Step 3 — Fathoming (Three Tests)|步驟 3 — Fathom — 三個測試}}", """
<strong>測試 1：</strong>上界 ≤ <span class="sym">z*</span> ⟹ fathom<br>
<strong>測試 2：</strong>LP 鬆弛（LP Relaxation）<strong>冇可行解</strong> ⟹ fathom<br>
<strong>測試 3：</strong>LP 鬆弛嘅最優解喺所有整數變數上<strong>都係整數</strong> ⟹ fathom（剪枝）
（若果比現有最佳解更好，就成為新嘅現有最佳解）
""", """
<strong>答題格式：</strong>先寫上界，再逐個測試寫明<strong>通過／失敗</strong>。
寫“Test 1: bound ≈23.33 &gt; z* = 23 ⇒ failed”先有分；淨係寫“bound 23.33”冇分。
""") + r"""

""" + formula("{{lbl:Result|結果}}", """
當冇剩餘子問題，現有最佳解就係最優解：
<span class="sym">(x*<sub>1</sub>, …, x*<sub>n</sub>)</span>，目標值 <span class="sym">z*</span>。
""") + r"""

<div class="note note--exam">
  <p class="note__label">考官嘅原話</p>
  <p style="margin:0">
    考試要求用上界同三個測試嘅原文。用返佢哋嘅講法，
    例如“Test 2: The LP relaxation has no feasible solution ⇒ fathomed by test 2”，
    就穩陣好多。
  </p>
</div>

<div class="rule">第二部分 — 非線性規劃（Nonlinear Programming）</div>

""" + formula("{{lbl:First-order Necessary Condition (Unconstrained)|一階必要條件（無約束）}}", """
<span class="sym">∇f(x̄) = 0</span> — <span class="sym">x̄</span> 叫做<strong>駐點</strong>。
如果 <span class="sym">f</span> 係凸嘅，咁每個駐點都係全域極小點。
""", """
喺答題簿寫法：先寫“令 <span class="sym">∇f(x*) = 0</span>”，然後逐個分量寫方程，
再解聯立方程，最後代返去檢查每個解都係真正嘅解。
""") + r"""

""" + formula("{{lbl:Second-order Conditions|二階條件}}", """
<strong>無約束：</strong><span class="sym">∇²f(x̄)</span> 正定（Positive Definite）⟹ 嚴格局部極小；
負定 ⟹ 嚴格局部極大；不定 ⟹ 鞍點。<br>
<strong>有約束：</strong>判別只喺<strong>切空間</strong>（Tangent Space，臨界方向）上做：
<span class="sym">{ y : ∇h(x*)<sup>T</sup>y = 0，&nbsp;∇g<sub>j</sub>(x*)<sup>T</sup>y = 0 for j ∈ A(x*) }</span>。
""", """
有約束嘅時候，唔可以直接睇 Hessian 正唔正定。一定要先搵一個臨界方向 y，
然後只喺嗰個方向（或嗰個子空間）上試二次型。
""") + r"""

""" + formula("{{lbl:Sylvester's Criterion (2×2 Case)|Sylvester 準則（2×2 情況）}}", """
<span class="sym">∇²f</span> 正定（Positive Definite）⟺ <span class="sym">a<sub>11</sub> &gt; 0</span> 且
<span class="sym">a<sub>11</sub>a<sub>22</sub> − a<sub>12</sub>² &gt; 0</span>。<br>
半正定（Positive Semidefinite）⟺ <span class="sym">a<sub>11</sub> ≥ 0</span>，
<span class="sym">a<sub>11</sub>a<sub>22</sub> − a<sub>12</sub>² ≥ 0</span>，
<span class="sym">a<sub>22</sub> ≥ 0</span>。<br>
負定（Negative Definite）⟺ <span class="sym">a<sub>11</sub> &lt; 0</span> 且
<span class="sym">a<sub>11</sub>a<sub>22</sub> − a<sub>12</sub>² &gt; 0</span>。<br>
不定（Indefinite）⟺ <span class="sym">a<sub>11</sub>a<sub>22</sub> − a<sub>12</sub>² &lt; 0</span>。
""", """
<strong>考試常見寫法：</strong>“Its leading principal minors are
<span class="sym">a<sub>11</sub></span> and
<span class="sym">a<sub>11</sub>a<sub>22</sub> − a<sub>12</sub>²</span>”——
跟住寫數值同結論。呢個句式直接抄。
""") + r"""

""" + formula("{{lbl:Second-order Taylor Expansion|二階泰勒展開（牛頓法嘅基礎）}}", """
<span class="sym">f(x) ≈ q(x) = f(x<sup>(k)</sup>) + ∇f(x<sup>(k)</sup>)<sup>T</sup>(x − x<sup>(k)</sup>)
+ ½ (x − x<sup>(k)</sup>)<sup>T</sup> ∇²f(x<sup>(k)</sup>) (x − x<sup>(k)</sup>)</span>
""", """牛頓法就係將 f 局部近似成二次函數，然後將呢個二次函數準確咁最小化。""") + r"""

<div class="rule">一維線搜索法（One-dimensional Line Search Methods）</div>

""" + formula("{{lbl:Exhaustive Search|窮舉搜索}}", """
喺 <span class="sym">(a, b)</span> 入面取 <span class="sym">N</span> 個等距點。
如果最好嘅值喺 <span class="sym">x<sub>K</sub></span>，最終區間係
<span class="sym">[x<sub>K−1</sub>, x<sub>K+1</sub>]</span>，長度
<span class="sym">L<sub>N</sub> = 2/(N+1) · L<sub>0</sub></span>，
<span class="sym">L<sub>0</sub> = b − a</span>。
""", """最簡單，但係同步搜索、效率低。考試通常唔會考，但值得知。""") + r"""

""" + formula("{{lbl:Dichotomous Search|二分搜索（Dichotomous）}}", """
喺 <span class="sym">a<sub>k</sub> + L<sub>k</sub>/2 − δ/2</span> 同
<span class="sym">a<sub>k</sub> + L<sub>k</sub>/2 + δ/2</span> 求值。<br>
<span class="sym">L<sub>k+2</sub> = ½ (L<sub>k</sub> + δ)</span>；若 <span class="sym">N</span> 為偶數且 ≥ 2：
<span class="sym">L<sub>N</sub> = L<sub>0</sub>(½<sup>N/2</sup> + δ(1 − ½<sup>N/2</sup>))</span>。
""", """
<strong>注意 δ</strong>：每次迭代求值位置之間嘅距離係 δ，所以兩點分別喺中點左右各 δ/2。
唔好寫成各 δ。
""") + r"""

""" + formula("{{lbl:Fibonacci Search|斐波那契搜索}}", """
<span class="sym">F<sub>0</sub> = F<sub>1</sub> = 1</span>，
<span class="sym">F<sub>k</sub> = F<sub>k−1</sub> + F<sub>k−2</sub></span> →
1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, …<br>
頭兩個點：<span class="sym">x<sub>1</sub> = a + (F<sub>N−2</sub>/F<sub>N</sub>)L<sub>0</sub></span>，
<span class="sym">x<sub>2</sub> = b − (F<sub>N−2</sub>/F<sub>N</sub>)L<sub>0</sub></span><br>
然後 <span class="sym">L<sub>2</sub> = (F<sub>N−1</sub>/F<sub>N</sub>)L<sub>0</sub></span>，
之後每個新點都對稱放置，距離為
<span class="sym">L*<sub>k</sub> = (F<sub>N−k</sub>/F<sub>N</sub>)L<sub>0</sub></span>。
""", """
<strong>要點：</strong>斐波那契法係六種方法入面<em>最快</em>嘅，但代價係
<span class="sym">N</span>（總求值次數）必須事先定好。考試通常會直接俾你
<span class="sym">N</span>，你要做嘅係砌表。
""") + r"""

""" + formula("{{lbl:Golden Section Search|黃金分割搜索}}", """
<span class="sym">τ = (√5 − 1)/2 ≈ 0.618</span>，滿足
<span class="sym">τ² + τ − 1 = 0</span>，而 <span class="sym">φ = 1/τ ≈ 1.618</span>。<br>
<span class="sym">L<sub>k</sub> = τ L<sub>k−1</sub></span>，所以
<span class="sym">L<sub>N</sub> = τ<sup>N−1</sup>L<sub>0</sub></span>。<br>
最終答案：<span class="sym">x* = ½(a<sub>N</sub> + b<sub>N</sub>)</span>，
最大誤差 <span class="sym">E<sub>N</sub> = ½(b<sub>N</sub> − a<sub>N</sub>)</span>。
""", """
每迭代只需要一次求值，而且唔使事先定 <span class="sym">N</span> ——
所以比斐波那契法靈活，但比佢慢。
""") + r"""

""" + formula("{{lbl:Bisection Method (needs f′)|平分法（Bisection，需一階導數）}}", """
令 <span class="sym">g(x) = f′(x)</span>：若 <span class="sym">g(x<sub>1</sub>)</span> 同
<span class="sym">g(a<sub>0</sub>)</span> 異號，保留 <span class="sym">[a<sub>0</sub>, x<sub>1</sub>]</span>；
若 <span class="sym">g(x<sub>1</sub>)</span> 同 <span class="sym">g(b<sub>0</sub>)</span> 異號，保留
<span class="sym">[x<sub>1</sub>, b<sub>0</sub>]</span>。<br>
<span class="sym">L<sub>k</sub> = L<sub>0</sub>/2<sup>k</sup></span>，所以
<span class="sym">L<sub>N</sub> = L<sub>0</sub>/2<sup>N</sup></span>。
""", """最快嘅一維方法，但需要第一階導數，同埋要知 <span class="sym">g(a)</span> 同
<span class="sym">g(b)</span> 嘅符號。""") + r"""

""" + formula("{{lbl:One-dimensional Newton's Method|一維牛頓法（需二階導數）}}", """
<span class="sym">x<sub>k+1</sub> = x<sub>k</sub> − f′(x<sub>k</sub>) / f″(x<sub>k</sub>)</span>。
當 <span class="sym">|f′(x<sub>k</sub>)| ≤ ε</span> 時停止。
""", """收斂速度最快，但要求初始點夠近極小點，否則好易發散。""") + r"""

""" + formula("{{lbl:False Position Method|假位置法（False Position）}}", """
<span class="sym">x<sub>k+1</sub> = x<sub>k</sub> − [ (x<sub>k</sub> − x<sub>k−1</sub>) f′(x<sub>k−1</sub>)
− f′(x<sub>k</sub>) ] / [ f′(x<sub>k−1</sub>) − f′(x<sub>k</sub>) ]</span>
""", """由牛頓法推導出嚟，用兩個初始點。假位置法唔會同平分法咁將區間縮到一半，
所以收斂慢啲。""") + r"""

""" + table("", ["方法", "需要導數", "N（L₀ = 1，δ = 0.0001）", "備註"], [
    ["窮舉", "無", "N ≥ 9 / 99 / 999", "最簡單；同步搜索"],
    ["二分", "無", "N ≥ 6 / 12 / 20", "每迭代兩次求值"],
    ["斐波那契", "無", "N ≥ 4 / 9 / 14", "<strong>最快</strong>；N 必須事先定好"],
    ["黃金分割", "無", "N ≥ 5 / 10 / 14", "每迭代一次求值；唔使事先定 N"],
], aligns=["l", "l", "l", "l"]) + r"""

<div class="note note--key">
  <p class="note__label">對照表點睇</p>
  <p style="margin:0">
    上面三欄數字係 <span class="sym">L<sub>0</sub> = 1</span> 同
    <span class="sym">δ = 0.0001</span> 之下，最終區間長度分別為
    <span class="sym">0.1</span>、<span class="sym">0.01</span>、<span class="sym">0.001</span> 時嘅
    <span class="sym">N</span>。如果題目問“需要幾多次求值”，指嘅就係呢張表。
  </p>
</div>

<div class="rule">多維無約束最優化（Multidimensional Unconstrained Optimization）</div>

""" + formula("{{lbl:Steepest Descent Method|最陡下降法}}", """
方向：<span class="sym">d<sub>k</sub> = −∇f(x<sup>(k)</sup>)</span><br>
線搜索：喺 <span class="sym">α ≥ 0</span> 上最小化
<span class="sym">φ(α) = f(x<sup>(k)</sup> + α d<sub>k</sub>)</span>，得
<span class="sym">α*<sub>k</sub></span><br>
更新：<span class="sym">x<sup>(k+1)</sup> = x<sup>(k)</sup> + α*<sub>k</sub> d<sub>k</sub></span><br>
全域收斂，但等高線越“拉長”收斂越慢。
""", """
<strong>答題要點：</strong>要寫低初始點 <span class="sym">a<sub>0</sub></span>，
再寫 <span class="sym">b<sub>0</sub> = a<sub>0</sub> − ∇f(a<sub>0</sub>)</span>，
然後喺呢條線段上做線搜索（2526 第 4 題用黃金分割法，2122 第 3 題用斐波那契法）。
""") + r"""

""" + formula("{{lbl:Newton-Raphson Method|牛頓法}}", """
<span class="sym">d<sub>N</sub> = −[∇²f(x<sup>(k)</sup>)]<sup>−1</sup> ∇f(x<sup>(k)</sup>)</span><br>
<span class="sym">x<sup>(k+1)</sup> = x<sup>(k)</sup> + α*<sub>k</sub> d<sub>N</sub></span>
（純牛頓法 <span class="sym">α*<sub>k</sub> = 1</span>）<br>
有兩個位會令佢崩：<strong>(i)</strong> <span class="sym">∇²f</span> 唔係正定或者係奇異；
<strong>(ii)</strong> <span class="sym">f(x<sup>(k)</sup> + d<sub>N</sub>) ≥ f(x<sup>(k)</sup>)</span>。<br>
若 <span class="sym">∇²f(x*)</span> 正定且起點夠近，收斂階至少為 <strong>2</strong>。
""", """
考試通常只要求做<strong>一次</strong>迭代。所以你要寫齊：梯度、Hessian、
牛頓方向、更新後嘅點。
""") + r"""

""" + formula("{{lbl:Newton's Method + Line Search|牛頓法 + 線搜索}}", """
若 <span class="sym">f(x<sup>(k)</sup> + d<sub>N</sub>) &lt; f(x<sup>(k)</sup>)</span>，
取 <span class="sym">α*<sub>k</sub> = 1</span>；否則搵
<span class="sym">0 &lt; α*<sub>k</sub> ≤ 1</span> 使
<span class="sym">f(x<sup>(k)</sup> + α*<sub>k</sub>d<sub>N</sub>) &lt; f(x<sup>(k)</sup>)</span>。
""", """呢個修補方法處理“方向啱但步長太大”嘅情況。""") + r"""

""" + formula("{{lbl:Newton's Method + Line Search + Modified Hessian|牛頓法 + 線搜索 + 修正 Hessian}}", """
將 Hessian 換成 <span class="sym">∇²f(x<sup>(k)</sup>) + β<sub>k</sub>I</span>，
<span class="sym">β<sub>k</sub> ≥ 0</span>，於是<br>
<span class="sym">x<sup>(k+1)</sup> = x<sup>(k)</sup> − α*<sub>k</sub>[∇²f(x<sup>(k)</sup>) + β<sub>k</sub>I]<sup>−1</sup>∇f(x<sup>(k)</sup>)</span><br>
<span class="sym">β<sub>k</sub></span> 極大 ⟹ 最陡下降法；
<span class="sym">β<sub>k</sub> = 0</span> ⟹ 純牛頓法。
""", """
<strong>點樣揀 β：</strong>令 <span class="sym">∇²f(x<sup>(k)</sup>) + β<sub>k</sub>I</span> 正定嘅最小
<span class="sym">β<sub>k</sub></span>。若 <span class="sym">∇²f</span> 本身正定，就取
<span class="sym">β<sub>k</sub> = 0</span>。
""") + r"""

""" + formula("{{lbl:Prototype Problem|原型題（考試常用）}}", """
<span class="sym">f(x) = (x<sub>2</sub> − x<sub>1</sub>²)² + (1 − x<sub>1</sub>)²</span><br>
<span class="sym">∇f(x) = [ −4x<sub>1</sub>(x<sub>2</sub> − x<sub>1</sub>²) + 2(x<sub>1</sub> − 1) ; 2(x<sub>2</sub> − x<sub>1</sub>²) ]<sup>T</sup></span><br>
<span class="sym">∇²f(x) = [ 12x<sub>1</sub>² − 4x<sub>2</sub> + 2 , −4x<sub>1</sub> ; −4x<sub>1</sub> , 2 ]</span>
""", """記熟呢個原型。1718、2122、2526 三份卷嘅多維題都用過類似嘅函數。""") + r"""

<div class="rule">約束最優化（Constrained Optimization）</div>

""" + formula("{{lbl:The Lagrangian (Equality Constraints)|Lagrangian（等式約束）— 本課程嘅正負號}}", """
<span class="sym">L(x, λ) = f(x) + Σ<sub>i=1</sub><sup>m</sup> λ<sub>i</sub> h<sub>i</sub>(x)</span><br>
一階：<span class="sym">∇f(x*) + Σ<sub>i</sub> λ<sub>i</sub>* ∇h<sub>i</sub>(x*) = 0</span>，
<span class="sym">h(x*) = 0</span><br>
二階：對所有 <span class="sym">y ≠ 0</span> 且
<span class="sym">∇h(x*)<sup>T</sup>y = 0</span>，
<span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L(x*, λ*)y &gt; 0</span> ⟹ 嚴格局部極小
""", """
<strong>呢個正負號係考試答案用嘅。</strong> 例如 2526 份卷解答喺
<span class="sym">x* = [±1, 0]<sup>T</sup></span>  得到
<span class="sym">λ* = 1</span>。用錯符號就會得到 <span class="sym">λ* = −1</span>，分就冇咗。
""") + r"""

""" + formula("{{lbl:KKT Conditions (Inequality Constraints)|KKT 條件（不等式約束）}}", """
<span class="sym">L(x, λ, μ) = f(x) + Σ<sub>i</sub> λ<sub>i</sub>h<sub>i</sub>(x) + Σ<sub>j</sub> μ<sub>j</sub>g<sub>j</sub>(x)</span>，
其中 <span class="sym">g<sub>j</sub>(x) ≤ 0</span>。咁喺 <span class="sym">x*</span>：<br>
1. <span class="sym">g(x*) ≤ 0</span><br>
2. <span class="sym">h(x*) = 0</span><br>
3. <span class="sym">∇<sub>x</sub>L(x*, λ*, μ*) = 0</span><br>
4. <span class="sym">μ*<sub>j</sub> g<sub>j</sub>(x*) = 0</span>（互補條件）<br>
5. <span class="sym">μ*<sub>j</sub> ≥ 0</span><br>
6. <span class="sym">y<sup>T</sup>∇²<sub>xx</sub>L(x*, λ*, μ*)y ≥ 0</span>，對所有
<span class="sym">y ≠ 0</span> 且
<span class="sym">∇h<sub>i</sub>(x*)<sup>T</sup>y = 0</span>、
<span class="sym">∇g<sub>j</sub>(x*)<sup>T</sup>y = 0</span> for
<span class="sym">j ∈ A(x*)</span>（<strong>起作用</strong>嘅約束集）
""", """
<strong>考試答題順序：</strong>逐條編號寫 1 至 6，唔好跳。
第 4 條（互補）最常錯 ——
唔好假設每個 <span class="sym">μ<sub>j</sub></span> 都係 0，要用第 4 條逐個推。
""") + r"""

<div class="rule">動態規劃與馬爾可夫鏈</div>

""" + formula("{{lbl:Bellman's Principle of Optimality|貝爾曼最優性原理}}", """
<span class="sym">f<sub>n</sub>(s) = max<sub>u</sub> { r(s, u) + f<sub>n+1</sub>(s') }</span>，
其中 <span class="sym">s</span> 係狀態、<span class="sym">u</span> 係決策、
<span class="sym">s' = T(s, u)</span> 係轉移後狀態。
<span class="sym">f<sub>n</sub>(s)</span> 係由狀態 <span class="sym">s</span> 出發仲有
<span class="sym">n</span> 個階段時嘅最優總收益。
""", """
<strong>倒推法順序：</strong>由最後一個階段 <span class="sym">f<sub>N</sub>(s) = r(s)</span> 開始，
逐個階段向前推，砌一張“階段 × 狀態”嘅表。
""") + formula("{{lbl:DP Standard Elements|DP 五大要素}}", """
<span class="sym">stage</span>（階段）、<span class="sym">state</span>（狀態）、
<span class="sym">decision</span>（決策）、<span class="sym">transition function</span>（轉移函數）、
<span class="sym">return function</span>（收益函數）。
""", """
<strong>最易錯：</strong>狀態一定要足以決定“由呢度開始仲可以做咩”——
如果同一個狀態喺唔同時點有唔同選擇，就唔係有效狀態。
""") + formula("{{lbl:Transition Probability Matrix|狀態轉移機率矩陣}}", """
<span class="sym">P<sub>ij</sub> = P(X<sub>t+1</sub> = j | X<sub>t</sub> = i)</span>，
<span class="sym">P</span> 每行加埋等於 1。n 步轉移機率矩陣係
<span class="sym">P<sup>(n)</sup> = P<sup>n</sup></span>。
""", """
<strong>方向要睇清楚：</strong>如果老師用列向量（<span class="sym">x<sub>t+1</sub> = Pᵀx<sub>t</sub></span>），
就要按佢嘅寫法，唔好自己改。畫表時每格寫點解係咁數。
""") + formula("{{lbl:Steady-state Distribution|穩態分佈}}", """
<span class="sym">π = πP</span>，即 <span class="sym">π(P − I) = 0</span>，連同
<span class="sym">Σ<sub>i</sub> π<sub>i</sub> = 1</span>。
另一個寫法：<span class="sym">π<sup>T</sup>(P − I) = 0</span>（行向量）。
""", """
<strong>步驟：</strong>① 寫出平衡方程（通常得 n − 1 條獨立方程）；
② 加總和等於 1；③ 聯立求解；④ <strong>驗算</strong>把 π 代回 <span class="sym">πP</span> 睇係咪等於 π。
""") + formula("{{lbl:Absorbing Chain|吸收鏈}}", """
吸收狀態係 <span class="sym">P<sub>ii</sub> = 1</span> 嘅狀態；一旦進入就永遠留喺度。
矩陣 <span class="sym">P</span> 可寫成 <span class="sym">P = [Q R; 0 I]</span>，
<span class="sym">Q</span> 係暫態狀態之間嘅轉移、<span class="sym">R</span> 係由暫態到吸收狀態嘅轉移。
<span class="sym">F = (I − Q)<sup>−1</sup></span> 係基本矩陣。
""", """
<strong>期望步數</strong>由 <span class="sym">t = N( I − Q )<sup>−1</sup></span> 計
（<span class="sym">N</span> 係起始狀態個數）。
""") + formula("{{lbl:Markov Decision Process (MDP)|馬爾可夫決策過程}}", """
一個 MDP 由五樣嘢組成：狀態集 <span class="sym">S</span>、決策集 <span class="sym">A</span>、
轉移機率 <span class="sym">P(s'|s,a)</span>、收益 <span class="sym">r(s,a,s')</span>、折扣因子
<span class="sym">γ ∈ [0, 1)</span>。目標係搵一個 <strong>策略</strong>
<span class="sym">π: S → A</span>，最大化
<span class="sym">V<sup>π</sup>(s) = E<sub>π</sub>[ Σ<sub>t=0</sub><sup>∞</sup> γ<sup>t</sup> R<sub>t+1</sub> | X<sub>t</sub> = s ]</span>。
""", """
<strong>Bellman 最優方程：</strong>
<span class="sym">V*(s) = max<sub>a</sub> { Σ<sub>s'</sub> P(s'|s,a)[ r(s,a,s') + γ V*(s') ] }</span>。
""") + r"""

<div class="rule">考試常用英文句式</div>

""" + table("", ["場合", "照抄呢句"], [
    ["證明正定",
     "Its leading principal minors are 3 and 55. Since both are positive, "
     "the Hessian is positive definite by Sylvester's criterion."],
    ["fathom 測試",
     "Bound ≈ 23.33 &gt; z* = 23, so test 1 fails. The LP relaxation has no "
     "feasible solution, so it is fathomed by test 2."],
    ["LP 解係整數",
     "The optimal solution of the LP relaxation is integral, so the node is "
     "fathomed by test 3 and becomes the incumbent solution."],
    ["分支變數",
     "The first fractional variable in natural order is x₁ = 3.75, so we "
     "branch on x₁."],
    ["KKT",
     "The multiplier μ₁ = 0 by complementary slackness since g₁(x*) &lt; 0."],
    ["切空間",
     "The critical direction y must satisfy ∇h(x*)ᵀy = 0."],
], aligns=["l", "l"]) + r"""

<div class="note note--exam">
  <p class="note__label">點解要用英文</p>
  <p style="margin:0">
    試卷同官方解答都係英文，而標卷員係睇英文答卷。技術句式照抄英文，
    解釋先用中文 —— 咁樣最快，亦最穩陣。
  </p>
</div>

<div class="note note--key">
  <p class="note__label">返去考試</p>
  <p style="margin:0">
    <a href="index.html">主頁</a> ·
    <a href="exam-final-2526.html">2526 逐題解</a> ·
    <a href="exam-day.html">考試日須知</a> ·
    <a href="past-papers.html">歷屆試卷</a> ·
    <a href="library.html">PDF 資料庫</a>
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "formulas.html"
    html = page(
        slug="formulas.html",
        title="公式速查表",
        crumb="<b>參考</b> · 公式與演算法",
        body=BODY,
    )
    # 為每張公式卡加上 data-ff 搜尋鍵（label + 內文文字）
    import re as _re
    import html as _html

    def _add_keys(m):
        whole = m.group(0)
        label = _re.sub(r"<[^>]+>", "", m.group(1))
        plain = _re.sub(r"<[^>]+>", " ", whole)
        plain = _html.unescape(_re.sub(r"\s+", " ", plain)).strip()[:200]
        key = _html.escape(label + " " + plain, quote=True)
        return whole.replace('<div class="formula">',
                            f'<div class="formula" data-ff="{key}">', 1)

    html = _re.sub(
        r'<div class="formula"><span class="formula__lbl">(.*?)</span>.*?(?=<div class="formula">|<div class="rule">|$)',
        _add_keys, html, flags=_re.S)
    out.write_text(html, encoding="utf-8")
    print("wrote", out)
