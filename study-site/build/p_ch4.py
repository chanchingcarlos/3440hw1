#!/usr/bin/env python3
"""Build ch4-nlp-1d.html — 講義第 3 章 §3.2：一維無約束最優化。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, docs, note, table, eq, formula, ans, trap, steps, rule, subhead,
                   tool, line_search, kcards, timeline, term, term_first, term_label,
                   term_note, reset_terms)

reset_terms()

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">第 3 章 · 非線性規劃 — §3.2 一維無約束最優化</p>
  <h1>線搜索法</h1>
  <p class="masthead__lede">
    線搜索係解決一維最小化問題嘅程序。佢係最陡下降法同牛頓法嘅引擎室，
    而且喺呢門課係直接、而且係重複地考 —— 自 2017 年起每一份終期試都有線搜索題，
    2018 年嗰份更加喺同一條題入面用咗兩個唔同嘅方法。
  </p>
  <p class="masthead__note">
    <strong>呢章要點</strong>　題目一出現就分清係邊種方法，然後照住砌表。
    記得寫低每次淘汰嘅理由（保留邊個區間），唔可以淨係抄數字。
  </p>
</div>

<div class="rule">框架（Framework）— {{t:unconstrained_optimization}}</div>

""" + eq("{{lbl:Problem|問題}}", """
Min f(x), &nbsp; s.t. &nbsp; x ∈ S = [a, b] ⊂ ℝ<br><br>
其中 f : ℝ ↦ ℝ，&nbsp; [a, b] 係一個已給嘅 {{t:interval_of_uncertainty}}（不確定區間），
而 f 喺 [a, b] 上係<strong>{{t:unimodal_function}}</strong>嘅。
""") + r"""

<p>
  <strong>{{t:unimodal_function}}（單峰）</strong>嘅意思：如果
  <span class="sym">a &lt; x<sub>1</sub> &lt; x<sub>2</sub> &lt; x<sup>*</sup> &lt; x<sub>3</sub> &lt; x<sub>4</sub> &lt; b</span>
  而 <span class="sym">x<sup>*</sup></span> 係極小點，咁
  <span class="sym">f(a) &gt; f(x<sub>1</sub>) &gt; f(x<sub>2</sub>) &gt; f(x<sup>*</sup>)</span>
  同 <span class="sym">f(x<sup>*</sup>) &lt; f(x<sub>3</sub>) &lt; f(x<sub>4</sub>) &lt; f(b)</span>。
  下面每一種方法都只靠呢個假設，冇其他 ——
  呢個假設就係 {{t:unimodal_function}}（單峰性）。
</p>

""" + tool("線搜索模擬器 — 砌表之前先喺度試一次", line_search({
    "fn": "quad", "method": "fib", "a": 0, "b": 1, "c": 0.65, "N": 6, "delta": 0.01
}), "互動工具", """
揀個方法同函數，然後撳<strong>“做一步”</strong>睇下淘汰過程。
每次迭代都會話你知保留邊個區間同點解 —— 呢個就係答題簿上面要寫嘅嗰句。
想一次睇晒就撳<strong>“跑到最後”</strong>。圖上面每一個點都標住
<span class="sym">f(x)</span> 嘅值，虛線係假設極小點 <span class="sym">x* = ½(a+b)</span>。
""") + r"""

""" + subhead("4.1", "淘汰法") + r"""

<p>已知喺 <span class="sym">a &lt; x<sub>1</sub> &lt; x<sub>2</sub> &lt; b</span> 嘅兩個求值
  （<span class="sym">f(x<sub>1</sub>)</span> 同 <span class="sym">f(x<sub>2</sub>)</span>）：</p>

""" + table("", ["情況", "條件", "淘汰"], [
    ["1", "<span class='sym'>f(x<sub>1</sub>) &lt; f(x<sub>2</sub>)</span>", "[x<sub>2</sub>, b]"],
    ["2", "<span class='sym'>f(x<sub>1</sub>) &gt; f(x<sub>2</sub>)</span>", "[a, x<sub>1</sub>]"],
    ["3", "<span class='sym'>f(x<sub>1</sub>) = f(x<sub>2</sub>)</span>",
     "兩邊都淘汰 [a, x<sub>1</sub>] 同 [x<sub>2</sub>, b]（罕見 — 通常唔理）"],
], aligns=["c", "l", "l"]) + r"""

""" + formula("{{lbl:Output of Every Method|每一種方法嘅輸出}}", """
或者<br>
&nbsp;&nbsp;1. 最終嘅不確定區間 <span class="sym">[a<sub>N</sub>, b<sub>N</sub>]</span>，或者<br>
&nbsp;&nbsp;2. <strong>假設極小點</strong> <span class="sym">x* = ½(a<sub>N</sub> + b<sub>N</sub>)</span>，同埋<br>
&nbsp;&nbsp;&nbsp;&nbsp;其<strong>最大誤差</strong> <span class="sym">E<sub>N</sub> = ½(b<sub>N</sub> − a<sub>N</sub>)</span>
""", """
<strong>答題要寫齊呢兩樣。</strong>淨係報區間長度唔夠，
一定要寫假設極小點同最大誤差。
""") + r"""

<div class="rule">六種方法（Six Line Search Methods）</div>

""" + subhead("4.2", "窮舉搜索（Exhaustive Search）") + r"""

<p>
  喺 <span class="sym">N</span> 個等距點求值，揀最好嗰個，保留佢左右兩個鄰居。
</p>

""" + formula("公式", """
<span class="sym">x<sub>k</sub> = a + [k/(N+1)] L<sub>0</sub></span>, &nbsp; k = 1,…,N, &nbsp; <span class="sym">L<sub>0</sub> = b − a</span><br>
<span class="sym">K = arg min<sub>k</sub> f(x<sub>k</sub>)</span><br>
最終區間 = <span class="sym">[x<sub>K−1</sub>, x<sub>K+1</sub>]</span>, &nbsp; <span class="sym">L<sub>N</sub> = [2/(N+1)] L<sub>0</sub></span><br>
<span class="sym">x* = x<sub>K</sub></span>, &nbsp; <span class="sym">E<sub>N</sub> = L<sub>0</sub>/(N+1)</span>
""", """
<strong>原型</strong>（a = 0, b = 1, N = 6）：最好嘅值喺
<span class="sym">x<sub>5</sub> = 5/7</span>，<span class="sym">f = 0.80</span>。
最終區間 <span class="sym">[4/7, 6/7]</span>，長度 <span class="sym">2/7</span>，
假設極小點 <span class="sym">5/7 = 0.71429</span>，最大誤差 <span class="sym">1/7</span>。
""") + r"""

""" + trap("""
<p style="margin:0">
<strong>缺點：</strong>唔用淘汰法；<span class="sym">N</span> 必須事先定好；
屬於同步搜索，效率相對低。考試通常唔會考呢種，
但如果題目只係話“窮舉”，呢啲公式就係答案。
</p>
""") + r"""

""" + subhead("4.3", "二分搜索（Dichotomous Search）") + r"""

<p>
  喺中點左右各距離 <span class="sym">δ</span> 嘅兩個點求值，每次淘汰接近一半嘅區間。
</p>

""" + formula("公式", """
<span class="sym">x<sub>k−1</sub> = a<sub>k−2</sub> + L<sub>k−2</sub>/2 − δ/2</span><br>
<span class="sym">x<sub>k</sub> &nbsp;&nbsp;&nbsp;= a<sub>k−2</sub> + L<sub>k−2</sub>/2 + δ/2</span><br><br>
若 <span class="sym">f(x<sub>k−1</sub>) &lt; f(x<sub>k</sub>)</span>：&nbsp;
<span class="sym">[a<sub>k</sub>, b<sub>k</sub>] = [a<sub>k−2</sub>, x<sub>k</sub>]</span><br>
否則：&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
<span class="sym">[a<sub>k</sub>, b<sub>k</sub>] = [x<sub>k−1</sub>, b<sub>k−2</sub>]</span><br><br>
<span class="sym">L<sub>k</sub> = L<sub>k−2</sub>/2 + δ/2</span><br>
<span class="sym">L<sub>N</sub> = (L<sub>0</sub>/2<sup>N/2</sup> + δ)(1 − 1/2<sup>N/2</sup>)</span>
""", """
<strong>最易錯：</strong>兩個求值位置<em>距離</em>係
<span class="sym">δ</span>，所以分別喺中點左右各 <span class="sym">δ/2</span>，
唔係各 <span class="sym">δ</span>。寫錯呢個，之後所有數都錯。
""") + r"""

<p>
  <strong>原型</strong>（a = 0, b = 1, N = 6, δ = 0.0001）：最終區間
  <span class="sym">[0.62494, 0.75003]</span>，長度 <span class="sym">0.12509</span>，
  <span class="sym">x* = 0.68748</span>，<span class="sym">E = 0.06254</span>。
</p>

<div class="note note--warn">
  <p class="note__label">效率陷阱</p>
  <p style="margin:0">
    隨住 <span class="sym">k</span> 增加，<span class="sym">L<sub>k</sub></span> 收縮，
    但 <span class="sym">δ</span> 唔變，所以 <span class="sym">δ/L<sub>k</sub></span> 愈大，
    效率<em>會下降</em>。呢個就係 1718 終期試要求你<strong>證明二分搜索
    用固定 δ 永遠達唔到容差 ε = 0.02</strong>嘅原因 ——
    最終區間長度有下界 <span class="sym">δ</span>。
  </p>
</div>

""" + subhead("4.4", "斐波那契搜索（Fibonacci Search）") + r"""

<p>
  縮區間方法入面<strong>最快</strong>嘅一種（{{t:fibonacci_search}}）。
  佢將每個新求值點嘅位置最優化，令之前嘅資訊可以重用得最多。
</p>

""" + eq("{{lbl:Fibonacci Numbers|斐波那契數}}", """
F<sub>0</sub> = F<sub>1</sub> = 1, &nbsp; F<sub>k</sub> = F<sub>k−1</sub> + F<sub>k−2</sub><br>
{ 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, … }
""") + r"""

""" + formula("公式", """
<span class="sym">L*<sub>2</sub> = [F<sub>N−2</sub>/F<sub>N</sub>] L<sub>0</sub></span><br>
<span class="sym">x<sub>1</sub> = a + [F<sub>N−2</sub>/F<sub>N</sub>] L<sub>0</sub></span><br>
<span class="sym">x<sub>2</sub> = b − [F<sub>N−2</sub>/F<sub>N</sub>] L<sub>0</sub> = a + [F<sub>N−1</sub>/F<sub>N</sub>] L<sub>0</sub></span><br><br>
<span class="sym">L*<sub>k</sub> = [F<sub>N−k</sub>/F<sub>N−(k−2)</sub>] L<sub>k−1</sub></span><br>
<span class="sym">L<sub>k</sub> &nbsp;&nbsp;&nbsp;= [F<sub>N−(k−1)</sub>/F<sub>N</sub>] L<sub>0</sub></span><br><br>
<span class="sym">L<sub>N</sub> = L<sub>0</sub>/F<sub>N</sub></span> &nbsp;或&nbsp;
<span class="sym">L<sub>0</sub>/F<sub>N</sub> + δ</span><br>
<span class="sym">E<sub>N</sub> = ½(L<sub>0</sub>/F<sub>N</sub> + δ)</span>
""", """
第一次求值喺 <span class="sym">x<sub>1</sub></span>；之後每次迭代只需要<em>一次</em>新求值，
因為每次迭代嘅第二個點同上一次保留嘅點重合。
第 <span class="sym">N</span> 個點放喺
<span class="sym">x<sub>N</sub> = a<sub>N−1</sub> + L<sub>N−1</sub>/2 + δ</span> ——
中點加 <span class="sym">δ</span>。呢個“加 δ”係最常被漏掉嘅細節。
""") + r"""

<p>
  <strong>原型</strong>（a = 0, b = 1, N = 6, δ = 0.0001）：最終區間
  <span class="sym">[8/13, 9/13]</span>，長度 <span class="sym">1/13</span>，
  <span class="sym">x* = 17/26 = 0.65385</span>，<span class="sym">E = 1/26</span>。
</p>

<p>
  <strong>優點：</strong>每次迭代一次求值；最快嘅方法。
  <strong>缺點：</strong><span class="sym">N</span> 必須事先定好；要自己砌斐波那契數列。
</p>

""" + subhead("4.5", "黃金分割搜索（Golden Section Search）") + r"""

<p>
  {{t:fibonacci_search}} 要求事先知道 <span class="sym">N</span>。
  {{t:golden_section_search}} 用一個常數取代斐波那契比值，
  所以唔使知道 <span class="sym">N</span> —— 代價係慢少少。
</p>

""" + eq("{{lbl:Golden Ratio|黃金比例}}", """
τ = (√5 − 1)/2 ≈ 0.618 &nbsp;&nbsp;（φ = 1/τ ≈ 1.618 亦稱為黃金比例）<br><br>
τ 滿足 τ² + τ − 1 = 0
""") + r"""

""" + formula("公式", """
<span class="sym">L<sub>k</sub> = τ L<sub>k−1</sub> = τ<sup>k−1</sup> L<sub>0</sub></span><br>
<span class="sym">L<sub>N</sub> = τ<sup>N−1</sup> L<sub>0</sub></span><br><br>
<span class="sym">x<sub>1</sub> = a<sub>0</sub> + τ L<sub>0</sub></span><br>
之後將每個 <span class="sym">x<sub>k</sub></span> 對稱放喺
<span class="sym">[a<sub>k−1</sub>, b<sub>k−1</sub>]</span> 入面，關於保留咗嗰個舊點
""", """
<strong>答題寫法：</strong>寫 <span class="sym">τ = 0.618</span>，
然後逐次寫 <span class="sym">L<sub>k</sub> = τ L<sub>k−1</sub></span>，
再寫新求值點。記得每次迭代只需要<em>一次</em>求值。
""") + r"""

<p>
  <strong>原型</strong>（a = 0, b = 1, N = 6, τ = 0.61803399）：最終區間
  <span class="sym">[0.61803, 0.70820]</span>，長度 <span class="sym">0.09017</span>，
  <span class="sym">x* = 0.66312</span>，<span class="sym">E = 0.04508</span>。
</p>

""" + subhead("4.6", "平分法（Bisection Method）— 用一階導數") + r"""

<p>
  呢種方法（{{t:bisection_method}}）要 <span class="sym">f′</span>，唔係 <span class="sym">f</span>。
  令 <span class="sym">g(x) = f′(x)</span>；咁
  <span class="sym">g(a)g(b) &lt; 0</span> 就保證（由介值定理）
  <span class="sym">g</span> 喺 <span class="sym">(a, b)</span> 有一個根。
  然後平分、睇符號、重複。
</p>

""" + formula("公式", """
<span class="sym">L<sub>k</sub> = L<sub>k−1</sub>/2 = L<sub>0</sub>/2<sup>k</sup></span><br>
<span class="sym">L<sub>N</sub> = L<sub>0</sub>/2<sup>N</sup></span><br><br>
若 <span class="sym">g(x<sub>1</sub>)</span> 同 <span class="sym">g(a<sub>0</sub>)</span> 異號 →
<span class="sym">[a<sub>1</sub>, b<sub>1</sub>] = [a<sub>0</sub>, x<sub>1</sub>]</span><br>
若 <span class="sym">g(x<sub>1</sub>)</span> 同 <span class="sym">g(b<sub>0</sub>)</span> 異號 →
<span class="sym">[a<sub>1</sub>, b<sub>1</sub>] = [x<sub>1</sub>, b<sub>0</sub>]</span>
""", """
<strong>答題要點：</strong>每次寫明你計咗 <span class="sym">g(x<sub>1</sub>)</span>，
同 <span class="sym">g(a<sub>0</sub>)</span>／<span class="sym">g(b<sub>0</sub>)</span> 符號相反，
所以保留邊一邊。符號判斷要寫出嚟先有分。
""") + r"""

<p>
  <strong>優點：</strong>快。<strong>缺點：</strong>要一階導數，
  同埋要知 <span class="sym">g(a)</span> 同 <span class="sym">g(b)</span> 嘅符號。
</p>

""" + subhead("4.7", "牛頓法（Newton-Raphson Method，一維）") + r"""

""" + formula("{{lbl:Formula|公式}}", """
<span class="sym">x<sub>k+1</sub> = x<sub>k</sub> − f′(x<sub>k</sub>) / f″(x<sub>k</sub>)</span>
""", """
<strong>前提假設：</strong><span class="sym">f ∈ C²[a,b]</span>、單峰；
極小點滿足 <span class="sym">f″(x<sup>*</sup>) &gt; 0</span>；
初始點 <span class="sym">x<sub>0</sub></span> 已給，而且夠近
<span class="sym">x<sup>*</sup></span>。
""") + r"""

<p>
  <strong>原型</strong>（<span class="sym">f(x) = 12x⁶ + 3x⁴ − 12x + 7</span> 喺
  <span class="sym">[0,1]</span>）：
</p>

""" + table("", ["k", "x<sub>k</sub>", "f(x<sub>k</sub>)", "f′(x<sub>k</sub>)", "f″(x<sub>k</sub>)"], [
    ["0", "1.00000000", "10.00000000", "72.000", "396.000"],
    ["1", "0.81818182", "2.12600864", "20.971", "185.424"],
    ["2", "0.70508362", "0.75488262", "4.753", "106.872"],
    ["3", "0.66060775", "0.64138867", "0.518", "81.471"],
    ["4", "0.65446241", "0.63977963", "8.66e−3", "81.465"],
    ["5", "0.65435608", "0.63977917", "2.55e−6", "81.427"],
    ["6", "0.65435605", "0.63977917", "2.20e−13", "81.427"],
], aligns=["c", "r", "r", "r", "r"]) + r"""

<p>
  <strong>優點：</strong>最快嘅方法。<strong>缺點：</strong>要二階導數；
  <span class="sym">x<sub>0</sub></span> 必須夠近 <span class="sym">x<sup>*</sup></span>。
</p>

""" + subhead("4.8", "假位置法（False Position Method）") + r"""

""" + formula("公式", """
<span class="sym">x<sub>k+1</sub> = x<sub>k</sub> − [ (x<sub>k−1</sub> − x<sub>k</sub>) / (f′(x<sub>k−1</sub>) − f′(x<sub>k</sub>)) ] · f′(x<sub>k</sub>)</span>
""", """
佢將 <span class="sym">g = f′</span> 嘅一階泰勒展開用<em>弦</em>去近似，
而唔係用切線。所以只需要一階導數，但需要兩個起始點。
收斂階係 <strong>1.618</strong>，牛頓法係 <strong>2</strong>。
""") + r"""

<p>
  <strong>原型</strong>：由 <span class="sym">x<sub>−1</sub> = 1.0</span>、
  <span class="sym">x<sub>0</sub> = 0.9</span> 開始，
  七次迭代後到達 <span class="sym">x* = 0.65435659</span>。
</p>

<div class="rule">對照表 — 一定要背（Comparison Table）</div>

""" + table("{{lbl:Minimum Number of Function Evaluations|所需最少函數求值次數}}（L₀ = 1，δ = 0.0001）",
    ["方法", "E<sub>N</sub> ≤ 0.1", "E<sub>N</sub> ≤ 0.01", "E<sub>N</sub> ≤ 0.001", "要導數？", "事先知 N？"], [
    ["窮舉搜索（Exhaustive）", "N ≥ 9", "N ≥ 99", "N ≥ 999", "否", "是"],
    ["二分搜索（Dichotomous）", "N ≥ 6", "N ≥ 12", "N ≥ 20", "否", "否"],
    ["<strong>斐波那契搜索（Fibonacci）</strong>", "<strong>N ≥ 4</strong>", "<strong>N ≥ 9</strong>", "<strong>N ≥ 14</strong>", "否", "是"],
    ["黃金分割搜索（Golden Section）", "N ≥ 5", "N ≥ 10", "N ≥ 14", "否", "否"],
], aligns=["l", "c", "c", "c", "c", "c"]) + r"""

""" + note("{{lbl:Which Method?|點樣揀}}", """
<ul style="margin-bottom:0">
<li><strong>求值次數固定，要最快：</strong>斐波那契搜索
      （{{t:fibonacci_search}}）。</li>
<li><strong>唔知 N：</strong>黃金分割（Golden Section Search）或二分。</li>
<li><strong>導數平：</strong>平分法（Bisection Method，要 <span class="sym">f′</span>）
      或牛頓法（Newton's Method，要 <span class="sym">f′</span>、<span class="sym">f″</span>）。</li>
<li><strong>題目話“with N function evaluations”：</strong>就係指斐波那契、黃金分割、二分或窮舉。
  如果題目點名咗邊種方法，就用嗰種 —— 唔好用“更好”嗰種代替。</li>
</ul>
""", "key") + r"""

<div class="rule">收斂速度（Rate of Convergence）</div>

""" + eq("{{lbl:Definition|定義}}", """
<b>收斂階 p</b>（對 <span class="sym">{r<sub>k</sub> → r<sup>*</sup>}</span>）：<br>
&nbsp;&nbsp;0 &lt; lim<sub>k→∞</sub> |r<sub>k+1</sub> − r<sup>*</sup>| / |r<sub>k</sub> − r<sup>*</sup>|<sup>p</sup> = β &lt; ∞<br><br>
<b>線性收斂</b>（階 1）：&nbsp;
0 &lt; lim |r<sub>k+1</sub> − r<sup>*</sup>| / |r<sub>k</sub> − r<sup>*</sup>| = β &lt; 1<br><br>
例子：<span class="sym">r<sub>k</sub> = 1/k</span> → 階 1，唔係線性 ·
<span class="sym">r<sub>k</sub> = a<sup>k</sup></span> (0&lt;a&lt;1) → 階 1，比值 a ·
<span class="sym">r<sub>k</sub> = a<sup>2k</sup></span> → 階 2
""") + r"""

""" + table("{{lbl:Rate of Convergence|收斂速度}}", ["方法", "收斂階"], [
    ["牛頓法（Newton）", "<strong>2</strong>（二次）— 前提係 <span class='sym'>x<sub>0</sub></span> 夠近 <span class='sym'>x<sup>*</sup></span>"],
    ["假位置法（False Position）", "<strong>1.618</strong>"],
    ["平分法（Bisection）", "1（線性），比值 ½"],
], aligns=["l", "l"]) + r"""

<div class="rule">答題流程 — 睇一條線搜索題（Procedure for a Line Search Question）</div>

""" + steps([
    ("第一步：計 L₀（Initial Interval）",
     "<span class=\"sym\">L<sub>0</sub> = b − a</span>。呢個係之後所有計算嘅基礎。"),
    ("第二步：如果要求，就由容差求 N",
     "黃金分割：<span class=\"sym\">N ≥ log(ε/L<sub>0</sub>)/log(τ) + 1</span>。<br>"
     "斐波那契：揀 <span class=\"sym\">N</span> 使 <span class=\"sym\">L<sub>0</sub>/F<sub>N</sub> ≤ 2ε</span>。"),
    ("第三步：砌表逐次迭代（Iteration Table）",
     "表格欄位：<span class=\"sym\">k</span>、<span class=\"sym\">a<sub>k−1</sub></span>、"
     "兩個求值點、<span class=\"sym\">b<sub>k−1</sub></span>、<span class=\"sym\">L<sub>k</sub>/2</span>、"
     "同埋函數值。砌一張表好過寫散數。"),
    ("第四步：寫淘汰結論（Elimination Rule）",
     "每次都寫明保留邊個區間（例如“f(x₁) < f(x₂) ⇒ keep [a, x₂]”）。"),
    ("第五步：報答案（Final Answer）",
     "最終區間、假設極小點（中點）、最大誤差。三樣都要寫。"),
]) + r"""

<div class="rule">一頁總結 — 考前淨係記呢啲就得（One-page Summary）</div>

""" + kcards([
    ("① 先計 L₀", "<strong>L₀ = b − a</strong>。所有後續計算嘅地基，唔計就全錯。", ""),
    ("② 淘汰法只有三種情況（Elimination）", "f(x₁) &lt; f(x₂) → 留 [a, x₂]；f(x₁) &gt; f(x₂) → 留 [x₁, b]；相等 → 兩邊都留（罕見）。", "copper"),
    ("③ 每次迭代只需一次求值（One Evaluation per Iteration）", "斐波那契同黃金分割都係。答案要寫明重用咗上一個點。", "copper"),
    ("④ 斐波那契要 N（Fibonacci Search）", "L<sub>N</sub> = L₀/F<sub>N</sub>。F₀ = F₁ = 1，之後加前兩個。", "copper"),
    ("⑤ 黃金分割唔使 N（Golden Ratio）", "τ = 0.618，L<sub>k</sub> = τL<sub>k−1</sub>。用 τ 唔用 0.618034 答案都啱。", "copper"),
    ("⑥ 二分要加 δ/2（Dichotomous）", "兩個求值點喺中點<em>左右各 δ/2</em>，唔係各 δ。", "copper"),
    ("⑦ 報答案要三樣（Final Answer）", "最終區間、假設極小點 x* = ½(a+b)、最大誤差 E = ½(b−a)。", "copper"),
    ("⑧ 收斂階（Rate of Convergence）", "牛頓法 2（二次）、假位置法 1.618、平分法 1。", "copper"),
]) + r"""

<div class="rule">呢一章點樣出現喺考試</div>

""" + table("", ["試卷", "題目", "要求嘅方法"], [
    ["<strong>2526 終期</strong>", "第 3(b) 題 · 10 分", "斐波那契搜索（Fibonacci Search），4 次求值，δ = 0.01，第四個點放喺中點加 δ"],
    ["2526 終期", "第 4(c)(i) 題 · 4 分", "求黃金分割搜索需要幾多 N，令 <span class='sym'>L<sub>N</sub> ≤ 0.1</span>"],
    ["2526 終期", "第 4(c)(ii) 題 · 7 分", "喺搜索線上做一次黃金分割搜索迭代"],
    ["2122 終期", "第 2(b) 題 · 10 分", "二分搜索（Dichotomous Search），N = 4，δ = 0.02"],
    ["2122 終期", "第 3(c) 題 · 6 分", "斐波那契搜索第一次迭代，N = 4"],
    ["1718 終期", "第 2(b) 題 · 11 分", "二分搜索；證明某個容差永遠達唔到"],
    ["1718 終期", "第 3(b) 題 · 17 分", "斐波那契搜索，N = 4，兩次迭代"],
    ["作業 3", "第 2–8 題", "六種方法全部用喺同一個函數 <span class='sym'>f(x) = e<sup>cos x</sup></span>"],
], aligns=["l", "l", "l"]) + r"""

<div class="note note--exam">
  <p class="note__label">最後提醒</p>
  <p style="margin:0">
    線搜索嗰啲題目之所以年年考，係因為佢哋<strong>純靠砌表</strong>，
    唔使識任何新概念。只要你手上有正確嘅公式，同埋肯花時間逐格砌，
    呢幾十分係最穩陣嘅。唔好因為“感覺好難”而跳過。
  </p>
</div>

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/lec-ch04.pdf", "第 3 章 §3.2 — 一維無約束（講義，70 頁）", "六種方法連原型例子"),
    ("assets/pdf/tut-04.pdf", "教程 4", "線搜索練習"),
    ("assets/pdf/tut-04-solutions.pdf", "教程 4 — 完整解答", ""),
    ("assets/pdf/hw-3.pdf", "作業 3", "第 2–8 題將六種方法用喺同一個函數"),
    ("assets/pdf/hw-3-solutions.pdf", "作業 3 — 官方解答", ""),
]) + r"""

<div class="note note--key">
  <p class="note__label">下一步</p>
  <p style="margin:0">
    <a href="ch5-nlp-nd.html"><strong>第 3 章 §3.3 — 多維無約束最優化</strong></a>：
    最陡下降法、牛頓法，同埋線搜索點樣嵌入落去。
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "ch4-nlp-1d.html"
    out.write_text(page(
        slug="ch4-nlp-1d.html",
        title="一維無約束最優化",
        crumb="<b>第 3 章 §3.2</b> · 非線性規劃 — 一維線搜索",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
