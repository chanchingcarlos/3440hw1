# -*- coding: utf-8 -*-
"""dpmk.html — 第一章 worked example 4.3：貨物分配（確定型 DP）。"""

EX43 = r"""
<div class="subhead"><span class="subhead__n">1.3</span><h2>手算例子：貨物分配（確定型 DP）</h2></div>

<p>
  呢個係講義 Example 4.3。一間公司有 5 單位貨運容量，可以裝三種貨：
</p>

<div class="eq">
  <span class="eq__lbl">例 4.3 · 原始模型</span>
  <p class="sym">max&nbsp; 65x<sub>1</sub> + 30x<sub>2</sub> + 80x<sub>3</sub></p>
  <p class="sym">s.t.&nbsp; 2x<sub>1</sub> + x<sub>2</sub> + 3x<sub>3</sub> ≤ 5</p>
  <p class="sym">x<sub>j</sub> ≥ 0,&nbsp; x<sub>j</sub> integers,&nbsp; j = 1, 2, 3</p>
</div>

<p>
  記 <span class="sym">v<sub>j</sub></span> = 第 <span class="sym">j</span> 種貨每單位嘅收益
  （<span class="sym">v = (65, 30, 80)</span>），
  <span class="sym">w<sub>j</sub></span> = 每單位佔用嘅容量
  （<span class="sym">w = (2, 1, 3)</span>），
  <span class="sym">Y = 5</span> = 總容量。
</p>

<div class="note note--key">
  <p class="note__label">建模表：決策 → 狀態 → 轉移 → 收益</p>
  <div class="tbl-wrap"><table>
    <thead><tr>
      <th>要素</th><th>呢條題嘅具體內容</th>
    </tr></thead>
    <tbody>
      <tr><td><strong>階段</strong> Stage</td>
        <td>第 <span class="sym">j</span> 種貨，<span class="sym">j = 1, 2, 3</span></td></tr>
      <tr><td><strong>狀態</strong> State</td>
        <td><span class="sym">y<sub>j</sub></span> = 派第 <span class="sym">j</span> 種貨之前，
          仲有幾多容量未用（整數，0 ≤ <span class="sym">y<sub>j</sub></span> ≤ 5）</td></tr>
      <tr><td><strong>決策</strong> Decision</td>
        <td><span class="sym">x<sub>j</sub></span> = 派幾多單位第 <span class="sym">j</span> 種貨，
          <span class="sym">0 ≤ x<sub>j</sub> ≤ ⌊y<sub>j</sub>/w<sub>j</sub>⌋</span></td></tr>
      <tr><td><strong>轉移方程</strong> Transition</td>
        <td><span class="sym">y<sub>j+1</sub> = y<sub>j</sub> − w<sub>j</sub>x<sub>j</sub></span></td></tr>
      <tr><td><strong>收益函數</strong> Return</td>
        <td><span class="sym">r<sub>j</sub>(x<sub>j</sub>) = v<sub>j</sub>x<sub>j</sub></span></td></tr>
      <tr><td><strong>邊界條件</strong> Boundary</td>
        <td><span class="sym">f*<sub>4</sub>(y<sub>4</sub>) = 0</span>；
          <span class="sym">x*<sub>3</sub>(y<sub>3</sub>) = ⌊y<sub>3</sub>/w<sub>3</sub>⌋</span></td></tr>
      <tr><td><strong>目標</strong> Goal</td>
        <td><span class="sym">f*<sub>1</sub>(Y) = f*<sub>1</sub>(5)</span></td></tr>
    </tbody>
  </table></div>
</div>

<div class="eq">
  <span class="eq__lbl">例 4.3 · 遞推關係</span>
  <p class="sym">f<sub>j</sub>(y<sub>j</sub>, x<sub>j</sub>) =
  v<sub>j</sub>x<sub>j</sub> + f*<sub>j+1</sub>(y<sub>j</sub> − w<sub>j</sub>x<sub>j</sub>)</p>
  <p class="sym">f*<sub>j</sub>(y<sub>j</sub>) = max<sub>x<sub>j</sub></sub>
  f<sub>j</sub>(y<sub>j</sub>, x<sub>j</sub>)&nbsp;&nbsp;（j = 1, 2, 3）</p>
</div>

<h3>Stage 3（最後一種貨）</h3>

<p>
  最後階段冇嘢好計：剩低幾多容量就全部裝第三種貨
  （每單位 80，佔 3 單位容量）。
</p>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>Stage 3：<span class="sym">f*<sub>3</sub>(y<sub>3</sub>)</span></caption>
  <thead><tr><th class="num">y<sub>3</sub></th><th class="num">x*<sub>3</sub></th>
    <th class="num">f*<sub>3</sub>(y<sub>3</sub>)</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td><td class="num">0</td><td class="num">0</td></tr>
    <tr><td class="num">1</td><td class="num">0</td><td class="num">0</td></tr>
    <tr><td class="num">2</td><td class="num">0</td><td class="num">0</td></tr>
    <tr><td class="num">3</td><td class="num">1</td><td class="num">80</td></tr>
    <tr><td class="num">4</td><td class="num">1</td><td class="num">80</td></tr>
    <tr><td class="num">5</td><td class="num">1</td><td class="num">80</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  點計：<span class="sym">y<sub>3</sub> = 3</span> 嗰行，
  <span class="sym">x<sub>3</sub> = ⌊3/3⌋ = 1</span>，
  所以 <span class="sym">f*<sub>3</sub>(3) = 80 × 1 = 80</span>。
  <span class="sym">y<sub>3</sub> = 4</span> 同 <span class="sym">5</span> 都一樣：
  最多只夠 1 單位，多出嚟嘅容量用唔到，所以都係 80。
</p>

<h3>Stage 2</h3>

<p>
  每一格 = <strong>今次收益 ＋ 下一階段嘅最優值</strong>。
  例如 <span class="sym">y<sub>2</sub> = 5</span>、<span class="sym">x<sub>2</sub> = 1</span>：
  今次賺 <span class="sym">30 × 1 = 30</span>，
  剩低 <span class="sym">5 − 1 × 1 = 4</span> 單位容量，
  交落 Stage 3 得 <span class="sym">f*<sub>3</sub>(4) = 80</span>，
  所以 <span class="sym">f<sub>2</sub>(5, 1) = 30 + 80 = 110</span>。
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
    <th class="num">x<sub>2</sub> = 4</th>
    <th class="num">x<sub>2</sub> = 5</th>
    <th class="num">f*<sub>2</sub></th>
    <th class="num">x*<sub>2</sub></th>
  </tr></thead>
  <tbody>
    <tr><td class="num">1</td>
      <td class="num">0</td><td class="num">30</td>
      <td class="num">–</td><td class="num">–</td>
      <td class="num">–</td><td class="num">–</td>
      <td class="num is-key">30</td><td class="num">1</td></tr>
    <tr><td class="num">3</td>
      <td class="num">80</td><td class="num">30</td>
      <td class="num">60</td><td class="num">90</td>
      <td class="num">–</td><td class="num">–</td>
      <td class="num is-key">90</td><td class="num">3</td></tr>
    <tr><td class="num">5</td>
      <td class="num">80</td><td class="num">110</td>
      <td class="num">140</td><td class="num">90</td>
      <td class="num">120</td><td class="num">150</td>
      <td class="num is-key">150</td><td class="num">5</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  逐格寫低計數過程（<span class="sym">y<sub>2</sub> = 5</span> 嗰行做示範）：
</p>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--calc">
  <thead><tr><th class="num">x<sub>2</sub></th><th>計數</th><th class="num">值</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td>
      <td><span class="sym">30 × 0 + f*<sub>3</sub>(5) = 0 + 80</span></td>
      <td class="num">80</td></tr>
    <tr><td class="num">1</td>
      <td><span class="sym">30 × 1 + f*<sub>3</sub>(4) = 30 + 80</span></td>
      <td class="num">110</td></tr>
    <tr><td class="num">2</td>
      <td><span class="sym">30 × 2 + f*<sub>3</sub>(3) = 60 + 80</span></td>
      <td class="num">140</td></tr>
    <tr><td class="num">3</td>
      <td><span class="sym">30 × 3 + f*<sub>3</sub>(2) = 90 + 0</span></td>
      <td class="num">90</td></tr>
    <tr><td class="num">4</td>
      <td><span class="sym">30 × 4 + f*<sub>3</sub>(1) = 120 + 0</span></td>
      <td class="num">120</td></tr>
    <tr><td class="num">5</td>
      <td><span class="sym">30 × 5 + f*<sub>3</sub>(0) = 150 + 0</span></td>
      <td class="num">150</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  <strong>最大值 150</strong>，喺 <span class="sym">x<sub>2</sub> = 5</span> 攞到，
  所以 <span class="sym">x*<sub>2</sub>(5) = 5</span>。
  注意 <span class="sym">y<sub>2</sub> = 3</span> 嗰行最大係 <span class="sym">90</span>
  （<span class="sym">x<sub>2</sub> = 3</span>），比 <span class="sym">y<sub>2</sub> = 5</span> 嘅 150 細 ——
  因為容量唔同，唔可以直接比。
</p>

<h3>Stage 1</h3>

<p>
  <span class="sym">y<sub>1</sub> = 5</span>（即係總容量 Y = 5）：
</p>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>Stage 1：<span class="sym">f<sub>1</sub>(y<sub>1</sub>, x<sub>1</sub>)</span>
    同 <span class="sym">f*<sub>1</sub>(y<sub>1</sub>)</span></caption>
  <thead><tr>
    <th class="num">y<sub>1</sub></th>
    <th class="num">x<sub>1</sub> = 0</th>
    <th class="num">x<sub>1</sub> = 1</th>
    <th class="num">x<sub>1</sub> = 2</th>
    <th class="num">f*<sub>1</sub></th>
    <th class="num">x*<sub>1</sub></th>
  </tr></thead>
  <tbody>
    <tr><td class="num">5</td>
      <td class="num">150</td><td class="num">155</td><td class="num">160</td>
      <td class="num is-key">160</td><td class="num">2</td></tr>
  </tbody>
</table></div>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--calc">
  <thead><tr><th class="num">x<sub>1</sub></th><th>計數</th><th class="num">值</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td>
      <td><span class="sym">65 × 0 + f*<sub>2</sub>(5) = 0 + 150</span></td>
      <td class="num">150</td></tr>
    <tr><td class="num">1</td>
      <td><span class="sym">65 × 1 + f*<sub>2</sub>(3) = 65 + 90</span></td>
      <td class="num">155</td></tr>
    <tr><td class="num">2</td>
      <td><span class="sym">65 × 2 + f*<sub>2</sub>(1) = 130 + 30</span></td>
      <td class="num">160</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  最大值 <strong>160</strong>，喺 <span class="sym">x<sub>1</sub> = 2</span> 攞到。
  順住回溯（backtrack）：Stage 1 用咗 <span class="sym">x<sub>1</sub> = 2</span>，
  剩 <span class="sym">y<sub>2</sub> = 5 − 2 × 2 = 1</span>；
  Stage 2 用咗 <span class="sym">x<sub>2</sub>(1) = 1</span>，
  剩 <span class="sym">y<sub>3</sub> = 1 − 1 × 1 = 0</span>；
  Stage 3 用咗 <span class="sym">x<sub>3</sub>(0) = 0</span>。
</p>

<div class="ans">
  <p class="ans__lbl">答案</p>
  <div class="ans__body">
    <p><strong>最大收益 = f*<sub>1</sub>(Y) = f*<sub>1</sub>(5) = 160</strong></p>
    <p>最優分配：<span class="sym">(x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>) = (2, 1, 0)</span>
      ，容量用 <span class="sym">2×2 + 1×1 + 3×0 = 5</span> 剛好用盡，
      收益 <span class="sym">65×2 + 30×1 + 80×0 = 160</span>。</p>
    <p class="dpmk-small">回溯路徑：
      (j, y*<sub>j</sub>, x*<sub>j</sub>, y*<sub>j+1</sub>) =
      (1, 5, 2, 1), (2, 1, 1, 0), (3, 0, 0, 0)</p>
  </div>
</div>

<div class="trap">
  <p class="trap__lbl">易錯點：Stage 1 點解淨係得三行</p>
  <p style="margin:0">
    因為 <span class="sym">w<sub>1</sub> = 2</span>，
    所以 <span class="sym">x<sub>1</sub></span> 最多得 <span class="sym">⌊5/2⌋ = 2</span>，
    <span class="sym">x<sub>1</sub> = 3</span> 已經超出容量。
    <strong>每個階段嘅決策範圍唔同</strong>，唔可以淨係抄 Stage 2 嘅欄數。
    同一樣，Stage 2 嘅 <span class="sym">y<sub>2</sub></span> 只需要計
    <span class="sym">1, 3, 5</span> 呢幾行（因為
    <span class="sym">y<sub>2</sub> = 5 − 2x<sub>1</sub></span> 只會係 5、3、1），
    唔使砌晒 0 至 5。
  </p>
</div>
"""
