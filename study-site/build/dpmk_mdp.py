# -*- coding: utf-8 -*-
"""dpmk.html — 第三章：馬爾可夫決策過程（MDP）。"""

MDP = r"""
<div class="rule">第三章 — 馬爾可夫決策過程（Markov Decision Processes）</div>

<div class="masthead" style="border-bottom:none;padding-bottom:0;margin-bottom:1rem">
  <p class="masthead__eyebrow">2018 舊版 第 5 章 §5.8 · 馬爾可夫決策過程（MDP）</p>
</div>

<p>
  前兩章講嘅係<strong>狀態自己行</strong>：你只可以觀察同計算。
  {{t:markov_decision_process}} 加多一樣嘢 ——
  <strong>你可以落決定</strong>。喺每個狀態，你揀一個行動；
  呢個行動會影響轉移機率，亦會影響即時同將來嘅收益。
</p>

<div class="note note--key">
  <p class="note__label">DP 同 MDP 嘅分別（一句話）</p>
  <p style="margin:0">
    確定型 DP：<strong>決策定咗，下個狀態就唯一</strong>。<br>
    隨機型 DP：<strong>下個狀態係隨機，但分佈唔受你控制</strong>。<br>
    MDP：<strong>你揀邊個行動，就決定用邊個轉移機率同邊個收益表</strong>。<br>
    所以 MDP 嘅遞推式裏面多咗一個 <span class="sym">max<sub>k</sub></span> ——
    行動 <span class="sym">k</span> 係<strong>你</strong>嘅選擇變量。
  </p>
</div>

<div class="subhead"><span class="subhead__n">3.1</span><h2>MDP 嘅要素同貝爾曼方程</h2></div>

<div class="tbl-wrap"><table>
  <caption>MDP 嘅建模要素（2018 舊版 §5.8.1）</caption>
  <thead><tr><th>要素</th><th>符號</th><th>意思</th></tr></thead>
  <tbody>
    <tr><td><strong>階段</strong></td><td><span class="sym">t = 1, …, n</span></td>
      <td>年／期</td></tr>
    <tr><td><strong>狀態</strong></td><td><span class="sym">i</span></td>
      <td>第 <span class="sym">t</span> 階段嘅系統狀況</td></tr>
    <tr><td><strong>決策</strong></td><td><span class="sym">k</span></td>
      <td>行動方案（例如用唔用肥料）</td></tr>
    <tr><td><strong>轉移概率</strong></td>
      <td><span class="sym">p<sup>k</sup><sub>ij</sub> =
      P(X<sub>t+1</sub> = j | X<sub>t</sub> = i, 行動 = k)</span></td>
      <td>揀咗行動 <span class="sym">k</span> 之後嘅轉移機率</td></tr>
    <tr><td><strong>收益</strong></td>
      <td><span class="sym">r<sup>k</sup><sub>ij</sub></span></td>
      <td>由狀態 <span class="sym">i</span> 變到 <span class="sym">j</span>
        嗰陣嘅收益</td></tr>
    <tr><td><strong>一步期望收益</strong></td>
      <td><span class="sym">v<sup>k</sup><sub>i</sub> = Σ<sub>j</sub>
      p<sup>k</sup><sub>ij</sub> r<sup>k</sup><sub>ij</sub></span></td>
      <td>喺狀態 <span class="sym">i</span> 揀行動 <span class="sym">k</span>
        嘅即時期望收益</td></tr>
  </tbody>
</table></div>

<div class="eq">
  <span class="eq__lbl">MDP 貝爾曼方程（§5.8.1）</span>
  <p class="sym">f<sub>t</sub>(i, k) = Σ<sub>j</sub> p<sup>k</sup><sub>ij</sub>
  [ r<sup>k</sup><sub>ij</sub> + f*<sub>t+1</sub>(j) ]
  = v<sup>k</sup><sub>i</sub> + Σ<sub>j</sub> p<sup>k</sup><sub>ij</sub> f*<sub>t+1</sub>(j)</p>
  <p class="sym">f*<sub>t</sub>(i) = max<sub>k</sub> f<sub>t</sub>(i, k),
  &nbsp;&nbsp; f*<sub>n+1</sub>(i) = 0</p>
</div>

<div class="trap">
  <p class="trap__lbl">易錯點：MDP 嘅期望收益點計</p>
  <p style="margin:0">
    <span class="sym">v<sup>k</sup><sub>i</sub> = Σ<sub>j</sub> p<sup>k</sup><sub>ij</sub>
    r<sup>k</sup><sub>ij</sub></span> —— 呢個係<strong>逐格相乘再相加</strong>
    （同一個 <span class="sym">i</span> 行嘅 <span class="sym">p</span> 同
    <span class="sym">r</span> 相乘）。<br>
    <strong>唔係</strong> <span class="sym">P<sup>k</sup> × R<sup>k</sup></span> 嘅矩陣乘積 ——
    咁樣會將唔同列嘅數乘埋，答案完全唔同。呢個係 MDP 計數最易錯嘅一步。
  </p>
</div>

<div class="subhead"><span class="subhead__n">3.2</span><h2>手算例子：園丁問題（Example 5.31）</h2></div>

<p>
  園丁每年做一次土壤檢測，結果分三級：
  <span class="sym">0</span> = 好、<span class="sym">1</span> = 一般、
  <span class="sym">2</span> = 差。佢可以唔加肥料（行動 1）或者加肥料（行動 2）。
  計劃期 <span class="sym">n = 3</span> 年。
</p>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--matrix">
  <caption>轉移概率矩陣</caption>
  <thead><tr><th></th><th colspan="3" class="c">行動 1：唔加肥料</th>
    <th colspan="3" class="c">行動 2：加肥料</th></tr>
  <tr><th>狀態</th>
    <th class="num">0</th><th class="num">1</th><th class="num">2</th>
    <th class="num">0</th><th class="num">1</th><th class="num">2</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td><td class="num">0.2</td><td class="num">0.5</td><td class="num">0.3</td>
      <td class="num">0.30</td><td class="num">0.60</td><td class="num">0.10</td></tr>
    <tr><td class="num">1</td><td class="num">0</td><td class="num">0.5</td><td class="num">0.5</td>
      <td class="num">0.10</td><td class="num">0.60</td><td class="num">0.30</td></tr>
    <tr><td class="num">2</td><td class="num">0</td><td class="num">0</td><td class="num">1</td>
      <td class="num">0.05</td><td class="num">0.40</td><td class="num">0.55</td></tr>
  </tbody>
</table></div>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--matrix">
  <caption>收益矩陣</caption>
  <thead><tr><th></th><th colspan="3" class="c">行動 1：唔加肥料</th>
    <th colspan="3" class="c">行動 2：加肥料</th></tr>
  <tr><th>狀態</th>
    <th class="num">0</th><th class="num">1</th><th class="num">2</th>
    <th class="num">0</th><th class="num">1</th><th class="num">2</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td><td class="num">7</td><td class="num">6</td><td class="num">3</td>
      <td class="num">6</td><td class="num">5</td><td class="num">−1</td></tr>
    <tr><td class="num">1</td><td class="num">0</td><td class="num">5</td><td class="num">1</td>
      <td class="num">7</td><td class="num">4</td><td class="num">0</td></tr>
    <tr><td class="num">2</td><td class="num">0</td><td class="num">0</td><td class="num">−1</td>
      <td class="num">6</td><td class="num">3</td><td class="num">−2</td></tr>
  </tbody>
</table></div>

<h3>第一步：一步期望收益 <span class="sym">v<sup>k</sup><sub>i</sub></span></h3>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--calc">
  <thead><tr><th class="num">i</th><th><span class="sym">v<sup>1</sup><sub>i</sub></span> 計數</th>
    <th class="num">值</th><th><span class="sym">v<sup>2</sup><sub>i</sub></span> 計數</th>
    <th class="num">值</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td>
      <td><span class="sym">0.2(7) + 0.5(6) + 0.3(3)</span></td><td class="num">5.3</td>
      <td><span class="sym">0.30(6) + 0.60(5) + 0.10(−1)</span></td><td class="num">4.7</td></tr>
    <tr><td class="num">1</td>
      <td><span class="sym">0(0) + 0.5(5) + 0.5(1)</span></td><td class="num">3.0</td>
      <td><span class="sym">0.10(7) + 0.60(4) + 0.30(0)</span></td><td class="num">3.1</td></tr>
    <tr><td class="num">2</td>
      <td><span class="sym">0(0) + 0(0) + 1(−1)</span></td><td class="num">−1.0</td>
      <td><span class="sym">0.05(6) + 0.40(3) + 0.55(−2)</span></td><td class="num">0.4</td></tr>
  </tbody>
</table></div>

<h3>Stage 3（最後一年）</h3>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>Stage 3</caption>
  <thead><tr><th class="num">i</th><th class="num">f<sub>3</sub>(i, 1)</th>
    <th class="num">f<sub>3</sub>(i, 2)</th><th class="num">f*<sub>3</sub>(i)</th>
    <th class="num">k*</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td><td class="num">5.3</td><td class="num">4.7</td>
      <td class="num is-key">5.3</td><td class="num">1</td></tr>
    <tr><td class="num">1</td><td class="num">3.0</td><td class="num">3.1</td>
      <td class="num is-key">3.1</td><td class="num">2</td></tr>
    <tr><td class="num">2</td><td class="num">−1.0</td><td class="num">0.4</td>
      <td class="num is-key">0.4</td><td class="num">2</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  因為 <span class="sym">f*<sub>4</sub>(j) = 0</span>，
  所以 <span class="sym">f<sub>3</sub>(i, k) = v<sup>k</sup><sub>i</sub></span>，
  Stage 3 直接就係上面嗰個 <span class="sym">v</span> 表。
</p>

<h3>Stage 2</h3>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--calc">
  <thead><tr><th class="num">i</th><th><span class="sym">f<sub>2</sub>(i, 1)</span> 計數</th>
    <th class="num">值</th><th><span class="sym">f<sub>2</sub>(i, 2)</span> 計數</th>
    <th class="num">值</th><th class="num">f*<sub>2</sub></th>
    <th class="num">k*</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td>
      <td><span class="sym">5.3 + 0.2(5.3) + 0.5(3.1) + 0.3(0.4)</span></td>
      <td class="num">8.030</td>
      <td><span class="sym">4.7 + 0.30(5.3) + 0.60(3.1) + 0.10(0.4)</span></td>
      <td class="num">8.190</td>
      <td class="num is-key">8.190</td><td class="num">2</td></tr>
    <tr><td class="num">1</td>
      <td><span class="sym">3.0 + 0.5(3.1) + 0.5(0.4)</span></td>
      <td class="num">4.750</td>
      <td><span class="sym">3.1 + 0.10(5.3) + 0.60(3.1) + 0.30(0.4)</span></td>
      <td class="num">5.610</td>
      <td class="num is-key">5.610</td><td class="num">2</td></tr>
    <tr><td class="num">2</td>
      <td><span class="sym">−1.0 + 1(0.4)</span></td>
      <td class="num">−0.600</td>
      <td><span class="sym">0.4 + 0.05(5.3) + 0.40(3.1) + 0.55(0.4)</span></td>
      <td class="num">2.125</td>
      <td class="num is-key">2.125</td><td class="num">2</td></tr>
  </tbody>
</table></div>

<h3>Stage 1</h3>

<div class="tbl-wrap"><table class="dpmk-tbl dpmk-tbl--calc">
  <thead><tr><th class="num">i</th><th><span class="sym">f<sub>1</sub>(i, 1)</span> 計數</th>
    <th class="num">值</th><th><span class="sym">f<sub>1</sub>(i, 2)</span> 計數</th>
    <th class="num">值</th><th class="num">f*<sub>1</sub></th>
    <th class="num">k*</th></tr></thead>
  <tbody>
    <tr><td class="num">0</td>
      <td><span class="sym">5.3 + 0.2(8.19) + 0.5(5.61) + 0.3(2.125)</span></td>
      <td class="num">10.3805</td>
      <td><span class="sym">4.7 + 0.30(8.19) + 0.60(5.61) + 0.10(2.125)</span></td>
      <td class="num">10.7355</td>
      <td class="num is-key">10.7355</td><td class="num">2</td></tr>
    <tr><td class="num">1</td>
      <td><span class="sym">3.0 + 0.5(5.61) + 0.5(2.125)</span></td>
      <td class="num">6.8675</td>
      <td><span class="sym">3.1 + 0.10(8.19) + 0.60(5.61) + 0.30(2.125)</span></td>
      <td class="num">7.9225</td>
      <td class="num is-key">7.9225</td><td class="num">2</td></tr>
    <tr><td class="num">2</td>
      <td><span class="sym">−1.0 + 1(2.125)</span></td>
      <td class="num">1.1250</td>
      <td><span class="sym">0.4 + 0.05(8.19) + 0.40(5.61) + 0.55(2.125)</span></td>
      <td class="num">4.22225</td>
      <td class="num is-key">4.22225</td><td class="num">2</td></tr>
  </tbody>
</table></div>

<div class="ans">
  <p class="ans__lbl">答案</p>
  <div class="ans__body">
    <p><strong>第 1 年同第 2 年：無論土壤咩狀況，都要加肥料（<span class="sym">k* = 2</span>）。</strong></p>
    <p><strong>第 3 年：只有喺狀態 2（土壤差）先加肥料</strong>
      （Stage 3 嘅 <span class="sym">k*</span> 係 1、2、2）。</p>
    <p>三年期總期望收益：
      <span class="sym">f*<sub>1</sub>(0) = 10.7355</span>（土壤好）、
      <span class="sym">f*<sub>1</sub>(1) = 7.9225</span>（一般）、
      <span class="sym">f*<sub>1</sub>(2) = 4.22225</span>（差）。</p>
  </div>
</div>

<div class="subhead"><span class="subhead__n">3.3</span><h2>窮舉法：比較 8 個靜態策略</h2></div>

<p>
  上面嘅倒推法適合<strong>有限期</strong>（<span class="sym">n</span> 年）。
  如果要<strong>長期</strong>（無限期）最優，就要用講義 §5.8.2 嘅窮舉法：
  列出所有<strong>靜態策略</strong>（stationary policy），
  逐個計佢嘅長期平均收益。
</p>

<div class="note note--key">
  <p class="note__label">窮舉法四步</p>
  <ol style="margin:0">
    <li>計每個策略嘅一步期望收益 <span class="sym">v<sup>s</sup><sub>i</sub></span>。</li>
    <li>計策略 <span class="sym">s</span> 嘅穩態分佈
      <span class="sym">π<sup>s</sup></span>（解
      <span class="sym">(π<sup>s</sup>)<sup>T</sup>P<sup>s</sup> = (π<sup>s</sup>)<sup>T</sup></span>
      加 <span class="sym">Σπ = 1</span>）。</li>
    <li>計長期平均收益 <span class="sym">E<sub>s</sub> = Σ<sub>i</sub> π<sup>s</sup><sub>i</sub>
      v<sup>s</sup><sub>i</sub></span>。</li>
    <li>取 <span class="sym">E<sub>s</sub></span> 最大嗰個策略。</li>
  </ol>
</div>

<div class="tbl-wrap"><table class="dpmk-tbl">
  <caption>8 個靜態策略嘅結果（講義 Example 5.32）</caption>
  <thead><tr><th class="num">s</th><th>策略</th>
    <th class="num">v<sup>s</sup><sub>0</sub></th><th class="num">v<sup>s</sup><sub>1</sub></th>
    <th class="num">v<sup>s</sup><sub>2</sub></th><th class="num">E<sub>s</sub></th></tr></thead>
  <tbody>
    <tr><td class="num">1</td><td>完全唔加肥料</td>
      <td class="num">5.3</td><td class="num">3.0</td><td class="num">−1.0</td>
      <td class="num">−1</td></tr>
    <tr><td class="num">2</td><td><strong>一直加肥料</strong></td>
      <td class="num">4.7</td><td class="num">3.1</td><td class="num">0.4</td>
      <td class="num is-key"><strong>1331/590 ≈ 2.256</strong></td></tr>
    <tr><td class="num">3</td><td>只在狀態 0 加肥料</td>
      <td class="num">4.7</td><td class="num">3.0</td><td class="num">−1.0</td>
      <td class="num">−1</td></tr>
    <tr><td class="num">4</td><td>只在狀態 1 加肥料</td>
      <td class="num">5.3</td><td class="num">3.1</td><td class="num">−1.0</td>
      <td class="num">−1</td></tr>
    <tr><td class="num">5</td><td>只在狀態 2 加肥料</td>
      <td class="num">5.3</td><td class="num">3.0</td><td class="num">0.4</td>
      <td class="num">531/308 ≈ 1.724</td></tr>
    <tr><td class="num">6</td><td>狀態 0 或 1 加肥料</td>
      <td class="num">4.7</td><td class="num">3.1</td><td class="num">−1.0</td>
      <td class="num">−1</td></tr>
    <tr><td class="num">7</td><td>狀態 0 或 2 加肥料</td>
      <td class="num">4.7</td><td class="num">3.0</td><td class="num">0.4</td>
      <td class="num">475/274 ≈ 1.734</td></tr>
    <tr><td class="num">8</td><td>狀態 1 或 2 加肥料</td>
      <td class="num">5.3</td><td class="num">3.1</td><td class="num">0.4</td>
      <td class="num">997/450 ≈ 2.216</td></tr>
  </tbody>
</table></div>

<p class="dpmk-note">
  策略 2 嘅穩態分佈 <span class="sym">π = (6/59, 31/59, 22/59)</span>，
  所以
  <span class="sym">E<sub>2</sub> = (6/59)(4.7) + (31/59)(3.1) + (22/59)(0.4)
  = 1331/590 ≈ 2.256</span>，係八個之中最大。
</p>

<div class="ans">
  <p class="ans__lbl">答案</p>
  <div class="ans__body">
    <p><strong>策略 2（一直加肥料）長期平均收益最高，
      E = 1331/590 ≈ 2.256</strong>，比策略 8（≈ 2.216）好。</p>
    <p>即係話：<strong>長期最優策略係無論土壤咩狀況都加肥料</strong>。</p>
  </div>
</div>

<div class="trap">
  <p class="trap__lbl">易錯點：有限期 vs 長期</p>
  <ul style="margin:0">
    <li>倒推法（Stage n → Stage 1）答嘅係<strong>有限期 n 年</strong>最優，
      結論會隨年份變（3 年期第 3 年唔使加肥料，但 1、2 年要加）。</li>
    <li>窮舉法答嘅係<strong>長期平均</strong>最優，結論係一個固定規則
      （策略 2：一直加）。</li>
    <li>兩者答案<strong>唔一樣</strong>係正常嘅，唔係矛盾 ——
      問嘅問題唔同。如果考題冇講明，就寫低你當做邊一種。</li>
  </ul>
</div>
"""
