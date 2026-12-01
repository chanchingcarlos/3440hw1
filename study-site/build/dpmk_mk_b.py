# -*- coding: utf-8 -*-
"""dpmk.html — 第二章：穩態分佈、首次到達、吸收鏈。"""

MK_STEADY = r"""
<div class="subhead"><span class="subhead__n">2.4</span><h2>穩態分佈（Steady-state Distribution）</h2></div>

<p>
  {{t:steady_state_distribution}} 係長期落去每個狀態嘅概率。
  佢由<strong>穩態方程</strong>解出：
</p>

<div class="eq">
  <span class="eq__lbl">穩態方程</span>
  <p class="sym">π = πP&nbsp;&nbsp;（向量式）</p>
  <p class="sym">π<sub>i</sub> = Σ<sub>j</sub> π<sub>j</sub> p<sub>ji</sub>,
  &nbsp; i = 0, 1, …, M&nbsp;&nbsp;（逐個狀態寫）</p>
  <p class="sym">Σ<sub>i</sub> π<sub>i</sub> = 1&nbsp;&nbsp;（歸一化）</p>
</div>

<div class="trap">
  <p class="trap__lbl">易錯點：M + 2 條方程，M + 1 個未知數</p>
  <p style="margin:0">
    有 <span class="sym">M + 1</span> 個狀態，就有 <span class="sym">M + 1</span> 條
    穩態方程，再加多一條 <span class="sym">Σπ = 1</span>，
    總共 <span class="sym">M + 2</span> 條，但未知數得 <span class="sym">M + 1</span> 個。
    <strong>所以有條係多餘嘅</strong> —— 通常會由“
    <span class="sym">π = πP</span> 逐個狀態寫出嗰啲”抽走一條，
    改用 <span class="sym">Σπ = 1</span> 補。寫嘅時候記得講明
    <strong>你刪走咗邊條</strong>，否則會被指漏寫。
  </p>
</div>

<h3>手算：天氣問題（Example 5.18）</h3>

<p>逐個狀態寫穩態方程：</p>

<div class="eq">
  <p class="sym">π<sub>0</sub> = π<sub>0</sub>p<sub>00</sub> + π<sub>1</sub>p<sub>10</sub>
  = 0.8π<sub>0</sub> + 0.6π<sub>1</sub>
  ⟹ 0.2π<sub>0</sub> = 0.6π<sub>1</sub></p>
  <p class="sym">π<sub>1</sub> = π<sub>0</sub>p<sub>01</sub> + π<sub>1</sub>p<sub>11</sub>
  = 0.2π<sub>0</sub> + 0.4π<sub>1</sub>
  ⟹ 0.6π<sub>1</sub> = 0.2π<sub>0</sub></p>
  <p class="sym">π<sub>0</sub> + π<sub>1</sub> = 1</p>
</div>

<p class="dpmk-note">
  頭兩條其實<strong>係同一條</strong>（只不過寫法相反），
  所以刪走第二條，用第一條加歸一化：
  <span class="sym">0.2π<sub>0</sub> = 0.6π<sub>1</sub> ⟹
  π<sub>1</sub> = π<sub>0</sub>/3</span>。
  代入 <span class="sym">π<sub>0</sub> + π<sub>0</sub>/3 = 1 ⟹
  (4/3)π<sub>0</sub> = 1 ⟹ π<sub>0</sub> = 0.75</span>，
  <span class="sym">π<sub>1</sub> = 0.25</span>。
</p>

<div class="ans">
  <p class="ans__lbl">答案</p>
  <div class="ans__body">
    <p><strong>π = (0.75, 0.25)<sup>T</sup></strong></p>
    <p>即係長期落去，<strong>每四日就有一日落雨</strong>。</p>
    <p class="dpmk-small">驗算：πP = (0.75×0.8 + 0.25×0.6,
      0.75×0.2 + 0.25×0.4) = (0.6 + 0.15, 0.15 + 0.10) = (0.75, 0.25)，吻合。</p>
  </div>
</div>

<div class="note note--key">
  <p class="note__label">交叉驗證：同 Pⁿ 對數</p>
  <p style="margin:0">
    講義 Example 5.16 計出 <span class="sym">P<sup>(5)</sup></span> 兩行都係
    <span class="sym">(0.750, 0.250)</span>。<strong>穩態分佈就係 Pⁿ 嘅極限</strong> ——
    如果你計出嘅 π 同 P<sup>(n)</sup> 對唔上，就一定係其中一邊錯咗。
    呢個係最好嘅自我檢查方法。
  </p>
</div>
"""

MK_PASSAGE = r"""
<div class="subhead"><span class="subhead__n">2.5</span><h2>首次到達時間同返回時間</h2></div>

<p>
  {{t:first_passage}}：由狀態 <span class="sym">i</span> 出發，
  <strong>第一次</strong>到達狀態 <span class="sym">j</span> 所做嘅轉移次數。
  當 <span class="sym">i = j</span> 嗰陣就叫<strong>返回時間</strong>（recurrence time）。
</p>

<div class="note note--key">
  <p class="note__label">期望返回時間（定理 5.4）</p>
  <p style="margin:0">
    對不可約而且非週期嘅有限鏈：
    <span class="sym">μ<sub>ii</sub> = 1 / π<sub>i</sub></span>。
    換句話講：<strong>長期落去，每 <span class="sym">1/π<sub>i</sub></span> 次轉移
    就會返到狀態 <span class="sym">i</span> 一次</strong>。
  </p>
</div>

<h3>手算：天氣問題</h3>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>期望返回時間與期望首次到達時間</caption>
  <thead><tr><th>量</th><th>算式</th><th class="num">值</th></tr></thead>
  <tbody>
    <tr><td><span class="sym">μ<sub>11</sub></span>（由 1 返 1）</td>
      <td><span class="sym">1 / π<sub>1</sub> = 1 / 0.25</span></td>
      <td class="num is-key">4</td></tr>
    <tr><td><span class="sym">μ<sub>00</sub></span>（由 0 返 0）</td>
      <td><span class="sym">1 / π<sub>0</sub> = 1 / 0.75</span></td>
      <td class="num is-key">4/3</td></tr>
    <tr><td><span class="sym">μ<sub>01</sub></span>（由 0 到 1 首次）</td>
      <td><span class="sym">μ<sub>01</sub> = 1 + 0.8μ<sub>01</sub></span></td>
      <td class="num is-key">5</td></tr>
    <tr><td><span class="sym">μ<sub>10</sub></span>（由 1 到 0 首次）</td>
      <td><span class="sym">μ<sub>10</sub> = 1 + 0.4μ<sub>10</sub></span></td>
      <td class="num is-key">5/3</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  首次到達時間用<strong>期望首次到達方程</strong>（定理 5.6）：
  <span class="sym">μ<sub>ij</sub> = 1 + Σ<sub>k≠j</sub> p<sub>ik</sub> μ<sub>kj</sub></span>。
  <br>
  <span class="sym">μ<sub>01</sub></span>：由乾日（0）出發，
  有 <strong>0.8</strong> 概率又係乾日（要重新計），
  有 <strong>0.2</strong> 概率落雨（到達咗，唔再計）。
  所以 <span class="sym">μ<sub>01</sub> = 1 + 0.8μ<sub>01</sub></span>，
  <span class="sym">0.2μ<sub>01</sub> = 1 ⟹ μ<sub>01</sub> = 5</span>。
  <br>
  <span class="sym">μ<sub>10</sub></span>：由雨天（1）出發，
  有 <strong>0.6</strong> 概率乾（到達咗），
  有 <strong>0.4</strong> 概率又落雨（重新計）。
  所以 <span class="sym">μ<sub>10</sub> = 1 + 0.4μ<sub>10</sub></span>，
  <span class="sym">0.6μ<sub>10</sub> = 1 ⟹ μ<sub>10</sub> = 5/3</span>。
</p>

<div class="trap">
  <p class="trap__lbl">易錯點：首次到達 vs 返回，唔好撈亂</p>
  <ul style="margin:0">
    <li><strong>首次到達 <span class="sym">i → j</span>（<span class="sym">i ≠ j</span>）</strong>：
      方程入面 <span class="sym">k = j</span> 嗰項<strong>唔出現</strong>，
      因為到咗 <span class="sym">j</span> 就停。</li>
    <li><strong>返回 <span class="sym">i → i</span></strong>：
      就要小心定義（例如 <span class="sym">μ<sub>11</sub></span> 係
      <strong>再返到狀態 1</strong>，唔係“由 1 離開再返”；
      離開咗又返嚟嘅機率係 <span class="sym">p<sub>11</sub></span> 嗰條路徑）。</li>
    <li>用 <span class="sym">μ<sub>ii</sub> = 1/π<sub>i</sub></span> 之前，
      要確認條鏈係<strong>不可約而且非週期</strong>。</li>
  </ul>
</div>
"""

MK_ABSORB = r"""
<div class="subhead"><span class="subhead__n">2.6</span><h2>吸收鏈（Absorbing Chain）</h2></div>

<p>
  如果一條鏈有啲狀態係<strong>吸收</strong>狀態
  （<span class="sym">p<sub>ii</sub> = 1</span>，入咗去就唔會再離開），
  其它狀態係暫留狀態，整條鏈就叫吸收鏈。
  典型例子：賭博到有人破產、零件用到壞、信用評級跌到最差級。
</p>

<p>
  講義的做法：<strong>重新排列狀態順序</strong>，令暫留狀態排前、吸收狀態排後，
  然後將矩陣分塊：
</p>

<div class="eq">
  <p class="sym">P = [ N&nbsp; A ; 0&nbsp; I ]</p>
  <p class="sym">N = 暫留狀態之間嘅轉移機率（|N| × |N|）</p>
  <p class="sym">A = 暫留狀態轉去吸收狀態嘅機率（|N| × 吸收狀態數）</p>
</div>

<div class="note note--key">
  <p class="note__label">定理 5.8：吸收鏈三條公式</p>
  <div class="tbl-wrap"><table>
    <thead><tr><th>想求</th><th>公式</th></tr></thead>
    <tbody>
      <tr><td>由 <span class="sym">i</span> 出發、吸收前喺狀態 <span class="sym">j</span>
        度嘅期望時間</td>
        <td><span class="sym">(I − N)<sup>−1</sup></span> 嘅第 <span class="sym">(i, j)</span> 格</td></tr>
      <tr><td>期望吸收時間</td>
        <td><span class="sym">(I − N)<sup>−1</sup>1</span>
          （<span class="sym">1</span> 係全 1 嘅列向量）</td></tr>
      <tr><td>吸收概率</td>
        <td><span class="sym">(I − N)<sup>−1</sup>A</span></td></tr>
    </tbody>
  </table></div>
</div>

<h3>手算例子：信用評級問題（Example 5.29）</h3>

<p>
  狀態 <span class="sym">0</span> 同 <span class="sym">3</span> 係吸收狀態
  （<span class="sym">p<sub>00</sub> = p<sub>33</sub> = 1</span>），
  <span class="sym">1</span> 同 <span class="sym">2</span> 係暫留狀態。
</p>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--matrix">
  <caption>重新排列之後嘅轉移矩陣 <span class="sym">P*</span></caption>
  <thead><tr><th>狀態</th><th class="num">1</th><th class="num">2</th>
    <th class="num">0</th><th class="num">3</th></tr></thead>
  <tbody>
    <tr><td class="num">1</td><td class="num">0.2</td><td class="num">0.1</td>
      <td class="num">0.7</td><td class="num">0</td></tr>
    <tr><td class="num">2</td><td class="num">0.1</td><td class="num">0.2</td>
      <td class="num">0.5</td><td class="num">0.2</td></tr>
    <tr><td class="num">0</td><td class="num">0</td><td class="num">0</td>
      <td class="num">1</td><td class="num">0</td></tr>
    <tr><td class="num">3</td><td class="num">0</td><td class="num">0</td>
      <td class="num">0</td><td class="num">1</td></tr>
  </tbody>
</table></div>

<div class="eq">
  <p class="sym">N = [0.2 0.1 ; 0.1 0.2]&nbsp;&nbsp;&nbsp;
  A = [0.7 0 ; 0.5 0.2]</p>
  <p class="sym">I − N = [0.8 −0.1 ; −0.1 0.8]</p>
  <p class="sym">(I − N)<sup>−1</sup> = [80/63 10/63 ; 10/63 80/63]</p>
</div>

<p class="dpmk-note">
  自己計一次：<span class="sym">(I − N)<sup>−1</sup></span> 嘅
  <span class="sym">(1,1)</span> 格 =
  <span class="sym">0.8 / (0.8 × 0.8 − 0.01) = 0.8 / 0.63 = 80/63</span>；
  <span class="sym">(1,2)</span> 格 =
  <span class="sym">0.1 / 0.63 = 10/63</span>（對角線外嘅位置，
  分母同樣係 0.63，但分子冇負號）。
</p>

<h3>期望吸收時間</h3>

<div class="eq">
  <p class="sym">(I − N)<sup>−1</sup>1 =
  [80/63 + 10/63 ; 10/63 + 80/63] =
  [90/63 ; 90/63] = [10/7 ; 10/7]</p>
</div>

<div class="ans">
  <p class="ans__lbl">答案</p>
  <div class="ans__body">
    <p><strong>由狀態 1 或狀態 2 出發，期望都係 10/7 個單位時間被吸收</strong>
      （約 1.43）。</p>
    <p>順帶一提：<span class="sym">(I − N)<sup>−1</sup></span> 嘅對角線
      90/63 ≈ 1.43 就係吸收之前喺狀態 1 嘅期望時間。</p>
  </div>
</div>

<h3>吸收概率</h3>

<div class="eq">
  <p class="sym">(I − N)<sup>−1</sup>A =
  [80/63 10/63 ; 10/63 80/63] · [0.7 0 ; 0.5 0.2]</p>
  <p class="sym">= [ (80×0.7 + 10×0.5)/63&nbsp;&nbsp; (80×0 + 10×0.2)/63 ;
  (10×0.7 + 80×0.5)/63&nbsp;&nbsp; (10×0 + 80×0.2)/63 ]</p>
  <p class="sym">= [ 61/63&nbsp;&nbsp;2/63 ; 47/63&nbsp;&nbsp;16/63 ]</p>
</div>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>吸收概率（行 = 出發狀態，列 = 吸收到邊個狀態）</caption>
  <thead><tr><th>狀態</th><th class="num">吸收入 0</th>
    <th class="num">吸收入 3</th></tr></thead>
  <tbody>
    <tr><td class="num">1</td><td class="num is-key">61/63 ≈ 0.968</td>
      <td class="num">2/63 ≈ 0.032</td></tr>
    <tr><td class="num">2</td><td class="num is-key">47/63 ≈ 0.746</td>
      <td class="num">16/63 ≈ 0.254</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  解讀：由狀態 1 出發，有 <strong>96.8%</strong> 概率跌到最差評級 0，
  只有 3.2% 概率升到評級 3；由狀態 2 出發，跌級概率 74.6%，
  升級概率 25.4%。
</p>

<div class="trap">
  <p class="trap__lbl">易錯點：吸收鏈三件事</p>
  <ul style="margin:0">
    <li><strong>一定要重新排列狀態順序</strong>，將吸收狀態排埋一齊（最後），
      否則 <span class="sym">P</span> 唔會變成
      <span class="sym">[N A; 0 I]</span> 嘅分塊形式。</li>
    <li><strong><span class="sym">N</span> 只包含暫留狀態</strong> ——
      吸收狀態嗰啲數字唔入 <span class="sym">N</span>，但入 <span class="sym">A</span>。</li>
    <li><strong>期望吸收時間用 <span class="sym">(I − N)<sup>−1</sup>1</span>，
      唔係 <span class="sym">(I − N)<sup>−1</sup></span> 某一行</strong>；
      前者係所有吸收狀態加埋嘅總時間。</li>
  </ul>
</div>
"""
