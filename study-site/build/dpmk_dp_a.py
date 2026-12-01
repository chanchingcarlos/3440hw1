# -*- coding: utf-8 -*-
"""dpmk.html — 第一章：動態規劃（概念＋六要素＋兩個 worked example）。"""

HEAD = r"""
<div class="rule">第一章 — 動態規劃（Dynamic Programming）</div>

<div class="masthead" style="border-bottom:none;padding-bottom:0;margin-bottom:1rem">
  <p class="masthead__eyebrow">2018 舊版 第 4 章 · 動態規劃（Dynamic Programming）</p>
</div>

<p>
  {{t:dynamic_programming}} 係一種解<strong>決策問題</strong>嘅數學技巧
  （Bellman, 1957）。同線性規劃唔同，DP <em>冇</em>一套標準嘅數學模型 ——
  每個問題都要自己砌出啱嘅遞推方程。所以要用 DP，需要少少
  “認得出結構”嘅眼光。
</p>

<p>
  DP 嘅理論基礎係 {{t:bellman_principle}}。講義原文（2018 舊版第 4 頁）：
</p>

<p class="qtext__en">
“An optimal policy has the property that whatever the initial state and
initial decision are, the remaining decisions must constitute an optimal
policy with regard to the state resulting from the first decision.”
[Bellman, 1957]
</p>

<p class="qtext__zh">
中文翻譯：“一個最優策略有咁嘅性質：無論初始狀態同初始決策係乜，
餘下嘅決策都必須就住第一個決策所產生嘅嗰個狀態，構成一個最優策略。”
</p>

<div class="note note--key">
  <p class="note__label">呢句原理其實講緊乜</p>
  <p style="margin:0">
    一句話：<strong>“每一步都揀最好嘅選擇，全段就最好”</strong>。
    呢個叫<strong>分解</strong>（decomposition）—— 將一個大問題拆成細問題，
    細問題嘅最優解就係下一個細問題嘅輸入。DP 唔係一個模型，
    係一套<strong>砌表嘅程序</strong>。
  </p>
</div>

<div class="note note--exam">
  <p class="note__label">DP 嘅兩大類（2018 舊版第 4 頁）</p>
  <ul style="margin-bottom:0">
    <li><strong>Deterministic（確定型）</strong>：下一階段嘅狀態完全由
      當前狀態同決策決定。</li>
    <li><strong>Stochastic／Probabilistic（隨機型）</strong>：下一階段嘅狀態
      有一個概率分佈 —— 但呢個分佈仍然<em>只</em>由當前狀態同決策決定。</li>
  </ul>
</div>
"""

SIX = r"""
<div class="subhead"><span class="subhead__n">1.1</span><h2>DP 嘅六要素：每條題都要寫齊</h2></div>

<p>
  2018 舊版講義用一個原型例子（由城市 A 走到城市 I 嘅最短路）講解 DP 嘅結構。
  每個 DP 問題都要寫齊以下六樣，<strong>缺一樣都會扣分</strong>。
</p>

<div class="tbl-wrap"><table>
  <caption>DP 六要素（對應講義“Prototype Example”）</caption>
  <thead><tr>
    <th>要素</th><th>英文</th><th>原型例子（最短路）</th><th>你答题时要写嘅嘢</th>
  </tr></thead>
  <tbody>
    <tr><td><strong>階段</strong></td><td>Stage</td>
      <td>年份 <span class="sym">t = 1, 2, 3, 4</span></td>
      <td>點解分階段、每個階段做乜</td></tr>
    <tr><td><strong>狀態</strong></td><td>State</td>
      <td>位置 <span class="sym">y<sub>t</sub></span></td>
      <td>定義狀態變數 <span class="sym">y<sub>j</sub></span> 同佢嘅意義</td></tr>
    <tr><td><strong>決策</strong></td><td>Decision</td>
      <td>行 U 定行 D</td>
      <td>寫低決策變數 <span class="sym">x<sub>j</sub></span> 同佢嘅可行範圍</td></tr>
    <tr><td><strong>轉移方程</strong></td><td>Transition Equation</td>
      <td><span class="sym">y<sub>t+1</sub> = φ(y<sub>t</sub>, x<sub>t</sub>)</span></td>
      <td>下一個狀態點樣由當前狀態同決策決定</td></tr>
    <tr><td><strong>遞推關係</strong></td><td>Recursive Relation</td>
      <td><span class="sym">f<sub>t</sub>(y<sub>t</sub>, x<sub>t</sub>) =
      L(y<sub>t</sub>, y<sub>t+1</sub>) + f*<sub>t+1</sub>(y<sub>t+1</sub>)</span></td>
      <td>寫低 <span class="sym">f<sub>j</sub></span> 嘅定義式同取 max／min 嘅式</td></tr>
    <tr><td><strong>邊界條件</strong></td><td>Boundary Condition</td>
      <td><span class="sym">f*<sub>5</sub>(I) = 0</span></td>
      <td>最後一個階段嘅值（例如殘值、或者歸零）</td></tr>
    <tr><td><strong>目標</strong></td><td>Goal</td>
      <td>由 A 到 I 嘅最短距離 = <span class="sym">f*<sub>1</sub>(A)</span></td>
      <td>最後要答嗰個數 <span class="sym">f*<sub>1</sub>(Y)</span></td></tr>
  </tbody>
</table></div>

<div class="trap">
  <p class="trap__lbl">易錯點：DP 答題最常見嘅三個扣分位</p>
  <ul style="margin:0">
    <li><strong>淨係寫遞推方程，冇寫邊界條件</strong> —— 遞推方程一定要配合
      邊界條件先解得出，兩樣一齊寫。</li>
    <li><strong>狀態定義唔清楚</strong> —— 狀態一定要“足夠”：
      由同一個狀態出發，之後嘅最優選擇必須完全一樣。
      唔夠就會砌錯表。</li>
    <li><strong>決定 max 定 min 擺錯位</strong> —— 收益最大化用 max，
      成本最小化用 min；搞錯方向整張表都錯。</li>
  </ul>
</div>
"""

RECUR = r"""
<div class="subhead"><span class="subhead__n">1.2</span><h2>倒推法同正推法</h2></div>

<p>
  DP 嘅遞推關係可以寫成兩種方向。共通點係：都要先計<strong>最後一個階段</strong>，
  因為最後一個階段嘅值係邊界條件直接俾嘅。
</p>

<div class="vs">
  <div class="vs__col vs__col--a">
    <p class="vs__h">Backward Recursion（倒推法）</p>
    <div class="vs__c">
      <p>由<strong>最後</strong>個階段向前推：先計 Stage n，再 Stage n−1 …，
      直到 Stage 1。</p>
      <p class="sym">f<sub>j</sub>(y<sub>j</sub>, x<sub>j</sub>) =
      r<sub>j</sub>(x<sub>j</sub>) + f*<sub>j+1</sub>(y<sub>j+1</sub>)</p>
      <p class="sym">f*<sub>j</sub>(y<sub>j</sub>) =
      max<sub>x<sub>j</sub></sub> f<sub>j</sub>(y<sub>j</sub>, x<sub>j</sub>)</p>
      <p>用喺：<strong>狀態係“剩低幾多嘢”</strong>嘅問題，
      例如資源分配、設備更換。</p>
    </div>
  </div>
  <div class="vs__col vs__col--b">
    <p class="vs__h">Forward Recursion（正推法）</p>
    <div class="vs__c">
      <p>由<strong>第一</strong>個階段向後推：先計 Stage 1，再 Stage 2 …，
      直到 Stage n。</p>
      <p class="sym">f<sub>j</sub>(y<sub>j</sub>) =
      max<sub>x<sub>j</sub></sub> { r<sub>j</sub>(x<sub>j</sub>) +
      f*<sub>j−1</sub>(y<sub>j−1</sub>) }</p>
      <p>用喺：<strong>狀態係“已經做咗幾多”</strong>嘅問題，
      例如走最短路時計“由 A 行到而家呢格嘅最短距離”。</p>
    </div>
  </div>
</div>

<div class="note note--exam">
  <p class="note__label">點解要寫齊方向</p>
  <p style="margin:0">
    倒推法同正推法計出嚟嘅<strong>答案一樣</strong>，但表嘅樣同中間變數唔同。
    考試如果要求你<strong>砌表</strong>（DP 題通常都要求），就一定要寫清楚
    你用邊個方向、每一格嘅數字點樣嚟。唔好淨係寫“答案係 160”。
  </p>
</div>
"""
