# -*- coding: utf-8 -*-
"""dpmk.html — 第一章 worked example 4.4：隨機型資源分配（牛奶）。"""

EX44 = r"""
<div class="subhead"><span class="subhead__n">1.4</span><h2>手算例子：牛奶分配（隨機型 DP）</h2></div>

<p>
  呢個係講義 Example 4.4。超市連鎖有 <span class="sym">n = 3</span> 間分店，
  開初有 <span class="sym">y<sub>1</sub> = 6</span> 升牛奶要分。
  每間分店嘅需求係隨機變數 <span class="sym">D<sub>j</sub></span>，
  賣出每升收 <span class="sym">g = $2</span>，
  賣唔晒嘅殘值 <span class="sym">s = $0.5</span> 每升。
  目標係最大化<strong>總期望收益</strong>。
</p>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>需求概率分佈 <span class="sym">p<sub>j</sub>(d<sub>j</sub>) = P(D<sub>j</sub> = d<sub>j</sub>)</span></caption>
  <thead><tr><th>分店 j</th><th class="num">d = 1</th>
    <th class="num">d = 2</th><th class="num">d = 3</th></tr></thead>
  <tbody>
    <tr><td>1</td><td class="num">0.6</td><td class="num">0</td><td class="num">0.4</td></tr>
    <tr><td>2</td><td class="num">0.5</td><td class="num">0.1</td><td class="num">0.4</td></tr>
    <tr><td>3</td><td class="num">0.4</td><td class="num">0.3</td><td class="num">0.3</td></tr>
  </tbody>
</table></div>

<div class="note note--key">
  <p class="note__label">隨機型 DP 嘅建模表</p>
  <div class="tbl-wrap"><table>
    <thead><tr><th>要素</th><th>呢條題嘅具體內容</th></tr></thead>
    <tbody>
      <tr><td><strong>階段</strong></td><td>第 <span class="sym">j</span> 間分店，
        <span class="sym">j = 1, 2, 3</span></td></tr>
      <tr><td><strong>狀態</strong></td>
        <td><span class="sym">y<sub>j</sub></span> = 派第 <span class="sym">j</span> 間分店之前，
          仲有幾多牛奶</td></tr>
      <tr><td><strong>決策</strong></td>
        <td><span class="sym">x<sub>j</sub></span> = 派幾多升去第 <span class="sym">j</span> 間分店</td></tr>
      <tr><td><strong>轉移方程</strong></td>
        <td><span class="sym">y<sub>j+1</sub> = y<sub>j</sub> − x<sub>j</sub></span>
          （呢題每升都係 1 單位，所以冇 <span class="sym">w<sub>j</sub></span>）</td></tr>
      <tr><td><strong>收益函數</strong></td>
        <td><span class="sym">r<sub>j</sub>(x<sub>j</sub>)</span> = 派
          <span class="sym">x<sub>j</sub></span> 升去分店 <span class="sym">j</span> 嘅期望收益</td></tr>
      <tr><td><strong>邊界條件</strong></td>
        <td><span class="sym">f*<sub>4</sub>(y<sub>4</sub>) = 0</span>；
          <span class="sym">x*<sub>3</sub>(y<sub>3</sub>) = y<sub>3</sub></span></td></tr>
      <tr><td><strong>目標</strong></td><td><span class="sym">f*<sub>1</sub>(6)</span></td></tr>
    </tbody>
  </table></div>
</div>

<h3>第一步：計期望收益 <span class="sym">r<sub>j</sub>(x<sub>j</sub>)</span></h3>

<p>
  派 <span class="sym">x</span> 升去分店 <span class="sym">j</span>：
  需求係 <span class="sym">d</span> 就賣到 <span class="sym">min(x, d)</span> 升，
  多出嚟 <span class="sym">max(x − d, 0)</span> 升拎殘值。
  所以
</p>

<div class="eq">
  <p class="sym">r<sub>j</sub>(x) = Σ<sub>d</sub> p<sub>j</sub>(d) ·
  [ g · min(x, d) + s · max(x − d, 0) ]</p>
</div>

<p class="dpmk-note">
  手算示範：<span class="sym">r<sub>1</sub>(2)</span>：
  <span class="sym">d = 1</span>（概率 0.6）→ 賣 1 升、殘 1 升，
  收入 <span class="sym">2 × 1 + 0.5 × 1 = 2.5</span>；
  <span class="sym">d = 3</span>（概率 0.4）→ 賣 2 升，冇殘，
  收入 <span class="sym">2 × 2 = 4</span>。
  所以 <span class="sym">r<sub>1</sub>(2) = 0.6 × 2.5 + 0.4 × 4 = 1.5 + 1.6 = 3.1</span>。
</p>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>期望收益表 <span class="sym">r<sub>j</sub>(x<sub>j</sub>)</span></caption>
  <thead><tr><th>j \ x<sub>j</sub></th><th class="num">0</th><th class="num">1</th>
    <th class="num">2</th><th class="num">3</th></tr></thead>
  <tbody>
    <tr><td>1</td><td class="num">0.00</td><td class="num">2.00</td>
      <td class="num">3.10</td><td class="num">4.20</td></tr>
    <tr><td>2</td><td class="num">0.00</td><td class="num">2.00</td>
      <td class="num">3.25</td><td class="num">4.35</td></tr>
    <tr><td>3</td><td class="num">0.00</td><td class="num">2.00</td>
      <td class="num">3.40</td><td class="num">4.35</td></tr>
  </tbody>
</table></div>

<h3>Stage 3</h3>

<p>
  最後一間分店，剩低幾多就派幾多（<span class="sym">x*<sub>3</sub>(y<sub>3</sub>) = y<sub>3</sub></span>），
  所以 <span class="sym">f*<sub>3</sub>(y<sub>3</sub>) = r<sub>3</sub>(y<sub>3</sub>)</span>。
</p>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>Stage 3</caption>
  <thead><tr><th class="num">y<sub>3</sub></th><th class="num">x*<sub>3</sub></th>
    <th class="num">f*<sub>3</sub></th></tr></thead>
  <tbody>
    <tr><td class="num">0</td><td class="num">0</td><td class="num">0.00</td></tr>
    <tr><td class="num">1</td><td class="num">1</td><td class="num">2.00</td></tr>
    <tr><td class="num">2</td><td class="num">2</td><td class="num">3.40</td></tr>
    <tr><td class="num">3</td><td class="num">3</td><td class="num">4.35</td></tr>
  </tbody>
</table></div>

<h3>Stage 2</h3>

<p>
  <strong>關鍵分別</strong>：隨機型 DP 嘅收益函數 <span class="sym">r<sub>j</sub>(x<sub>j</sub>)</span>
  <em>已經係期望值</em>（因為需求隨機），所以遞推式<strong>唔使再乘概率</strong>，
  直接加就得。確定型同隨機型嘅遞推式唯一分別就係呢度。
</p>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--wide">
  <caption>Stage 2：<span class="sym">f<sub>2</sub>(y<sub>2</sub>, x<sub>2</sub>)</span>
    同 <span class="sym">f*<sub>2</sub>(y<sub>2</sub>)</span></caption>
  <thead><tr>
    <th class="num">y<sub>2</sub></th>
    <th class="num">x<sub>2</sub> = 0</th>
    <th class="num">x<sub>2</sub> = 1</th>
    <th class="num">x<sub>2</sub> = 2</th>
    <th class="num">x<sub>2</sub> = 3</th>
    <th class="num">f*<sub>2</sub></th>
    <th class="num">x*<sub>2</sub></th>
  </tr></thead>
  <tbody>
    <tr><td class="num">0</td>
      <td class="num">0.00</td><td class="num">–</td><td class="num">–</td><td class="num">–</td>
      <td class="num is-key">0.00</td><td class="num">0</td></tr>
    <tr><td class="num">1</td>
      <td class="num">2.00</td><td class="num">2.00</td><td class="num">–</td><td class="num">–</td>
      <td class="num is-key">2.00</td><td class="num">0 或 1</td></tr>
    <tr><td class="num">2</td>
      <td class="num">3.40</td><td class="num">4.00</td><td class="num">3.25</td><td class="num">–</td>
      <td class="num is-key">4.00</td><td class="num">1</td></tr>
    <tr><td class="num">3</td>
      <td class="num">4.35</td><td class="num">5.40</td><td class="num">5.25</td><td class="num">4.35</td>
      <td class="num is-key">5.40</td><td class="num">1</td></tr>
    <tr><td class="num">4</td>
      <td class="num">–</td><td class="num">6.35</td><td class="num">6.65</td><td class="num">6.35</td>
      <td class="num is-key">6.65</td><td class="num">2</td></tr>
    <tr><td class="num">5</td>
      <td class="num">–</td><td class="num">–</td><td class="num">7.60</td><td class="num">7.75</td>
      <td class="num is-key">7.75</td><td class="num">3</td></tr>
    <tr><td class="num">6</td>
      <td class="num">–</td><td class="num">–</td><td class="num">–</td><td class="num">8.70</td>
      <td class="num is-key">8.70</td><td class="num">3</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  逐格計數過程（<span class="sym">y<sub>2</sub> = 3</span> 嗰行做示範）：
  <span class="sym">x<sub>2</sub> = 0</span> →
  <span class="sym">r<sub>2</sub>(0) + f*<sub>3</sub>(3) = 0 + 4.35 = 4.35</span>；
  <span class="sym">x<sub>2</sub> = 1</span> →
  <span class="sym">r<sub>2</sub>(1) + f*<sub>3</sub>(2) = 2.00 + 3.40 = 5.40</span>；
  <span class="sym">x<sub>2</sub> = 2</span> →
  <span class="sym">r<sub>2</sub>(2) + f*<sub>3</sub>(1) = 3.25 + 2.00 = 5.25</span>；
  <span class="sym">x<sub>2</sub> = 3</span> →
  <span class="sym">r<sub>2</sub>(3) + f*<sub>3</sub>(0) = 4.35 + 0 = 4.35</span>。
  最大係 <strong>5.40</strong>，喺 <span class="sym">x<sub>2</sub> = 1</span> 攞到。
</p>

<h3>Stage 1</h3>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>Stage 1：<span class="sym">y<sub>1</sub> = 6</span></caption>
  <thead><tr><th class="num">x<sub>1</sub></th><th>計數</th>
    <th class="num">值</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td>
      <td><span class="sym">r<sub>1</sub>(0) + f*<sub>2</sub>(6) = 0.00 + 8.70</span></td>
      <td class="num">8.70</td></tr>
    <tr><td class="num">1</td>
      <td><span class="sym">r<sub>1</sub>(1) + f*<sub>2</sub>(5) = 2.00 + 7.75</span></td>
      <td class="num">9.75</td></tr>
    <tr><td class="num">2</td>
      <td><span class="sym">r<sub>1</sub>(2) + f*<sub>2</sub>(4) = 3.10 + 6.65</span></td>
      <td class="num">9.75</td></tr>
    <tr><td class="num">3</td>
      <td><span class="sym">r<sub>1</sub>(3) + f*<sub>2</sub>(3) = 4.20 + 5.40</span></td>
      <td class="num">9.60</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  最大值 <strong>9.75</strong>，<span class="sym">x<sub>1</sub> = 1</span> 同
  <span class="sym">x<sub>1</sub> = 2</span> 都攞到（並列）。
  講義表列 <span class="sym">x*<sub>1</sub> = 1 或 2</span>。
  回溯用 <span class="sym">x<sub>1</sub> = 1</span> 嗰條：
  <span class="sym">y<sub>2</sub> = 6 − 1 = 5</span>，
  <span class="sym">x<sub>2</sub>(5) = 3</span>，
  <span class="sym">y<sub>3</sub> = 5 − 3 = 2</span>，
  <span class="sym">x<sub>3</sub>(2) = 2</span>，
  <span class="sym">y<sub>4</sub> = 2 − 2 = 0</span>。
</p>

<div class="ans">
  <p class="ans__lbl">答案</p>
  <div class="ans__body">
    <p><strong>最大總期望收益 = f*<sub>1</sub>(6) = 9.75</strong></p>
    <p>最優分配之一：<span class="sym">(x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>) = (1, 3, 2)</span>
      （另一個並列解：<span class="sym">(2, 2, 2)</span>）。</p>
    <p class="dpmk-small">回溯路徑：
      (1, 6, 1, 5), (2, 5, 3, 2), (3, 2, 2, 0)</p>
  </div>
</div>

<div class="trap">
  <p class="trap__lbl">易錯點：確定型 vs 隨機型嘅遞推式</p>
  <p style="margin:0">
    確定型：<span class="sym">f<sub>j</sub> = r<sub>j</sub>(x<sub>j</sub>) + f*<sub>j+1</sub></span>，
    <span class="sym">r<sub>j</sub></span> 係<strong>確定</strong>金額。<br>
    隨機型：<span class="sym">f<sub>j</sub> = r<sub>j</sub>(x<sub>j</sub>) + f*<sub>j+1</sub></span>，
    但 <span class="sym">r<sub>j</sub></span> 已經係<strong>期望</strong>收益
    （機率已經喺計 <span class="sym">r<sub>j</sub></span> 時加埋）。<br>
    如果你喺 Stage 2 再乘多次概率，就<strong>重複計算</strong>咗。
    只有當 <span class="sym">r<sub>j</sub></span> 係逐個需求值嘅原始收入
    （未取期望）嗰陣，先需要喺遞推式入面寫
    <span class="sym">Σ<sub>d</sub> p<sub>j</sub>(d) · f*<sub>j+1</sub></span>。
  </p>
</div>
"""
