# -*- coding: utf-8 -*-
"""dpmk.html — 第二章：馬爾可夫鏈（概念）。"""

MK_HEAD = r"""
<div class="rule">第二章 — 馬爾可夫鏈（Markov Chains）</div>

<div class="masthead" style="border-bottom:none;padding-bottom:0;margin-bottom:1rem">
  <p class="masthead__eyebrow">2018 舊版 第 5 章 · 馬爾可夫鏈（Markov Chains）</p>
</div>

<p>
  {{t:markov_chain}} 係一個<strong>離散時間隨機過程</strong>
  <span class="sym">{X<sub>t</sub> : t = 0, 1, 2, …}</span>，
  佢有 {{t:markov_property}}：
</p>

<div class="eq">
  <p class="sym">P(X<sub>t+1</sub> = j | X<sub>0</sub> = k<sub>0</sub>, …,
  X<sub>t−1</sub> = k<sub>t−1</sub>, X<sub>t</sub> = i)
  = P(X<sub>t+1</sub> = j | X<sub>t</sub> = i)</p>
</div>

<p class="dpmk-note">
  簡單講：<strong>下一個狀態嘅機率分佈，只睇當前狀態，唔理之前發生過乜。</strong>
  呢個“唔記得過去”嘅性質，就係馬爾可夫鏈嘅全部。
</p>

<div class="note note--key">
  <p class="note__label">“無記憶性”嘅實際意思</p>
  <p style="margin:0">
    假設今日天氣乾（第 5 日），聽日落雨嘅概率係 0.2。
    聽日落雨嘅概率<strong>唔會</strong>因為“今日之前連續落咗三日雨”而改變 ——
    只要今日係乾，0.2 呢個數就唔變。呢個就係可以砌成一個矩陣嘅原因。
  </p>
</div>

<div class="subhead"><span class="subhead__n">2.1</span><h2>狀態同轉移機率矩陣</h2></div>

<p>
  {{t:transition_probability}} 記做 <span class="sym">p<sub>ij</sub></span>，
  n 步嘅記做 <span class="sym">p<sup>(n)</sup><sub>ij</sub></span>。
  2018 舊版講義假設三件事：狀態數有限、轉移機率<strong>齊次</strong>
  （唔隨時間變）、初始概率已知。
</p>

<div class="note note--exam">
  <p class="note__label">轉移機率矩陣：行同列點讀</p>
  <div class="tbl-wrap"><table>
    <thead><tr><th>規則</th><th>內容</th></tr></thead>
    <tbody>
      <tr><td><strong>行 = 由邊個狀態出發</strong></td>
        <td>第 <span class="sym">i</span> 行係“而家喺狀態 <span class="sym">i</span>”</td></tr>
      <tr><td><strong>列 = 去邊個狀態</strong></td>
        <td>第 <span class="sym">j</span> 列係“下一個去狀態 <span class="sym">j</span>”</td></tr>
      <tr><td><strong>每一行加埋 = 1</strong></td>
        <td><span class="sym">Σ<sub>j</sub> p<sub>ij</sub> = 1</span>，
          因為由狀態 <span class="sym">i</span> 出發，總會去到其中一個狀態</td></tr>
      <tr><td><strong>非負</strong></td>
        <td><span class="sym">p<sub>ij</sub> ≥ 0</span>，機率唔可能係負</td></tr>
    </tbody>
  </table></div>
</div>

<h3>手算例子：天氣問題（Example 5.3）</h3>

<p>
  狀態 <span class="sym">0</span> = 乾日，<span class="sym">1</span> = 有雨。
  已知 <span class="sym">P(X<sub>t+1</sub> = 0 | X<sub>t</sub> = 0) = 0.8</span>、
  <span class="sym">P(X<sub>t+1</sub> = 0 | X<sub>t</sub> = 1) = 0.6</span>。
  剩低嘅概率用“行加埋等於 1”補：
  <span class="sym">p<sub>01</sub> = 1 − 0.8 = 0.2</span>、
  <span class="sym">p<sub>11</sub> = 1 − 0.6 = 0.4</span>。
</p>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--matrix">
  <caption>一步轉移機率矩陣 <span class="sym">P</span></caption>
  <thead><tr><th>狀態</th><th class="num">0</th><th class="num">1</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td><td class="num">0.8</td><td class="num">0.2</td></tr>
    <tr><td class="num">1</td><td class="num">0.6</td><td class="num">0.4</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  讀法：<strong>由乾日出發，下一日仍然乾嘅概率係 0.8，落雨嘅概率係 0.2</strong>；
  <strong>由雨天出發，下一日乾嘅概率係 0.6，落雨嘅概率係 0.4</strong>。
  矩陣第 (0, 1) 格係 0.2 唔係 0.6 —— 因為 0.6 係“由雨天去乾日”，
  唔好行錯行同列。
</p>

<div class="trap">
  <p class="trap__lbl">易錯點：行同列好容易掉轉</p>
  <p style="margin:0">
    呢個係馬爾可夫鏈最常見嘅錯。<strong>寫緊 <span class="sym">p<sub>ij</sub></span>
    嘅時候，記住第一個下標係“而家喺邊”（行），
    第二個係“下一個去邊”（列）</strong>。
    考試時砌完矩陣，記得寫一行“由狀態 <span class="sym">i</span> 出發⋯⋯”
    自我檢查一次。
  </p>
</div>
"""

MK_NSTEP = r"""
<div class="subhead"><span class="subhead__n">2.2</span><h2>一步轉移 vs n 步轉移</h2></div>

<p>
  {{t:chapman_kolmogorov}} 講明 n 步轉移可以拆成兩段：
</p>

<div class="eq">
  <p class="sym">p<sup>(m+n)</sup><sub>ij</sub> =
  Σ<sub>k</sub> p<sup>(m)</sup><sub>ik</sub> · p<sup>(n)</sup><sub>kj</sub></p>
  <p class="sym">P<sup>(n)</sup> = P<sup>n</sup></p>
</div>

<p class="dpmk-note">
  直覺：行 n 步可以喺中間任何一個狀態 <span class="sym">k</span> 停低，
  所以要將所有可能嘅中途狀態加埋 —— 呢個正正就係矩陣乘積嘅定義。
  所以 <span class="sym">P<sup>(n)</sup></span> <strong>唔使逐格砌</strong>，
  直接計 <span class="sym">P<sup>n</sup></span> 就得。
</p>

<h3>手算：天氣問題兩步轉移（Example 5.7）</h3>

<div class="eq">
  <p class="sym">P<sup>(2)</sup> = P · P =
  [0.8 0.2; 0.6 0.4] · [0.8 0.2; 0.6 0.4]</p>
  <p class="sym">= [0.76 0.24; 0.72 0.28]</p>
</div>

<p class="dpmk-note">
  逐格核對：<span class="sym">(0,0)</span> 格 =
  <span class="sym">0.8 × 0.8 + 0.2 × 0.6 = 0.64 + 0.12 = 0.76</span>；
  <span class="sym">(0,1)</span> 格 =
  <span class="sym">0.8 × 0.2 + 0.2 × 0.4 = 0.16 + 0.08 = 0.24</span>。
  解讀：<strong>如果今日乾，兩日後乾嘅概率係 0.76</strong>，
  兩日後落雨嘅概率係 0.24。
</p>

<div class="note note--key">
  <p class="note__label">n 步轉移矩陣嘅極限意義</p>
  <p style="margin:0">
    繼續計落去，<span class="sym">P<sup>(3)</sup></span> 每行係
    <span class="sym">0.752 / 0.248</span> 同 <span class="sym">0.744 / 0.256</span>；
    <span class="sym">P<sup>(5)</sup></span> 兩行已經一樣
    （<span class="sym">0.750 / 0.250</span>）。
    意思係：<strong>五日之後，今日天氣已經唔影響明日天氣</strong> ——
    長期落去天氣分佈會“洗走”出發點嘅影響。
  </p>
</div>
"""

MK_CLASS = r"""
<div class="subhead"><span class="subhead__n">2.3</span><h2>狀態嘅分類</h2></div>

<p>2018 舊版講義第 5.4 節將狀態分類，呢啲概念直接決定穩態分佈存在唔存在。</p>

<div class="tbl-wrap"><table>
  <caption>馬爾可夫鏈狀態分類</caption>
  <thead><tr><th>概念</th><th>定義</th><th>符號</th></tr></thead>
  <tbody>
    <tr><td><strong>可達</strong> Accessible</td>
      <td>由 <span class="sym">i</span> 有機會（某個 n 步轉移機率大過零）去到
        <span class="sym">j</span></td>
      <td><span class="sym">i → j</span></td></tr>
    <tr><td><strong>相通</strong> Communicating</td>
      <td><span class="sym">i</span> 同 <span class="sym">j</span> 互相可達</td>
      <td><span class="sym">i ↔ j</span></td></tr>
    <tr><td><strong>類</strong> Class</td>
      <td>互相相通嘅狀態組成一個類</td>
      <td>—</td></tr>
    <tr><td><strong>不可約</strong> Irreducible</td>
      <td>只有一個類，即所有狀態互相相通</td>
      <td>—</td></tr>
    <tr><td><strong>暫留</strong> Transient</td>
      <td>離開之後就永遠唔會再返嚟</td>
      <td>—</td></tr>
    <tr><td><strong>常返</strong> Recurrent</td>
      <td>離開之後會返嚟，而且期望返回時間有限</td>
      <td>—</td></tr>
    <tr><td><strong>吸收</strong> Absorbing</td>
      <td><span class="sym">p<sub>ii</sub> = 1</span>，一入去就唔會再離開</td>
      <td>—</td></tr>
    <tr><td><strong>週期</strong> Periodic</td>
      <td>只可以喺某啲間隔先返到嚟（例如只可以隔一步或兩步）</td>
      <td>—</td></tr>
  </tbody>
</table></div>

<div class="note note--exam">
  <p class="note__label">同穩態分佈嘅關係</p>
  <ul style="margin-bottom:0">
    <li><strong>不可約 + 有限</strong> ⟹ 一定有唯一嘅穩態分佈
      （但如果週期性，<span class="sym">lim P<sup>(n)</sup></span> 可能唔存在）。</li>
    <li>如果鏈係<strong>可約</strong>，起點會影響長期分佈，
      所以穩態分佈唔唯一，甚至唔存在。</li>
    <li>如果鏈係<strong>不可約而且非週期</strong>（ergodic），
      長期極限就係穩態分佈 —— 呢個係最常見嘅情況。</li>
  </ul>
</div>
"""
