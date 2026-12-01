#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build hw-guide.html — 2526 五份作業習題詳解（逐步手算教學）。

所有數字都用 sympy / scipy 逐個驗算過，唔係“大概”。
內容分五節：作業一至作業五，每題 = 題目重述 + 逐步手算 + 答案 + 易錯位 + checklist。
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, note, table, eq, formula, ans, trap, steps, rule, subhead,
                    kcards, tabs, fold, filter_bar, badge, enum_table, docs,
                    tool, toc_list)

HW1 = r"""

<div class="rule">作業一 · 第 1 題（50 分）</div>

<div class="spec">
  <p class="spec__t">題目原文（中文重述）</p>
  <p style="font-family:var(--serif);margin:0.2rem 0 0.4rem">
    考慮整數規劃問題 (IP₀)：<br>
    &nbsp;&nbsp;Max z = 6.5x<sub>1</sub> + 5x<sub>2</sub><br>
    &nbsp;&nbsp;s.t.&nbsp; (1) 2x<sub>1</sub> + 2x<sub>2</sub> ≤ 7 &nbsp;&nbsp;
    (2) 2x<sub>1</sub> + x<sub>2</sub> ≤ 5 &nbsp;&nbsp;
    (3) x<sub>1</sub> + x<sub>2</sub> ≥ 1 &nbsp;&nbsp;
    (4) x<sub>j</sub> ≥ 0, integer, j = 1, 2
  </p>
  <dl>
    <dt>(a) 25 分</dt><dd>用<strong>窮舉列舉</strong>（exhaustive enumeration）求解。</dd>
    <dt>(b) 25 分</dt><dd>用 <strong>PIP 分支定界法</strong>求解，並砌出分支定界樹。
      每一個子問題嘅 LP 鬆弛必須<strong>喺方格紙上面用尺手畫</strong>
      （原文：“solve its LP relaxation graphically by HAND on a GRAPH PAPER with a RULER”）。</dd>
  </dl>
</div>

""" + subhead("1.1", "(a) 25 分 — 窮舉列舉") + r"""

""" + steps([
    ("第一步：先由約束推每個變數嘅上界（唔好砌完表先做）",
     "<p>砌表之前先問：<span class='sym'>x<sub>1</sub></span> 最大可以係幾多？"
     "因為 <span class='sym'>x<sub>2</sub> ≥ 0</span>，"
     "所以喺約束 (1) 度令 <span class='sym'>x<sub>2</sub> = 0</span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>2x<sub>1</sub> + 2(0) ≤ 7 ⇒ 2x<sub>1</sub> ≤ 7 ⇒ x<sub>1</sub> ≤ 3.5</p>"
     "<p>再喺約束 (2) 度令 <span class='sym'>x<sub>2</sub> = 0</span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>2x<sub>1</sub> + 0 ≤ 5 ⇒ x<sub>1</sub> ≤ 2.5</p>"
     "<p>兩個之中<strong>較細嗰個</strong>先係真上界：</p>"
     "<p class='sym' style='margin:.4rem 0'>x<sub>1</sub> ≤ min{3.5, 2.5} = 2.5 ⇒ x<sub>1</sub> ∈ {0, 1, 2}</p>"
     "<p>同一道理，<span class='sym'>x<sub>2</sub></span>：喺 (1) 度令 <span class='sym'>x<sub>1</sub> = 0</span> 得 "
     "<span class='sym'>2x<sub>2</sub> ≤ 7 ⇒ x<sub>2</sub> ≤ 3.5</span>；"
     "喺 (2) 度令 <span class='sym'>x<sub>1</sub> = 0</span> 得 <span class='sym'>x<sub>2</sub> ≤ 5</span>。"
     "取細者 <span class='sym'>x<sub>2</sub> ≤ 3.5 ⇒ x<sub>2</sub> ∈ {0, 1, 2, 3}</span>。</p>"
     "<p><strong>所以搜索盒係 3 × 4 = 12 個整數點</strong>，唔係無限。"
     "呢個係評分點 —— 答題時要寫出點解係呢個範圍。</p>"),
]) + r"""

""" + note("點解要寫低上界", """
<p style="margin:0">
窮舉列舉最易畀人扣嘅唔係計錯，係<strong>唔講點解個範圍係咁</strong>。
寫“<span class='sym'>x₁ ∈ {0,1,2,3}</span>”冇交代，等於話你喺度亂估。
</p>
""", "warn") + r"""

""" + steps([
    ("第二步：砌表 —— 每行一個候選點，四欄（x₁、x₂、可行性、z）",
     "<p>表格結構如下。建議次序：<strong>x<sub>1</sub> 由細到大排，同一個 x<sub>1</sub> 入面 x<sub>2</sub> 由細到大</strong>，"
     "咁最優解附近嘅點會自然排埋一齊，唔會漏。</p>"
     "<p>“可行性”欄要寫<strong>點解</strong>唔可行 —— 用違反咗邊條約束嘅編號表示，"
     "例如 <span class='sym'>N (1)(2)</span> 即係同時違 (1) 同 (2)。</p>"),
]) + r"""

""" + table("窮舉列舉表（x₁ ∈ {0,1,2}，x₂ ∈ {0,1,2,3}）",
    ["x₁", "x₂", "(1) 2x₁+2x₂ ≤ 7", "(2) 2x₁+x₂ ≤ 5", "(3) x₁+x₂ ≥ 1", "可行性", "z = 6.5x₁+5x₂"],
    [
        ["0", "0", "0 ≤ 7 符合", "0 ≤ 5 符合", "0 ≥ 1 違例", "<strong>不可行 (3)</strong>", "0"],
        ["0", "1", "2 ≤ 7 符合", "1 ≤ 5 符合", "1 ≥ 1 符合", "可行", "5"],
        ["0", "2", "4 ≤ 7 符合", "2 ≤ 5 符合", "2 ≥ 1 符合", "可行", "10"],
        ["0", "3", "6 ≤ 7 符合", "3 ≤ 5 符合", "3 ≥ 1 符合", "可行", "15"],
        ["1", "0", "2 ≤ 7 符合", "2 ≤ 5 符合", "1 ≥ 1 符合", "可行", "6.5"],
        ["1", "1", "4 ≤ 7 符合", "3 ≤ 5 符合", "2 ≥ 1 符合", "可行", "11.5"],
        ["1", "2", "6 ≤ 7 符合", "4 ≤ 5 符合", "3 ≥ 1 符合", "可行", "16.5"],
        ["1", "3", "<strong>8 &gt; 7 違例</strong>", "5 ≤ 5 符合", "4 ≥ 1 符合", "<strong>不可行 (1)</strong>", "21.5"],
        ["2", "0", "4 ≤ 7 符合", "4 ≤ 5 符合", "2 ≥ 1 符合", "可行", "13"],
        ["2", "1", "6 ≤ 7 符合", "5 ≤ 5 符合", "3 ≥ 1 符合", "<strong>可行</strong>", "<strong>18</strong>"],
        ["2", "2", "<strong>8 &gt; 7 違例</strong>", "<strong>6 &gt; 5 違例</strong>", "4 ≥ 1 符合", "<strong>不可行 (1)(2)</strong>", "23"],
        ["2", "3", "<strong>10 &gt; 7 違例</strong>", "<strong>7 &gt; 5 違例</strong>", "5 ≥ 1 符合", "<strong>不可行 (1)(2)</strong>", "28"],
    ],
    aligns=["r", "r", "l", "l", "l", "l", "r"]) + r"""

""" + trap("""
<p style="margin:0">
(2, 2) 個 z 值係 <strong>23</strong>，比最優解嘅 18 仲大。
如果淨係睇 z 值而唔理可行性，你會答錯。呢個正正就係窮舉列舉要行勻<strong>每一個</strong>點、
逐個判可行性嘅原因 —— 唔係搵個大數就收工。
</p>
""") + r"""

""" + steps([
    ("第三步：讀出答案 —— 掃全表，搵可行點入面 z 最大嗰個",
     "<p>掃上面張表，只有 8 個可行點："
     "<span class='sym'>(0,1) (0,2) (0,3) (1,0) (1,1) (1,2) (2,0) (2,1)</span>。"
     "其中 z 最大嘅係 <span class='sym'>z = 18</span>，喺 <span class='sym'>(2, 1)</span>。</p>"
     "<p>寫答案時要講明：<strong>最優點 <span class='sym'>x* = (2, 1)</span>，"
     "最優值 <span class='sym'>z* = 18</span>，而且係唯一解</strong>"
     "（表入面得一個點達到 18）。</p>"),
]) + r"""

""" + ans("""
<p style="margin:0"><strong>(a)</strong> 最優解
<span class='sym'>x* = (x₁, x₂) = (2, 1)</span>，
最優值 <span class='sym'>z* = 6.5(2) + 5(1) = 13 + 5 = 18</span>（唯一解）。
搜索盒 <span class='sym'>x₁ ∈ {0,1,2}</span>、<span class='sym'>x₂ ∈ {0,1,2,3}</span>，
共 12 個候選點，其中 8 個可行。</p>
""") + r"""

""" + tool("互動：窮舉列舉表生成器", enum_table(
    c1=6.5, c2=5, c3=0,
    A=[[2, 2, 7], [2, 1, 5]],
    B=[[1, 1, 1]],
    lo=[0, 0], hi=[3, 3], sense="max"),
    hint="試吓改下上面個上下界 —— 例如將 x₁ 上界改成 2，你會見到 (3,·) 嗰四行消失。"
         "砌表之前先喺度跑一次，砌完再對一次，就唔會漏點。") + r"""

""" + subhead("1.2", "(b) 25 分 — PIP 分支定界（每一個節點都要用尺手畫圖）") + r"""

""" + note("呢部分嘅硬規定 —— 唔合規會攞 0 分", """
<ul style="margin-bottom:0">
  <li><strong>每個節點</strong>要用<strong>一整張方格紙</strong>（唔可以幾個節點畫埋一張）。</li>
  <li>比例尺 <strong>2 厘米 = 1 單位</strong>，兩條軸都要標名同單位。</li>
  <li>約束邊界線同目標函數線要<strong>用尺畫</strong>（直線用直尺、斜線用三角尺）。</li>
  <li>目標函數線要<strong>註明其 Z 值</strong>，例如“Z = 18”。</li>
  <li>每張圖要標出 LP 最優點坐標同 <span class='sym'>z̄</span> 值。</li>
</ul>
""", "warn") + r"""

""" + steps([
    ("第一步：解根節點 LP0（手畫圖 #1）",
     "<p><strong>畫圖程序（每次都一樣）：</strong></p>"
     "<ol style='margin:.4rem 0 .6rem 1.1rem'>"
     "<li>畫座標軸：<span class='sym'>x₁</span> 橫軸向右，<span class='sym'>x₂</span> 縱軸向上，"
     "每 1 單位 = 2 cm，寫明單位。</li>"
     "<li>用<strong>直尺</strong>畫 (1) <span class='sym'>2x₁ + 2x₂ = 7</span>："
     "先搵兩個截距 —— <span class='sym'>x₂ = 0</span> 時 <span class='sym'>x₁ = 3.5</span>；"
     "<span class='sym'>x₁ = 0</span> 時 <span class='sym'>x₂ = 3.5</span>。"
     "用直尺連線，然後標數字 3.5。</li>"
     "<li>用直尺畫 (2) <span class='sym'>2x₁ + x₂ = 5</span>：截距係 "
     "<span class='sym'>(2.5, 0)</span> 同 <span class='sym'>(0, 5)</span>。"
     "<strong>注意 5 超出紙幅就唔好畫 —— 改畫佢同 x₂ 軸嘅交點再延伸</strong>，"
     "只要畫到 3.5 就夠（可行域喺 3.5 以下）。</li>"
     "<li>用<strong>直尺</strong>畫 (3) <span class='sym'>x₁ + x₂ = 1</span>：截距 (1, 0) 同 (0, 1)。</li>"
     "<li>陰影：≤ 約束陰<strong>左下</strong>（原點側），≥ 約束陰<strong>右上</strong>。"
     "可行域 = 三者交集，係一個五邊形。</li>"
     "<li>用<strong>直尺</strong>畫目標函數線 <span class='sym'>6.5x₁ + 5x₂ = k</span>。"
     "畫法：先算 x₁ 截距 <span class='sym'>k/6.5</span>，例如 k = 20 → 截距 "
     "<span class='sym'>(3.08, 0)</span>；再搵第二點。"
     "<strong>技巧</strong>：令 <span class='sym'>x₁ = x₂ = t</span>，則 "
     "<span class='sym'>11.5t = k ⇒ t = k/11.5</span>，即係直線過 "
     "<span class='sym'>(t, t)</span> 呢條 45° 線，好易用尺畫。</li>"
     "<li>將目標線<strong>向右上平移</strong>（保持平行），"
     "直到最後一條仲掂到可行域 —— 嗰個接觸點就係 LP 最優點。</li>"
     "</ol>"
     "<p>計出嚟：最優點係 <span class='sym'>(1.5, 2)</span>，"
     "<span class='sym'>z̄ = 6.5(1.5) + 5(2) = 9.75 + 10 = 19.75</span>。</p>"
     "<p><strong>驗算（一定要寫落答案）</strong>："
     "<span class='sym'>2(1.5) + 2(2) = 7</span> 符合 貼緊 (1)；"
     "<span class='sym'>2(1.5) + 2 = 5</span> 符合 貼緊 (2)；"
     "<span class='sym'>1.5 + 2 = 3.5 ≥ 1</span> 符合 滿足 (3)。</p>"),
]) + r"""

""" + trap("""
<p style="margin:0">
LP0 嘅最優解 <span class='sym'>x₁ = 1.5</span> 係<strong>分數</strong> —— 呢個正正就係要分支定界嘅理由。
如果你畫嘅圖讀出 <span class='sym'>x₁ = 2</span>（即係搵咗整數點），
即係你畫錯咗，或者你做咗枚舉而唔係做咗 LP 鬆弛。
</p>
""") + r"""

""" + steps([
    ("第二步：分支 —— 揀第一個分數變數，加兩條互斥約束",
     "<p>LP0 嘅 <span class='sym'>x₁ = 1.5</span> 唔係整數，所以要分支。"
     "慣例係<strong>揀第一個出現分數嘅變數</strong>（呢度係 <span class='sym'>x₁</span>），"
     "分成 <span class='sym'>x₁ ≤ 1</span> 同 <span class='sym'>x₁ ≥ 2</span> 兩個子節點。</p>"
     "<p><strong>點解係 ≤ floor 同 ≥ ceil？</strong>"
     "因為 <span class='sym'>x₁</span> 係整數，<span class='sym'>1 &lt; x₁ &lt; 2</span> 之間冇整數，"
     "所以整數可行解一定喺 <span class='sym'>x₁ ≤ 1</span> 或者 <span class='sym'>x₁ ≥ 2</span>。"
     "兩個子節點嘅可行域<strong>加埋</strong>就等於原本嘅可行域 —— 冇漏。</p>"),
]) + r"""

""" + table("分支定界樹 — 每個節點嘅 LP 鬆弛（手畫圖 #1 至 #7）",
    ["節點", "附加約束", "LP 最優解", "z̄（界）", "動作"],
    [
        ["<strong>LP0</strong>", "—（根）", "(1.5, 2)", "19.75", "x₁ = 1.5 分數 → 分支 x₁"],
        ["<strong>LP1</strong>", "x₁ ≤ 1", "(1, 2.5)", "19.00", "x₂ = 2.5 分數 → 分支 x₂"],
        ["<strong>LP2</strong>", "x₁ ≥ 2", "(2, 1)", "18.00", "<strong>整數！</strong> 收入 incumbent z* = 18"],
        ["<strong>LP3</strong>", "x₁ ≤ 1, x₂ ≤ 2", "(1, 2)", "16.50", "整數；16.50 ≤ 18 → 測試 1 fathom"],
        ["<strong>LP4</strong>", "x₁ ≤ 1, x₂ ≥ 3", "(0.5, 3)", "18.25", "x₁ = 0.5 分數 → 分支 x₁"],
        ["<strong>LP5</strong>", "x₁ ≤ 0, x₂ ≥ 3", "(0, 3.5)", "17.50", "整數；17.50 ≤ 18 → 測試 1 fathom"],
        ["<strong>LP6</strong>", "x₁ ≤ 1, x₁ ≥ 1, x₂ ≥ 3", "<strong>不可行</strong>", "—", "<strong>測試 2 fathom</strong>（約束互相矛盾）"],
    ],
    aligns=["c", "l", "l", "r", "l"]) + r"""

""" + steps([
    ("第三步：逐個節點手畫圖（呢度就係嗰 6 張圖嘅來源）",
     "<p>每一張圖嘅畫法同 LP0 一樣 —— 同一個底圖（座標軸同三條約束線）"
     "<strong>重新畫一次</strong>，然後加返嗰個節點自己嘅額外約束線。</p>"
     "<p><strong>圖 #2（LP1：x₁ ≤ 1）</strong>：加一條垂直線 <span class='sym'>x₁ = 1</span>"
     "（截距 1 → 2 cm），可行域變成 x₁ 嗰邊。"
     "頂點喺 <span class='sym'>(1, 2.5)</span>：因為 <span class='sym'>x₁ = 1</span> 時 (1) 給 "
     "<span class='sym'>2 + 2x₂ ≤ 7 ⇒ x₂ ≤ 2.5</span>。"
     "<span class='sym'>z̄ = 6.5(1) + 5(2.5) = 6.5 + 12.5 = 19</span>。<strong>x₂ = 2.5 分數，要再分支。</strong></p>"
     "<p><strong>圖 #3（LP2：x₁ ≥ 2）</strong>：加 <span class='sym'>x₁ = 2</span> 垂直線，"
     "可行域喺右邊。頂點 <span class='sym'>(2, 1)</span>：<span class='sym'>2x₁ + x₂ ≤ 5</span> 變成 "
     "<span class='sym'>4 + x₂ ≤ 5 ⇒ x₂ ≤ 1</span>，而 <span class='sym'>x₁ + x₂ ≥ 1</span> 自動滿足。"
     "<span class='sym'>z̄ = 13 + 5 = 18</span>。<strong>兩個座標都係整數 → 測試 3：呢個節點完工，"
     "而且 z̄ = 18 就係新嘅 incumbent z* = 18。</strong></p>"
     "<p><strong>圖 #4（LP3：x₁ ≤ 1, x₂ ≤ 2）</strong>：加 <span class='sym'>x₁ = 1</span> 同 "
     "<span class='sym'>x₂ = 2</span> 兩條線。頂點 <span class='sym'>(1, 2)</span>。"
     "<span class='sym'>z̄ = 6.5 + 10 = 16.5</span>。<strong>整數，但 16.5 ≤ 18 → 測試 1 fathom 掉。</strong></p>"
     "<p><strong>圖 #5（LP4：x₁ ≤ 1, x₂ ≥ 3）</strong>：加 <span class='sym'>x₁ = 1</span> 同 "
     "<span class='sym'>x₂ = 3</span>。頂點 <span class='sym'>(0.5, 3)</span>："
     "<span class='sym'>x₂ = 3</span> 代入 (1) 得 <span class='sym'>2x₁ + 6 ≤ 7 ⇒ x₁ ≤ 0.5</span>。"
     "<span class='sym'>z̄ = 6.5(0.5) + 5(3) = 3.25 + 15 = 18.25</span>。<strong>x₁ = 0.5 分數 → 分支 x₁。</strong></p>"
     "<p><strong>圖 #6（LP5：x₁ ≤ 0, x₂ ≥ 3）</strong>：加 <span class='sym'>x₁ = 0</span> 同 "
     "<span class='sym'>x₂ = 3</span>。頂點 <span class='sym'>(0, 3.5)</span>："
     "<span class='sym'>x₁ = 0</span> 代入 (1) 得 <span class='sym'>2x₂ ≤ 7 ⇒ x₂ ≤ 3.5</span>。"
     "<span class='sym'>z̄ = 0 + 17.5 = 17.5</span>。<strong>整數，但 17.5 ≤ 18 → 測試 1 fathom。</strong></p>"
     "<p><strong>圖 #7（LP6：x₁ ≥ 1, x₂ ≥ 3）</strong>："
     "由 LP4 分支 <span class='sym'>x₁ ≥ 1</span>，再繼承 LP4 嘅 <span class='sym'>x₁ ≤ 1</span>。"
     "<strong>即係同時要 x₁ = 1</strong>。而 <span class='sym'>x₁ = 1</span> 代入 (1) 得 "
     "<span class='sym'>x₂ ≤ 2.5</span>，同 <span class='sym'>x₂ ≥ 3</span> 矛盾 —— "
     "<strong>可行域係空集，節點不可行 → 測試 2 fathom，唔使畫目標線。</strong></p>"),
]) + r"""

""" + trap("""
<p style="margin:0">
<strong>分支定界最常見嘅三個錯：</strong></p>
<ol style="margin:.5rem 0 0 1.1rem">
<li><strong>測試 3 之後唔返去重測試 1。</strong>LP2 令 incumbent 變成 18 之後，
    之前 LP1（界 19）同 LP4（界 18.25）仲未 fathom，要用新嘅 z* = 18 再套一次測試 1。
    LP4 嘅 18.25 &gt; 18 所以要繼續分支 —— 呢個位就係漏咗會錯嘅地方。</li>
<li><strong>畫圖時用咗唔同比例尺</strong>，或者將幾個節點嘅圖疊埋一張。</li>
<li><strong>目標函數線冇註明 Z 值</strong> —— 每條目標線都要寫“Z = 19.75”咁樣。</li>
</ol>
""") + r"""

""" + ans("""
<p style="margin:0"><strong>(b)</strong> 分支定界樹：</p>
<p class='sym' style="margin:.4rem 0">LP0 (1.5, 2; z̄=19.75)
&nbsp;├─ LP1 (x₁≤1): (1, 2.5; z̄=19) → 分支 x₂
│&nbsp;&nbsp;├─ LP3 (x₂≤2): (1, 2; z̄=16.5) → 整數，≤18，fathom
│&nbsp;&nbsp;└─ LP4 (x₂≥3): (0.5, 3; z̄=18.25) → 分支 x₁
│&nbsp;&nbsp;&nbsp;&nbsp;├─ LP5 (x₁≤0): (0, 3.5; z̄=17.5) → 整數，≤18，fathom
│&nbsp;&nbsp;&nbsp;&nbsp;└─ LP6 (x₁≥1): 不可行，fathom
└─ LP2 (x₁≥2): (2, 1; z̄=18) → 整數，incumbent z* = 18</p>
<p style="margin:.4rem 0 0">最優解 <span class='sym'>x* = (2, 1)</span>，
最優值 <span class='sym'>z* = 18</span> —— 同 (a) 一致。</p>
""") + r"""

""" + subhead("1.3", "第 2 題（50 分）— BIP 窮舉列舉與分支定界") + r"""

""" + note("題目", """
<p style="margin:0 0 .4rem">考慮二元整數規劃問題 (BIP₀)：</p>
<p class='sym' style="margin:0 0 .4rem">
Max z = 3x₁ + 3x₂ + 5x₃ − 2x₄ − x₅<br>
s.t.&nbsp; (1) x₁ + 2x₂ − 3x₄ − x₅ ≤ 0<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; (2) −15x₁ + 30x₂ − 35x₃ + 45x₄ + 45x₅ ≥ 50<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; xⱼ ∈ {0, 1}, j = 1,…,5
</p>
<p style="margin:0"><strong>(a) 25 分</strong> 窮舉列舉 &nbsp;·&nbsp;
<strong>(b) 25 分</strong> BIP 分支定界，LP 鬆弛<strong>用任何 LP 求解器</strong>做，
並附上電腦輸出（show the computer printouts）。</p>
""") + r"""

""" + steps([
    ("第一步：點解 (a) 要砌 32 行？",
     "<p>五個二元變數，每個有 0 同 1 兩個選擇，所以候選點有 "
     "<span class='sym'>2⁵ = 32</span> 個。<strong>全部都要列</strong>，唔可以只列可行嗰啲。</p>"
     "<p>砌表嘅捷徑：先由約束 (2) 睇邊啲變數一定要開。"
     "<span class='sym'>x₃</span> 嘅係數係 <strong>−35</strong>（負數）—— "
     "<strong>開咗 <span class='sym'>x₃</span> 會令 (2) 更難滿足</strong>，"
     "所以除非其他變數幫手，否則 <span class='sym'>x₃</span> 應該關咗。"
     "<span class='sym'>x₄</span>、<span class='sym'>x₅</span> 嘅係數係 +45，"
     "<strong>兩個都一定要開</strong>先有機會達到 50。</p>"
     "<p>逐行砌嘅時候，每行都計：<span class='sym'>(1)</span> 嘅左邊、"
     "<span class='sym'>(2)</span> 嘅左邊、可行定不可行、<span class='sym'>z</span> 值。</p>"),
]) + r"""

""" + table("BIP₀ 窮舉列舉表（全部 32 點）",
    ["(x₁,x₂,x₃,x₄,x₅)", "(1) LHS", "(2) LHS", "可行性", "z"],
    [
        ["0,0,0,0,0", "0 ≤ 0 符合", "0 &lt; 50 違例", "不可行 (2)", "0"],
        ["0,0,0,0,1", "−1 ≤ 0 符合", "45 &lt; 50 違例", "不可行 (2)", "−1"],
        ["0,0,0,1,0", "−3 ≤ 0 符合", "45 &lt; 50 違例", "不可行 (2)", "−2"],
        ["0,0,0,1,1", "−4 ≤ 0 符合", "90 ≥ 50 符合", "可行", "−3"],
        ["0,0,1,0,0", "0 ≤ 0 符合", "−35 &lt; 50 違例", "不可行 (2)", "5"],
        ["0,0,1,0,1", "−1 ≤ 0 符合", "10 &lt; 50 違例", "不可行 (2)", "4"],
        ["0,0,1,1,0", "−3 ≤ 0 符合", "10 &lt; 50 違例", "不可行 (2)", "3"],
        ["0,0,1,1,1", "−4 ≤ 0 符合", "55 ≥ 50 符合", "可行", "2"],
        ["0,1,0,0,0", "2 &gt; 0 違例", "30 &lt; 50 違例", "不可行 (1)(2)", "3"],
        ["0,1,0,0,1", "1 &gt; 0 違例", "75 ≥ 50 符合", "不可行 (1)", "2"],
        ["0,1,0,1,0", "−1 ≤ 0 符合", "75 ≥ 50 符合", "可行", "1"],
        ["0,1,0,1,1", "−2 ≤ 0 符合", "120 ≥ 50 符合", "可行", "0"],
        ["0,1,1,0,0", "2 &gt; 0 違例", "−5 &lt; 50 違例", "不可行 (1)(2)", "8"],
        ["0,1,1,0,1", "1 &gt; 0 違例", "40 &lt; 50 違例", "不可行 (1)(2)", "7"],
        ["0,1,1,1,0", "−1 ≤ 0 符合", "40 &lt; 50 違例", "不可行 (2)", "6"],
        ["0,1,1,1,1", "−2 ≤ 0 符合", "85 ≥ 50 符合", "可行", "5"],
        ["1,0,0,0,0", "1 &gt; 0 違例", "−15 &lt; 50 違例", "不可行 (1)(2)", "3"],
        ["1,0,0,0,1", "0 ≤ 0 符合", "30 &lt; 50 違例", "不可行 (2)", "2"],
        ["1,0,0,1,0", "−2 ≤ 0 符合", "30 &lt; 50 違例", "不可行 (2)", "1"],
        ["1,0,0,1,1", "−3 ≤ 0 符合", "75 ≥ 50 符合", "可行", "0"],
        ["1,0,1,0,0", "1 &gt; 0 違例", "−50 &lt; 50 違例", "不可行 (1)(2)", "8"],
        ["1,0,1,0,1", "0 ≤ 0 符合", "−5 &lt; 50 違例", "不可行 (2)", "7"],
        ["1,0,1,1,0", "−2 ≤ 0 符合", "−5 &lt; 50 違例", "不可行 (2)", "6"],
        ["1,0,1,1,1", "−3 ≤ 0 符合", "40 &lt; 50 違例", "不可行 (2)", "5"],
        ["1,1,0,0,0", "3 &gt; 0 違例", "15 &lt; 50 違例", "不可行 (1)(2)", "6"],
        ["1,1,0,0,1", "2 &gt; 0 違例", "60 ≥ 50 符合", "不可行 (1)", "5"],
        ["1,1,0,1,0", "0 ≤ 0 符合", "60 ≥ 50 符合", "可行", "4"],
        ["1,1,0,1,1", "−1 ≤ 0 符合", "105 ≥ 50 符合", "可行", "3"],
        ["1,1,1,0,0", "3 &gt; 0 違例", "−20 &lt; 50 違例", "不可行 (1)(2)", "11"],
        ["1,1,1,0,1", "2 &gt; 0 違例", "25 &lt; 50 違例", "不可行 (1)(2)", "10"],
        ["1,1,1,1,0", "0 ≤ 0 符合", "25 &lt; 50 違例", "不可行 (2)", "9"],
        ["1,1,1,1,1", "−1 ≤ 0 符合", "70 ≥ 50 符合", "<strong>可行</strong>", "<strong>8</strong>"],
    ],
    aligns=["l", "l", "l", "l", "r"]) + r"""

""" + steps([
    ("第二步：讀出答案",
     "<p>掃全表：32 個點入面得 <strong>9 個可行</strong>，z 值分別係 "
     "<span class='sym'>−3, 2, 1, 0, 5, 0, 4, 3, 8</span>。"
     "最大嘅係 <strong>8</strong>，喺 <span class='sym'>(1,1,1,1,1)</span>。</p>"
     "<p>驗算最優點：<span class='sym'>(1) 1 + 2 − 3 − 1 = −1 ≤ 0</span> 符合；"
     "<span class='sym'>(2) −15 + 30 − 35 + 45 + 45 = 70 ≥ 50</span> 符合；"
     "<span class='sym'>z = 3 + 3 + 5 − 2 − 1 = 8</span> 符合。</p>"
     "<p>注意 <span class='sym'>(1,1,1,1,0)</span> 嘅 z = 9 <strong>大過 8</strong>，"
     "但佢違反 (2)（25 &lt; 50），所以唔可行 —— 呢個就係窮舉列舉嘅陷阱所在。</p>"),
]) + r"""

""" + ans("""
<p style="margin:0"><strong>Q2(a)</strong> 最優解
<span class='sym'>(x₁,x₂,x₃,x₄,x₅) = (1,1,1,1,1)</span>，
最優值 <span class='sym'>z* = 8</span>（唯一解）。32 個候選點，其中 9 個可行。</p>
""") + r"""

""" + trap("""
<p style="margin:0">
第 2 題 (a) 最易錯嘅位：<strong>見到 z = 9、10、11 就當答案</strong>。
嗰幾個點全部違反約束 (2)（或者 (1)）。窮舉列舉嘅重點從來都唔係“搵到最大數”，
而係“搵到<strong>又大又可行</strong>嗰個”。
</p>
""") + r"""

""" + steps([
    ("第三步：(b) 分支定界 —— 每個節點用 LP 求解器解（附電腦輸出）",
     "<p>因為 (b) 明確講明“solve its LP relaxation by any LP solver "
     "(Show the computer printouts)”，所以<strong>唔使畫圖</strong> —— "
     "直接貼求解器輸出就得。但<strong>樹嘅結構同 fathoming 理由仍然要寫清楚</strong>。</p>"
     "<p>BIP 嘅 LP 鬆弛：把所有 <span class='sym'>xⱼ ∈ {0,1}</span> 放寬成 "
     "<span class='sym'>0 ≤ xⱼ ≤ 1</span>，其餘照舊。</p>"),
]) + r"""

""" + table("BIP₀ 分支定界樹",
    ["節點", "固定變數", "LP 最優解", "z̄（界）", "動作"],
    [
        ["<strong>BIP0</strong>", "—", "(1, 1, 1, 13/18, 5/6)", "8.7222", "x₄ 分數 → 分支 x₄"],
        ["<strong>BIP1</strong>", "x₄ = 0", "(0, 1/2, 2/7, 0, 1)", "1.9286", "1.9286 ≤ 8 → 測試 1 fathom"],
        ["<strong>BIP2</strong>", "x₄ = 1", "(1, 1, 1, 1, 5/9)", "8.4444", "x₅ 分數 → 分支 x₅"],
        ["<strong>BIP3</strong>", "x₄=1, x₅=0", "(1, 1, 2/7, 1, 0)", "5.4286", "5.4286 ≤ 8 → 測試 1 fathom"],
        ["<strong>BIP4</strong>", "x₄=1, x₅=1", "(1, 1, 1, 1, 1)", "8.0000", "<strong>整數！</strong> z* = 8"],
    ],
    aligns=["c", "l", "l", "r", "l"]) + r"""

""" + steps([
    ("第四步：點樣計 BIP0 個 LP 鬆弛（考場上唔淨係靠求解器，要識驗）",
     "<p>用 <span class='sym'>sympy</span> / <span class='sym'>scipy</span> 砌出 LP 表；"
     "如果用 Excel Solver 或者試算表（Excel Data → Solver → Simplex LP），"
     "記得截圖。</p>"
     "<p><strong>手驗 BIP0：</strong>因為 <span class='sym'>x₁ = x₂ = x₃ = 1</span> 幾肯定係啱嘅，"
     "令 <span class='sym'>x₁ = x₂ = x₃ = 1</span>，(2) 變成 "
     "<span class='sym'>−15 + 30 − 35 + 45x₄ + 45x₅ ≥ 50 ⇒ 45x₄ + 45x₅ ≥ 70</span>；"
     "(1) 變成 <span class='sym'>3 − 3x₄ − x₅ ≤ 0</span>。"
     "目標值 <span class='sym'>z = 11 − 2x₄ − x₅</span>。"
     "用 x₄ + x₅ = <span class='sym'>s</span> 做變數：<span class='sym'>z = 11 − 2x₄ − (s − x₄) = 11 − s − x₄</span>，"
     "所以<strong>想最大化就要令 s 同 x₄ 都細</strong>；但 (2) 要 "
     "<span class='sym'>45s ≥ 70 ⇒ s ≥ 70/45 = 14/9 ≈ 1.5556</span>。"
     "令 <span class='sym'>s = 14/9</span> 就要攞晒啲 x₄（因為 x₄ 扣得少啲），"
     "即 <span class='sym'>x₄ = 13/18</span>、<span class='sym'>x₅ = 5/6</span>。"
     "<span class='sym'>z = 3 + 3 + 5 − 2(13/18) − 5/6 = 11 − 13/9 − 5/6 = 157/18 ≈ 8.7222</span> 符合</p>"),
]) + r"""

""" + ans("""
<p style="margin:0"><strong>Q2(b)</strong> 分支定界樹：
<span class='sym'>BIP0 → {BIP1 (x₄=0), BIP2 (x₄=1)}</span>；
<span class='sym'>BIP2 → {BIP3 (x₅=0), BIP4 (x₅=1)}</span>。
最優解 <span class='sym'>(1,1,1,1,1)</span>，<span class='sym'>z* = 8</span>，
同 (a) 一致。附 LP 求解器輸出（printouts）。</p>
""") + r"""

""" + rule("作業一 · 點樣攞分 checklist") + r"""

""" + note("交稿前逐格打勾", """
<ul class="check" style="margin-bottom:0">
  <li><strong>(a) 上界寫清楚</strong>：由邊條約束推到 <span class='sym'>x₁ ≤ 2.5</span>、
      <span class='sym'>x₂ ≤ 3.5</span>，並寫出搜索盒有幾多個點。</li>
  <li><strong>(a) 表格完整</strong>：每一個候選點都有一行；唔可行嘅點寫明違反邊條約束。</li>
  <li><strong>(a) 答案三樣齊</strong>：最優點、最優值、係咪唯一解。</li>
  <li><strong>(b) 每個節點一整張方格紙</strong>，比例尺 <strong>2 cm = 1 單位</strong>。</li>
  <li><strong>(b) 用尺畫</strong>：約束邊界線同目標函數線都係直尺／三角尺畫出嚟。</li>
  <li><strong>(b) 目標線註明 Z 值</strong>（例如“Z = 19.75”）。</li>
  <li><strong>(b) 每個 LP 最優點都驗算過</strong>：逐條代入，話你知貼緊邊界線。</li>
  <li><strong>(b) 三個測試用齊，而且寫低理由</strong>。</li>
  <li><strong>(b) 測試 3 之後返去重測試 1</strong>（用新嘅 incumbent）。</li>
  <li><strong>(b) 樹畫得清楚</strong>：節點標號、附加約束、分支變數、fathom 原因。</li>
  <li><strong>Q2(b) 附電腦輸出</strong>（printouts）。</li>
  <li><strong>最後重讀一次題目</strong>：“Answer ALL questions”—— 兩題都要答。</li>
</ul>
""", "key") + r"""
"""

HW2 = r"""
<div class="rule">作業二 · 第 1 題（50 分）— 梯度、Hessian、靜止點</div>

<div class="spec">
  <p class="spec__t">題目原文（中文重述）</p>
  <p class='sym' style="margin:0.2rem 0 0.4rem">
    已知 f(x) ≡ f(x₁, x₂) = x₁² + x₁ cos(x₂)，其中 x = [x₁, x₂]<sup>T</sup>，
    x₁ ∈ ℝ，−2 &lt; x₂ &lt; 2（弧度）。
  </p>
  <dl>
    <dt>(a) 25 分</dt><dd>求梯度向量 <span class='sym'>∇f(x)</span>，並由此求 f(x) 嘅<strong>三個</strong>靜止點。</dd>
    <dt>(b) 25 分</dt><dd>求 Hessian 矩陣 <span class='sym'>∇²f(x)</span>，並由此判斷 (a) 嘅三個靜止點係咪嚴格局部極小點。</dd>
  </dl>
</div>

""" + subhead("2.1", "(a) 25 分 — 梯度與三個靜止點") + r"""

""" + steps([
    ("第一步：逐個變數求偏導數",
     "<p>梯度就係偏導數向量。逐個變數微分：</p>"
     "<p class='sym' style='margin:.5rem 0'>∂f/∂x₁ = 2x₁ + cos(x₂)</p>"
     "<p><strong>點解？</strong><span class='sym'>x₁²</span> 對 <span class='sym'>x₁</span> 微分得 "
     "<span class='sym'>2x₁</span>；<span class='sym'>x₁cos(x₂)</span> 對 <span class='sym'>x₁</span> "
     "微分，<span class='sym'>cos(x₂)</span> 當常數，得 <span class='sym'>cos(x₂)</span>。</p>"
     "<p class='sym' style='margin:.5rem 0'>∂f/∂x₂ = x₁ · (−sin(x₂)) = −x₁ sin(x₂)</p>"
     "<p><strong>點解？</strong><span class='sym'>x₁</span> 唔依賴 <span class='sym'>x₂</span>，"
     "所以 <span class='sym'>cos(x₂)</span> 對 <span class='sym'>x₂</span> 微分得 "
     "<span class='sym'>−sin(x₂)</span>，再乘 <span class='sym'>x₁</span>。</p>"
     "<p><strong>常見錯</strong>：漏咗個 <span class='sym'>x₁</span>（chain rule）。"
     "<span class='sym'>∂/∂x₂ [x₁ cos x₂] = x₁ · (−sin x₂)</span>，唔係 <span class='sym'>−sin x₂</span>。</p>"),
]) + r"""

""" + formula("梯度", """
∇f(x) = [ ∂f/∂x₁ , ∂f/∂x₂ ]<sup>T</sup> = [ 2x₁ + cos(x₂) , −x₁ sin(x₂) ]<sup>T</sup>
""", """
靜止點 = 令 <strong>所有</strong>偏導數同時等於零嘅點。
注意係“所有”，唔係“任何一個”。
""") + r"""

""" + steps([
    ("第二步：解聯立方程組 —— 逐個因式分解",
     "<p>静止點要滿足：</p>"
     "<p class='sym' style='margin:.5rem 0'>2x₁ + cos(x₂) = 0 &nbsp;&nbsp;(1)<br>"
     "−x₁ sin(x₂) = 0 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(2)</p>"
     "<p>由 (2) 入手，因為佢係<strong>乘積等於零</strong>，可以拆成兩個情況："
     "<span class='sym'>x₁ = 0</span> 或者 <span class='sym'>sin(x₂) = 0</span>。</p>"),
]) + r"""

""" + tabs([
    ("情況 A：x₁ = 0", r"""
<p>代返 (1)：<span class='sym'>2(0) + cos(x₂) = 0 ⇒ cos(x₂) = 0</span></p>
<p>所以 <span class='sym'>x₂ = π/2 + kπ</span>。要揀啲喺 <span class='sym'>(−2, 2)</span> 入面嘅：</p>
<ul style="margin:.4rem 0">
<li><span class='sym'>k = 0</span> → <span class='sym'>x₂ = π/2 ≈ 1.5708</span> 符合（喺 (−2, 2) 入面）</li>
<li><span class='sym'>k = −1</span> → <span class='sym'>x₂ = −π/2 ≈ −1.5708</span> 符合</li>
<li><span class='sym'>k = 1</span> → <span class='sym'>x₂ = 3π/2 ≈ 4.712</span> 違例（超出 2）</li>
<li><span class='sym'>k = −2</span> → <span class='sym'>x₂ = −3π/2 ≈ −4.712</span> 違例</li>
</ul>
<p><strong>所以情況 A 得出兩個點：</strong>
<span class='sym'>(0, π/2)</span> 同 <span class='sym'>(0, −π/2)</span>。</p>
<p class='sym' style="margin:.5rem 0">符合 檢查 π/2 ≈ 1.5708 &lt; 2，所以兩個都合法。</p>
"""),
    ("情況 B：sin(x₂) = 0", r"""
<p>即 <span class='sym'>x₂ = kπ</span>。喺 <span class='sym'>(−2, 2)</span> 入面只有
<span class='sym'>k = 0</span>，即 <span class='sym'>x₂ = 0</span>
（<span class='sym'>k = ±1</span> 會係 <span class='sym'>±π ≈ ±3.1416</span>，超出範圍）。</p>
<p>代返 (1)：<span class='sym'>2x₁ + cos(0) = 0 ⇒ 2x₁ + 1 = 0 ⇒ x₁ = −1/2</span></p>
<p><strong>所以情況 B 得出一個點：</strong><span class='sym'>(−1/2, 0)</span>。</p>
<p class='sym' style="margin:.5rem 0">符合 檢查：2(−1/2) + cos(0) = −1 + 1 = 0 符合；
−(−1/2)sin(0) = 0 符合</p>
"""),
    ("點解只有三個？", r"""
<p>兩個情況合埋：</p>
<ul style="margin:.4rem 0">
<li>情況 A（<span class='sym'>x₁ = 0</span>）：<span class='sym'>(0, π/2)</span>、<span class='sym'>(0, −π/2)</span></li>
<li>情況 B（<span class='sym'>sin x₂ = 0</span>）：<span class='sym'>(−1/2, 0)</span></li>
</ul>
<p>共 <strong>三個</strong>靜止點 —— 啱啱好同題目講嘅“three stationary points”對得上。
<strong>呢個係一個好嘅自查</strong>：如果自己計出嚟唔係三個，就一定有錯。</p>
<p>提提：兩個情況有重疊嘅可能（<span class='sym'>x₁ = 0</span> 同時
<span class='sym'>sin x₂ = 0</span>），但嗰時 <span class='sym'>x₂ = 0</span> 代入 (1) 得
<span class='sym'>1 = 0</span>，矛盾，所以冇重疊。</p>
"""),
]) + r"""

""" + ans("""
<p style="margin:0">(a) <span class='sym'>∇f(x) = [2x₁ + cos(x₂), −x₁ sin(x₂)]<sup>T</sup></span>。
三個靜止點：<span class='sym'>x<sup>a</sup> = (0, π/2)</span>、
<span class='sym'>x<sup>b</sup> = (0, −π/2)</span>、
<span class='sym'>x<sup>c</sup> = (−1/2, 0)</span>。</p>
""") + r"""

""" + subhead("2.2", "(b) 25 分 — Hessian 與嚴格局部極小點判別") + r"""

""" + steps([
    ("第一步：求 Hessian",
     "<p>Hessian 係梯度嘅 Jacobian 矩陣。逐個偏導再微一次：</p>"
     "<p class='sym' style='margin:.5rem 0'>∂²f/∂x₁² = ∂/∂x₁ [2x₁ + cos(x₂)] = 2<br>"
     "∂²f/∂x₁∂x₂ = ∂/∂x₂ [2x₁ + cos(x₂)] = −sin(x₂)<br>"
     "∂²f/∂x₂∂x₁ = ∂/∂x₁ [−x₁ sin(x₂)] = −sin(x₂)<br>"
     "∂²f/∂x₂² = ∂/∂x₂ [−x₁ sin(x₂)] = −x₁ cos(x₂)</p>"
     "<p><strong>點解？</strong>因為 f 嘅二階偏導連續（Hessian 對稱），"
     "<span class='sym'>∂²f/∂x₁∂x₂ = ∂²f/∂x₂∂x₁</span>，所以淨係計三個就得。</p>"),
]) + r"""

""" + formula("Hessian", """
∇²f(x) = [ 2 , −sin(x₂) ; −sin(x₂) , −x₁ cos(x₂) ]
""", """
用 Sylvester 準則判斷 2×2 對稱矩陣係咪正定（PD）：
<span class='sym'>Δ₁ = a₁₁ &gt; 0</span> 同 <span class='sym'>Δ₂ = det(A) &gt; 0</span>。
""") + r"""

""" + note("Sylvester 準則（要背）", """
<p style="margin:0">實對稱矩陣 <span class='sym'>A</span> 正定 ⟺ 所有<strong>首領主子式</strong>全正。
2×2 嘅話就兩個條件：</p>
<p class='sym' style="margin:.4rem 0">Δ₁ = a₁₁ &gt; 0 &nbsp;&nbsp;且&nbsp;&nbsp; Δ₂ = a₁₁a₂₂ − a₁₂² &gt; 0</p>
<p style="margin:.4rem 0 0">再配合：<strong>∇f = 0 且 Hessian 正定 ⇒ 嚴格局部極小點</strong>。</p>
""") + r"""

""" + steps([
    ("第二步：逐個靜止點做 Sylvester 測試",
     "<p><strong>點 1：</strong><span class='sym'>x<sup>a</sup> = (0, π/2)</span></p>"
     "<p class='sym' style='margin:.4rem 0'>sin(π/2) = 1, cos(π/2) = 0<br>"
     "∇²f(x<sup>a</sup>) = [ 2 , −1 ; −1 , 0 ]</p>"
     "<p class='sym' style='margin:.4rem 0'>Δ₁ = 2 &gt; 0 符合<br>"
     "Δ₂ = (2)(0) − (−1)² = −1 &lt; 0 違例</p>"
     "<p><strong>唔正定</strong>（其實係<strong>不改定</strong>，因為 determinant 為負）→ "
     "<strong>唔係嚴格局部極小點</strong>。</p>"
     "<p><strong>點 2：</strong><span class='sym'>x<sup>b</sup> = (0, −π/2)</span></p>"
     "<p class='sym' style='margin:.4rem 0'>sin(−π/2) = −1, cos(−π/2) = 0<br>"
     "∇²f(x<sup>b</sup>) = [ 2 , 1 ; 1 , 0 ]</p>"
     "<p class='sym' style='margin:.4rem 0'>Δ₁ = 2 &gt; 0 符合<br>"
     "Δ₂ = (2)(0) − (1)² = −1 &lt; 0 違例</p>"
     "<p><strong>唔正定 → 唔係嚴格局部極小點</strong>。</p>"
     "<p><strong>點 3：</strong><span class='sym'>x<sup>c</sup> = (−1/2, 0)</span></p>"
     "<p class='sym' style='margin:.4rem 0'>sin(0) = 0, cos(0) = 1<br>"
     "∇²f(x<sup>c</sup>) = [ 2 , 0 ; 0 , −(−1/2)(1) ] = [ 2 , 0 ; 0 , 1/2 ]</p>"
     "<p class='sym' style='margin:.4rem 0'>Δ₁ = 2 &gt; 0 符合<br>"
     "Δ₂ = (2)(1/2) − 0² = 1 &gt; 0 符合</p>"
     "<p><strong>正定 → 嚴格局部極小點</strong>。</p>"),
]) + r"""

""" + trap("""
<p style="margin:0">
<strong>只檢查 Δ₁ &gt; 0 就話“正定”係錯。</strong> Sylvester 準則要求<strong>所有</strong>首領主子式都正，
2×2 就要 Δ₁ 同 Δ₂ 都計。如果只寫 Δ₁ = 2 &gt; 0 就當正定，個 0 分就白白扣咗。
另外：<strong>determinant 為負 = 不定（indefinite）</strong>，唔係“半正定”。
</p>
""") + r"""

""" + ans("""
<p style="margin:0">(b) <span class='sym'>∇²f(x) = [2, −sin(x₂); −sin(x₂), −x₁cos(x₂)]</span>。
用 Sylvester 準則判斷：</p>
<ul style="margin:.4rem 0 0">
<li><span class='sym'>(0, π/2)</span>：Δ₁ = 2 &gt; 0，Δ₂ = −1 &lt; 0 → 不定，<strong>唔係</strong>嚴格局部極小點。</li>
<li><span class='sym'>(0, −π/2)</span>：Δ₁ = 2 &gt; 0，Δ₂ = −1 &lt; 0 → 不定，<strong>唔係</strong>嚴格局部極小點。</li>
<li><span class='sym'>(−1/2, 0)</span>：Δ₁ = 2 &gt; 0，Δ₂ = 1 &gt; 0 → 正定，<strong>係</strong>嚴格局部極小點。</li>
</ul>
<p style="margin:.4rem 0 0"><strong>結論：只有 <span class='sym'>x* = (−1/2, 0)<sup>T</sup></span>
係嚴格局部極小點。</strong></p>
""") + r"""

""" + rule("作業二 · 第 2 題（50 分）— 牛頓法") + r"""

""" + note("題目", """
<p style="margin:0 0 .4rem">已知 f(x) ≡ f(x₁, x₂) = (x₁² + 1)x₂ − ln(x₂)，
其中 x₁ ∈ ℝ，x₂ &gt; 0；並令 f(x) = +∞ 若 x₂ ≤ 0。
用<strong>牛頓法</strong>求潛在極小點 x*，初始點 <span class='sym'>x⁽⁰⁾ = [0.5, 0.5]<sup>T</sup></span>，
停止準則 <span class='sym'>‖∇f(x)‖ ≤ 0.1</span>。</p>
<p style="margin:0"><strong>題目要求</strong>：每一迭代 k 要列
<span class='sym'>x⁽ᵏ⁾</span>、<span class='sym'>f(x⁽ᵏ⁾)</span>、
<span class='sym'>∇f(x⁽ᵏ⁾)</span>、<span class='sym'>‖∇f(x⁽ᵏ⁾)‖</span>、
<span class='sym'>∇²f(x⁽ᵏ⁾)</span>、<strong>首領主子式</strong>、
<span class='sym'>[∇²f(x⁽ᵏ⁾)]⁻¹</span> 同 <span class='sym'>d<sub>N</sub>⁽ᵏ⁾</span>。
（計算過程唔使寫。）</p>
""") + r"""

""" + steps([
    ("第一步：寫出梯度同 Hessian",
     "<p class='sym' style='margin:.4rem 0'>∂f/∂x₁ = 2x₁x₂<br>"
     "∂f/∂x₂ = (x₁² + 1) − 1/x₂</p>"
     "<p><strong>點解？</strong><span class='sym'>x₁² + 1</span> 對 <span class='sym'>x₂</span> 微分係 0，"
     "所以 <span class='sym'>(x₁²+1)x₂</span> 對 <span class='sym'>x₂</span> 微分得 "
     "<span class='sym'>(x₁²+1)</span>；而 <span class='sym'>−ln(x₂)</span> 對 "
     "<span class='sym'>x₂</span> 微分得 <span class='sym'>−1/x₂</span>。</p>"
     "<p class='sym' style='margin:.6rem 0'>∂²f/∂x₁² = 2x₂<br>"
     "∂²f/∂x₁∂x₂ = 2x₁<br>"
     "∂²f/∂x₂² = 1/x₂²</p>"
     "<p><strong>注意</strong> <span class='sym'>∂²f/∂x₂² = 1/x₂²</span>（正數）"
     "—— 對角線兩格都正，Hessian 經常會正定。</p>"),
]) + r"""

""" + formula("牛頓法迭代式", """
d<sub>N</sub>⁽ᵏ⁾ = − [∇²f(x⁽ᵏ⁾)]<sup>−1</sup> ∇f(x⁽ᵏ⁾) &nbsp;&nbsp;&nbsp; x⁽ᵏ⁺¹⁾ = x⁽ᵏ⁾ + d<sub>N</sub>⁽ᵏ⁾
""", """
步長 <span class='sym'>α</span> 取 1 就算（呢度唔需要線搜索）。
每步都要檢查 Hessian 係咪正定 —— 唔正定就牛頓方向唔下降，要加修正。
""") + r"""

""" + steps([
    ("第二步：k = 0 —— 由 x⁽⁰⁾ = (0.5, 0.5) 起手",
     "<p class='sym' style='margin:.4rem 0'>f(0.5, 0.5) = (0.25 + 1)(0.5) − ln(0.5) = 0.625 + 0.6931 = 1.3181<br>"
     "∇f = [ 2(0.5)(0.5) , 0.25 + 1 − 1/0.5 ] = [ 0.5 , −0.75 ]<br>"
     "‖∇f‖ = √(0.5² + 0.75²) = √(0.25 + 0.5625) = √0.8125 = 0.9014 &gt; 0.1 違例 繼續</p>"
     "<p class='sym' style='margin:.5rem 0'>∇²f = [ 2(0.5) , 2(0.5) ; 2(0.5) , 1/0.5² ] = [ 1 , 1 ; 1 , 4 ]<br>"
     "Δ₁ = 1 &gt; 0 符合 &nbsp;&nbsp; Δ₂ = (1)(4) − (1)² = 3 &gt; 0 符合 → <strong>正定</strong></p>"
     "<p class='sym' style='margin:.5rem 0'>[∇²f]⁻¹ = (1/3)·[ 4 , −1 ; −1 , 1 ] = [ 4/3 , −1/3 ; −1/3 , 1/3 ]</p>"
     "<p class='sym' style='margin:.5rem 0'>d<sub>N</sub>⁽⁰⁾ = −[4/3, −1/3; −1/3, 1/3]·[0.5, −0.75]<br>"
     "&nbsp;&nbsp;&nbsp;= −[ 4/3(0.5) + (−1/3)(−0.75) , (−1/3)(0.5) + (1/3)(−0.75) ]<br>"
     "&nbsp;&nbsp;&nbsp;= −[ 0.6667 + 0.25 , −0.1667 − 0.25 ]<br>"
     "&nbsp;&nbsp;&nbsp;= −[ 0.9167 , −0.4167 ] = [ −0.9167 , 0.4167 ]</p>"
     "<p class='sym' style='margin:.5rem 0'>x⁽¹⁾ = [0.5, 0.5] + [−0.9167, 0.4167] = [ −0.4167 , 0.9167 ]</p>"),
]) + r"""

""" + table("牛頓法迭代表（Assignment 2 第 2 題）",
    ["k", "x⁽ᵏ⁾", "f(x⁽ᵏ⁾)", "∇f(x⁽ᵏ⁾)", "‖∇f‖", "Δ₁", "Δ₂", "d<sub>N</sub>⁽ᵏ⁾"],
    [
        ["0", "(0.5, 0.5)", "1.3181", "(0.5, −0.75)", "0.9014", "1", "3", "(−0.9167, 0.4167)"],
        ["1", "(−0.4167, 0.9167)", "1.1628", "(−0.7639, 0.0827)", "0.7684", "1.8333", "1.4874", "(0.5649, 0.3260)"],
        ["2", "(0.1482, 1.2427)", "1.0527", "(0.3683, 0.2173)", "0.4277", "2.4854", "1.5215", "(−0.1144, −0.2832)"],
        ["3", "<strong>(0.0338, 0.9596)</strong>", "1.0019", "(0.0648, −0.0410)", "<strong>0.0767 ≤ 0.1 符合</strong>", "1.9191", "2.0797", "(−0.0352, 0.0399)"],
    ],
    aligns=["c", "l", "r", "l", "r", "r", "r", "l"]) + r"""

""" + steps([
    ("第三步：k = 1, 2, 3 —— 逐個迭代",
     "<p><strong>k = 1：</strong>x⁽¹⁾ = (−0.4167, 0.9167)</p>"
     "<p class='sym' style='margin:.3rem 0'>f = (0.1736 + 1)(0.9167) − ln(0.9167) = 1.0764 + 0.0869 = 1.1628<br>"
     "∇f = [ 2(−0.4167)(0.9167) , 0.1736 + 1 − 1/0.9167 ] = [ −0.7639 , 0.0827 ]<br>"
     "‖∇f‖ = √(0.5835 + 0.0068) = √0.5903 = 0.7684 &gt; 0.1 違例<br>"
     "∇²f = [ 1.8333 , −0.8333 ; −0.8333 , 1.1901 ]，Δ₁ = 1.8333 &gt; 0，Δ₂ = 1.8333(1.1901) − 0.6944 = 1.4874 &gt; 0 → 正定<br>"
     "[∇²f]⁻¹ = [ 0.8001 , 0.5603 ; 0.5603 , 1.2326 ]<br>"
     "d<sub>N</sub>⁽¹⁾ = −[0.8001, 0.5603; 0.5603, 1.2326]·[−0.7639, 0.0827] = [ 0.5649 , 0.3260 ]<br>"
     "x⁽²⁾ = (−0.4167 + 0.5649, 0.9167 + 0.3260) = (0.1482, 1.2427)</p>"
     "<p><strong>k = 2：</strong>x⁽²⁾ = (0.1482, 1.2427)</p>"
     "<p class='sym' style='margin:.3rem 0'>f = (0.02197 + 1)(1.2427) − ln(1.2427) = 1.2700 − 0.2173 = 1.0527<br>"
     "∇f = [ 2(0.1482)(1.2427) , 0.02197 + 1 − 1/1.2427 ] = [ 0.3683 , 0.2173 ]<br>"
     "‖∇f‖ = √(0.1356 + 0.0472) = √0.1828 = 0.4277 &gt; 0.1 違例<br>"
     "∇²f = [ 2.4854 , 0.2964 ; 0.2964 , 0.6475 ]，Δ₁ = 2.4854 &gt; 0，Δ₂ = 1.5215 &gt; 0 → 正定<br>"
     "[∇²f]⁻¹ = [ 0.4256 , −0.1948 ; −0.1948 , 1.6335 ]<br>"
     "d<sub>N</sub>⁽²⁾ = −[0.4256, −0.1948; −0.1948, 1.6335]·[0.3683, 0.2173] = [ −0.1144 , −0.2832 ]<br>"
     "x⁽³⁾ = (0.1482 − 0.1144, 1.2427 − 0.2832) = (0.0338, 0.9596)</p>"
     "<p><strong>k = 3：</strong>x⁽³⁾ = (0.0338, 0.9596)</p>"
     "<p class='sym' style='margin:.3rem 0'>f = (0.001143 + 1)(0.9596) − ln(0.9596) = 0.9607 + 0.0412 = 1.0019<br>"
     "∇f = [ 2(0.0338)(0.9596) , 0.001143 + 1 − 1/0.9596 ] = [ 0.0648 , −0.0410 ]<br>"
     "‖∇f‖ = √(0.004199 + 0.001681) = √0.00588 = <strong>0.0767 ≤ 0.1 符合 停止</strong><br>"
     "∇²f = [ 1.9191 , 0.0675 ; 0.0675 , 1.0861 ]，Δ₁ = 1.9191 &gt; 0，Δ₂ = 2.0797 &gt; 0 → 正定</p>"),
]) + r"""

""" + trap("""
<p style="margin:0">
<strong>停止準則要檢查“之前”定“之後”。</strong>題目係用
<span class='sym'>x⁽ᵏ⁾</span> 計 <span class='sym'>‖∇f(x⁽ᵏ⁾)‖</span> 判斷，
所以應該<strong>先計 k = 3 嘅 ‖∇f‖ 發現 0.0767 ≤ 0.1，然後就停喺 x⁽³⁾</strong>，
<strong>唔好再計 x⁽⁴⁾</strong>。另外要寫低 <span class='sym'>d<sub>N</sub>⁽³⁾</span>
（就算唔會用到），因為題目逐項列明要交。
</p>
""") + r"""

""" + ans("""
<p style="margin:0"><strong>Q2</strong> 迭代 <strong>4 次</strong>（k = 0, 1, 2, 3）後停止。
潛在極小點
<span class='sym'>x* = x⁽³⁾ ≈ [0.0338, 0.9596]<sup>T</sup></span>，
<span class='sym'>f(x*) ≈ 1.0019</span>，
<span class='sym'>‖∇f(x⁽³⁾)‖ = 0.0767 ≤ 0.1</span>。
（真正嘅極小點係 <span class='sym'>(0, 1)</span>，<span class='sym'>f = 1</span>，
但按題目要求用停止準則，答案係 <span class='sym'>x⁽³⁾</span>。）</p>
""") + r"""

""" + rule("作業二 · 點樣攞分 checklist") + r"""

""" + note("交稿前逐格打勾", """
<ul class="check" style="margin-bottom:0">
  <li><strong>(a) 梯度兩個分量都對</strong>，特別係 ∂f/∂x₂ 有 <span class='sym'>x₁</span> 因子。</li>
  <li><strong>(a) 聯立方程組用“乘積為零”拆開</strong>，兩個情況都做齊。</li>
  <li><strong>(a) 記得檢查定義域</strong> <span class='sym'>−2 &lt; x₂ &lt; 2</span> —— 呢個係點解得三個點而唔係無限多個。</li>
  <li><strong>(a) 答案數目同題目對得上</strong>（三個）—— 唔對就一定有錯。</li>
  <li><strong>(b) Hessian 四格全部寫出</strong>，包括對角線同非對角線。</li>
  <li><strong>(b) Sylvester 準則兩個判別都做</strong>（Δ₁ 同 Δ₂）。</li>
  <li><strong>(b) 每個點都寫明結論</strong>（係 / 唔係嚴格局部極小點）。</li>
  <li><strong>Q2 逐項列齊</strong>：x⁽ᵏ⁾、f、∇f、‖∇f‖、∇²f、<strong>首領主子式</strong>、[∇²f]⁻¹、d<sub>N</sub>⁽ᵏ⁾。</li>
  <li><strong>Q2 寫明正定測試</strong>（Δ₁ &gt; 0, Δ₂ &gt; 0）。</li>
  <li><strong>Q2 指出 k = 3 停止</strong>，並寫低 ‖∇f‖ 嘅數值同 0.1 比較。</li>
  <li><strong>兩題都要答</strong>（“Answer ALL questions”）。</li>
</ul>
""", "key") + r"""
"""

HW3 = r"""
<div class="rule">作業三 · 第 1 題（50 分）— 等式約束：拉格朗日一階必要條件</div>

<div class="spec">
  <p class="spec__t">題目原文（中文重述）</p>
  <p class='sym' style="margin:0.2rem 0 0.4rem">
    考慮等式約束最優化問題：<br>
    &nbsp;&nbsp;Minimize f(x) = x₁³/3 + x₂²/2 − x₁x₂<br>
    &nbsp;&nbsp;subject to h(x) = x₁ + x₂ − 5 = 0, &nbsp; x = [x₁, x₂]<sup>T</sup> ∈ ℝ²
  </p>
  <dl>
    <dt>(a) 25 分</dt><dd>套用<strong>一階必要條件</strong>，求出問題<strong>所有</strong>局部極值點（潛在局部極小點）。</dd>
    <dt>(b) 25 分</dt><dd>驗證 (a) 得到嘅局部極值點係咪<strong>局部極小</strong>。</dd>
  </dl>
</div>

""" + note("呢一頁最重要嘅一件事：拉格朗日函數嘅正負號", """
<p style="margin:0 0 .6rem">呢門課（SEEM3440）用嘅慣例係
<span class='sym'><strong>L(x, λ) = f(x) + λ·h(x)</strong></span> ——
<strong>加號</strong>。2526 終期試官方解答亦係咁：</p>
<p class="sym sym--callout">
L(x, λ) = x₁² + e<sup>x₂</sup>x₂/(x₂+1) + λ(−x₁² + x₂ + 1)</p>
<p style="margin:0">如果你寫 <span class='sym'>L = f − λh</span>，符號會全部掉轉，
計出嚟 <span class='sym'>λ* = −1</span>（應該係 +1），
<strong>分就會冇晒</strong> —— 就算個點啱都一樣扣分。
所以第一步永遠係<strong>寫清楚你用嘅符號慣例</strong>。</p>
""", "warn") + r"""

""" + subhead("3.1", "(a) 25 分 — 逐步推導所有局部極值點") + r"""

""" + steps([
    ("第一步：寫出拉格朗日函數（用加號慣例）",
     "<p class='sym' style='margin:.4rem 0'>L(x, λ) = f(x) + λ·h(x) = x₁³/3 + x₂²/2 − x₁x₂ + λ(x₁ + x₂ − 5)</p>"
     "<p><strong>檢查點</strong>：<span class='sym'>λ</span> 嘅係數要<strong>逐項對應</strong> "
     "<span class='sym'>h(x)</span> 嘅每一項，唔好漏乘。"
     "呢度 <span class='sym'>h</span> 有三項，所以 <span class='sym'>λ</span> 就要乘 "
     "<span class='sym'>x₁ + x₂ − 5</span> 全部三項。</p>"
     "<p><strong>正則性</strong>：寫低 <span class='sym'>∇h(x) = [1, 1]<sup>T</sup> ≠ 0</span>，"
     "所以 LICQ（線性獨立約束資格）成立，"
     "<strong>拉格朗日乘子係有效嘅</strong>。呢句係評分點，官方批改亦都提。</p>"),
]) + r"""

""" + steps([
    ("第二步：寫出一階必要條件（三條方程）",
     "<p>一階必要條件 = 拉格朗日函數對<strong>每一個</strong>變數（包括 λ 本身）嘅偏導都等於零：</p>"
     "<p class='sym' style='margin:.5rem 0'>∂L/∂x₁ = (x₁)² − x₂ + λ = 0 &nbsp;&nbsp;&nbsp;(1)<br>"
     "∂L/∂x₂ = x₂ − x₁ + λ = 0 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(2)<br>"
     "∂L/∂λ = x₁ + x₂ − 5 = 0 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(3)</p>"
     "<p><strong>逐步微分，唔好跳</strong>：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><span class='sym'>∂L/∂x₁</span>：<span class='sym'>x₁³/3</span> → <span class='sym'>x₁²</span>；"
     "<span class='sym'>x₂²/2</span> → 0；<span class='sym'>−x₁x₂</span> → <span class='sym'>−x₂</span>；"
     "<span class='sym'>λx₁</span> → <span class='sym'>λ</span>。合埋就係 (1)。</li>"
     "<li><span class='sym'>∂L/∂x₂</span>：<span class='sym'>x₁³/3</span> → 0；"
     "<span class='sym'>x₂²/2</span> → <span class='sym'>x₂</span>；"
     "<span class='sym'>−x₁x₂</span> → <span class='sym'>−x₁</span>；"
     "<span class='sym'>λx₂</span> → <span class='sym'>λ</span>。合埋就係 (2)。</li>"
     "<li><span class='sym'>∂L/∂λ</span>：<span class='sym'>f</span> 冇 λ 所以得 0，"
     "<span class='sym'>λ(x₁+x₂−5)</span> → <span class='sym'>x₁ + x₂ − 5</span>。就係 (3)。</li>"
     "</ul>"
     "<p><strong>點解要 ∂L/∂λ = 0？</strong>因為 λ 本身就係一個變數，"
     "一階必要條件要求<strong>所有</strong>變數嘅偏導都係零。"
     "∂L/∂λ = 0 其實就係將約束函數還原返，所以 (3) 一定等於 <span class='sym'>h(x) = 0</span>。</p>"),
]) + r"""

""" + steps([
    ("第三步：消元 —— 由 (1)(2) 減，再代 (3)",
     "<p>(1) 減 (2)：</p>"
     "<p class='sym' style='margin:.4rem 0'>[(x₁)² − x₂ + λ] − [x₂ − x₁ + λ] = 0 − 0<br>"
     "(x₁)² − x₂ + λ − x₂ + x₁ − λ = 0<br>"
     "(x₁)² + x₁ − 2x₂ = 0</p>"
     "<p><strong>λ 自動消失</strong> —— 因為 (1) 同 (2) 都有 λ。"
     "呢個係最方便嘅消元方向。</p>"
     "<p>由 (3)：<span class='sym'>x₂ = 5 − x₁</span>，代入上面：</p>"
     "<p class='sym' style='margin:.4rem 0'>(x₁)² + x₁ − 2(5 − x₁) = 0<br>"
     "(x₁)² + x₁ − 10 + 2x₁ = 0<br>"
     "(x₁)² + 3x₁ − 10 = 0</p>"
     "<p><strong>因式分解</strong>：搵兩個數乘出 −10、相加等於 3 → 5 同 −2。</p>"
     "<p class='sym' style='margin:.4rem 0'>(x₁ − 2)(x₁ + 5) = 0<br>"
     "⟹ x₁ = 2 &nbsp;&nbsp;或者&nbsp;&nbsp; x₁ = −5</p>"),
]) + r"""

""" + steps([
    ("第四步：代回求 x₂ 同 λ",
     "<p><strong>情況 1：</strong><span class='sym'>x₁ = 2</span></p>"
     "<p class='sym' style='margin:.4rem 0'>由 (3)：x₂ = 5 − 2 = 3<br>"
     "由 (2)：x₂ − x₁ + λ = 0 ⇒ 3 − 2 + λ = 0 ⇒ λ = −1</p>"
     "<p><strong>情況 2：</strong><span class='sym'>x₁ = −5</span></p>"
     "<p class='sym' style='margin:.4rem 0'>由 (3)：x₂ = 5 − (−5) = 10<br>"
     "由 (2)：10 − (−5) + λ = 0 ⇒ 15 + λ = 0 ⇒ λ = −15</p>"
     "<p><strong>驗算（一定要寫）</strong>：將兩個點代返 (1)：</p>"
     "<p class='sym' style='margin:.4rem 0'>點 1：(2)² − 3 + (−1) = 4 − 3 − 1 = 0 符合<br>"
     "點 2：(−5)² − 10 + (−15) = 25 − 10 − 15 = 0 符合</p>"
     "<p>而且 <span class='sym'>x₁ + x₂ = 2 + 3 = 5</span> 符合；"
     "<span class='sym'>−5 + 10 = 5</span> 符合。</p>"),
]) + r"""

""" + table("所有候選局部極值點",
    ["點", "x₁", "x₂", "λ", "f(x)"],
    [
        ["<strong>x<sup>a</sup></strong>", "2", "3", "−1", "8/3 + 9/2 − 6 = 7/6 ≈ 1.1667"],
        ["<strong>x<sup>b</sup></strong>", "−5", "10", "−15", "−125/3 + 50 + 50 = 175/3 ≈ 58.3333"],
    ],
    aligns=["c", "r", "r", "r", "l"]) + r"""

""" + ans("""
<p style="margin:0">(a) 兩個局部極值點：
<span class='sym'>x<sup>a</sup> = [2, 3]<sup>T</sup>，λ<sup>a</sup> = −1</span>；
<span class='sym'>x<sup>b</sup> = [−5, 10]<sup>T</sup>，λ<sup>b</sup> = −15</span>。
（用 <span class='sym'>L = f + λh</span> 慣例。）</p>
""") + r"""

""" + subhead("3.2", "(b) 25 分 — 二階條件驗證") + r"""

""" + formula("二階條件（等式約束）", """
可行切方向 y 滿足 ∇h(x*)<sup>T</sup>y = 0<br>
必要條件（SONC）：y<sup>T</sup>∇²<sub>xx</sub>L y ≥ 0<br>
充分條件（SOSC）：y<sup>T</sup>∇²<sub>xx</sub>L y &gt; 0
""", """
只喺<strong>臨界方向</strong>（切方向）上做二階測試 —— 唔係將 Hessian 成體嚟測。
""") + r"""

""" + steps([
    ("第一步：求 Hessian",
     "<p class='sym' style='margin:.4rem 0'>∂²L/∂x₁² = 2x₁ &nbsp;&nbsp;（∂/∂x₁ [(x₁)²] = 2x₁）<br>"
     "∂²L/∂x₁∂x₂ = −1 &nbsp;&nbsp;&nbsp;&nbsp;（∂/∂x₂ [(x₁)² − x₂ + λ] = −1）<br>"
     "∂²L/∂x₂² = 1 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;（∂/∂x₂ [x₂] = 1）</p>"
     "<p class='sym' style='margin:.5rem 0'>∇²<sub>xx</sub>L(x, λ) = [ 2x₁ , −1 ; −1 , 1 ]</p>"
     "<p><strong>注意</strong>：Hessian <strong>唔會</strong>包含 λ —— "
     "因為 h 係線性函數，λ·h 嘅二階偏導係零。"
     "呢個令計算簡單好多。</p>"),
]) + r"""

""" + steps([
    ("第二步：搵臨界方向 y",
     "<p>可行切方向要滿足 <span class='sym'>∇h(x*)<sup>T</sup>y = 0</span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>∇h(x) = [1, 1]<sup>T</sup><br>"
     "[1, 1]·[y₁, y₂]<sup>T</sup> = y₁ + y₂ = 0<br>"
     "⟹ y₂ = −y₁</p>"
     "<p>即係所有臨界方向都係 <span class='sym'>y = [t, −t]<sup>T</sup></span>，"
     "<span class='sym'>t ≠ 0</span>。<strong>呢個只有一個自由度</strong>（因為有 1 條等式約束，"
     "2 個變數 → 2 − 1 = 1 個切方向）。</p>"),
]) + r"""

""" + steps([
    ("第三步：代入二次型",
     "<p class='sym' style='margin:.4rem 0'>y<sup>T</sup>∇²<sub>xx</sub>L y = [t, −t]·[ 2x₁ , −1 ; −1 , 1 ]·[t, −t]<sup>T</sup></p>"
     "<p>先計 <span class='sym'>H·y</span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>H·y = [ 2x₁·t + (−1)(−t) , (−1)t + 1(−t) ] = [ t(2x₁ + 1) , −2t ]</p>"
     "<p>再計 <span class='sym'>y<sup>T</sup>(Hy)</span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>= t·t(2x₁ + 1) + (−t)(−2t) = t²(2x₁ + 1) + 2t² = t²(2x₁ + 3)</p>"
     "<p>所以 <strong>二次型簡化成 <span class='sym'>t²(2x₁* + 3)</span></strong>。"
     "只要睇 <span class='sym'>2x₁* + 3</span> 嘅正負就得。</p>"),
]) + r"""

""" + steps([
    ("第四步：逐個點判別",
     "<p><strong>點 1：</strong><span class='sym'>x<sup>a</sup> = [2, 3]<sup>T</sup></span></p>"
     "<p class='sym' style='margin:.4rem 0'>2x₁ + 3 = 2(2) + 3 = 7 &gt; 0<br>"
     "⟹ y<sup>T</sup>∇²<sub>xx</sub>L y = 7t² &gt; 0（對所有 t ≠ 0）<br>"
     "⟹ <strong>二階充分條件成立 → x<sup>a</sup> 係嚴格局部極小點</strong> 符合</p>"
     "<p><strong>點 2：</strong><span class='sym'>x<sup>b</sup> = [−5, 10]<sup>T</sup></span></p>"
     "<p class='sym' style='margin:.4rem 0'>2x₁ + 3 = 2(−5) + 3 = −7 &lt; 0<br>"
     "⟹ y<sup>T</sup>∇²<sub>xx</sub>L y = −7t² &lt; 0（對所有 t ≠ 0）<br>"
     "⟹ <strong>二階必要條件（≥ 0）不成立 → x<sup>b</sup> 唔係局部極小點</strong> 違例</p>"
     "<p>事實上 <span class='sym'>−7t² &lt; 0</span> 表示沿約束方向 f <strong>下降</strong>，"
     "所以 <span class='sym'>x<sup>b</sup></span> 係<strong>嚴格局部極大點</strong>。</p>"),
]) + r"""

""" + trap("""
<p style="margin:0">
<strong>官方批改特別點名呢個錯：</strong>點 2 嗰行你應該寫
“二階<strong>必要</strong>條件 <span class='sym'>y<sup>T</sup>∇²L y ≥ 0</span> <strong>不成立</strong>”，
<strong>唔係</strong>寫“二階充分條件不成立”。</p>
<p style="margin:.5rem 0 0">記法：
<span class='sym'>≥ 0</span> 係<strong>必要</strong>（SONC），
<span class='sym'>&gt; 0</span> 係<strong>充分</strong>（SOSC）。
如果值係負，<strong>必要</strong>條件被推翻 —— 咁就肯定唔係極小點。</p>
""") + r"""

""" + ans("""
<p style="margin:0">(b) <span class='sym'>x<sup>a</sup> = [2, 3]<sup>T</sup></span>：
<span class='sym'>y<sup>T</sup>∇²<sub>xx</sub>L y = 7t² &gt; 0</span> → <strong>嚴格局部極小點</strong>。<br>
<span class='sym'>x<sup>b</sup> = [−5, 10]<sup>T</sup></span>：
<span class='sym'>y<sup>T</sup>∇²<sub>xx</sub>L y = −7t² &lt; 0</span> →
二階<strong>必要</strong>條件不成立 → <strong>唔係</strong>局部極小點（實為嚴格局部極大點）。<br>
<strong>結論：只有 <span class='sym'>[2, 3]<sup>T</sup></span> 係局部極小（嚴格）點。</strong></p>
""") + r"""

""" + rule("作業三 · 第 2 題（50 分）— 不等式約束：KKT 條件") + r"""

""" + note("題目", """
<p style="margin:0 0 .4rem">考慮不等式約束最優化問題：</p>
<p class='sym' style="margin:0 0 .4rem">
Minimize f(x) = x₁² + x₂²[ln(x₂)]²<br>
subject to g(x) = 2x₁² + 4x₂² − 1 ≤ 0<br>
x ∈ S = { [x₁, x₂]<sup>T</sup> : x₁ ∈ ℝ, x₂ &gt; 0 }
</p>
<p style="margin:0"><strong>(a) 25 分</strong> 套用一階必要條件，求<strong>所有</strong>局部極值點。
<strong>(b) 25 分</strong> 驗證係咪局部極小。</p>
""") + r"""

""" + steps([
    ("第一步：寫拉格朗日函數 + KKT 五條條件",
     "<p class='sym' style='margin:.4rem 0'>L(x, μ) = f(x) + μ·g(x) = x₁² + x₂²[ln(x₂)]² + μ(2x₁² + 4x₂² − 1)</p>"
     "<p>KKT 條件（<strong>五條</strong>，一條都唔可以漏）：</p>"
     "<p class='sym' style='margin:.5rem 0'>"
     "原始可行性：&nbsp; 2x₁² + 4x₂² − 1 ≤ 0 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(1)<br>"
     "對偶可行性：&nbsp; μ ≥ 0 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(2)<br>"
     "互補鬆弛：&nbsp; μ(2x₁² + 4x₂² − 1) = 0 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(3)<br>"
     "-stationarity：2x₁(1 + 2μ) = 0 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(4)<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2x₂ln(x₂)[ln(x₂)+1] + 8μx₂ = 0 &nbsp;(5)</p>"
     "<p><strong>點解 (4) 咁樣？</strong>"
     "<span class='sym'>∂L/∂x₁ = 2x₁ + μ·4x₁ = 2x₁(1 + 2μ)</span> —— "
     "留意 <span class='sym'>∂g/∂x₁ = 4x₁</span>，唔係 <span class='sym'>2x₁</span>。</p>"
     "<p><strong>點解 (5) 咁樣？</strong>"
     "<span class='sym'>f</span> 對 <span class='sym'>x₂</span> 嘅偏導要先用 chain rule："
     "<span class='sym'>∂/∂x₂ [x₂²(ln x₂)²] = 2x₂(ln x₂)² + x₂²·2ln(x₂)·(1/x₂) = 2x₂(ln x₂)² + 2x₂ ln(x₂)</span>，"
     "化簡 <span class='sym'>= 2x₂ln(x₂)[ln(x₂) + 1]</span>；"
     "再加 <span class='sym'>μ·8x₂</span>（因為 <span class='sym'>∂g/∂x₂ = 8x₂</span>）。</p>"),
]) + r"""

""" + steps([
    ("第二步：分情況 —— 用互補鬆弛 (3) 分“約束起作用”同“唔起作用”",
     "<p>互補鬆弛條件 <span class='sym'>μ·g(x) = 0</span> 話俾我哋聽："
     "<strong>唔可能兩個都唔係零</strong>。所以有兩個情況。</p>"),
]) + r"""

""" + tabs([
    ("情況 A：μ* = 0（約束唔起作用）", r"""
<p>由 (4)：<span class='sym'>2x₁(1 + 2·0) = 2x₁ = 0 ⇒ x₁ = 0</span></p>
<p>由 (5)：<span class='sym'>2x₂ln(x₂)[ln(x₂)+1] + 0 = 0</span></p>
<p class='sym' style="margin:.4rem 0">2x₂ln(x₂)[ln(x₂)+1] = 0</p>
<p>因為 <span class='sym'>x₂ &gt; 0</span>，所以 <span class='sym'>x₂ ≠ 0</span>，可以除以 <span class='sym'>2x₂</span>：</p>
<p class='sym' style="margin:.4rem 0">ln(x₂)[ln(x₂) + 1] = 0</p>
<p>兩個因式：</p>
<ul style="margin:.4rem 0">
<li><span class='sym'>ln(x₂) = 0 ⇒ x₂ = 1</span></li>
<li><span class='sym'>ln(x₂) + 1 = 0 ⇒ x₂ = e⁻¹ ≈ 0.3679</span></li>
</ul>
<p><strong>可行性檢查（唔好漏！）：</strong></p>
<ul style="margin:.4rem 0">
<li><span class='sym'>(0, 1)</span>：<span class='sym'>g = 2(0) + 4(1) − 1 = 3 &gt; 0</span> → <strong>違反 (1)，不可行，剔走</strong>。</li>
<li><span class='sym'>(0, e⁻¹)</span>：<span class='sym'>g = 4e⁻² − 1 = 4(0.1353) − 1 = 0.5413 − 1 = −0.4587 ≤ 0</span> → <strong>可行</strong> 符合</li>
</ul>
<p>所以情況 A 得一個候選點：</p>
<p class='sym' style="margin:.4rem 0">x<sup>a</sup> = [0, e⁻¹]<sup>T</sup>，μ<sup>a</sup> = 0</p>
"""),
    ("情況 B：g(x*) = 0（約束起作用）", r"""
<p>由 (1) 同 (3)：既然 <span class='sym'>g(x*) = 0</span>，我哋要搵 <span class='sym'>x₁, x₂</span> 令
<span class='sym'>2x₁² + 4x₂² = 1</span>，並且滿足 (4)(5) 同 <span class='sym'>μ ≥ 0</span>。</p>
<p>由 (4)：<span class='sym'>2x₁(1 + 2μ) = 0</span></p>
<p><strong>關鍵一步</strong>：因為 <span class='sym'>μ ≥ 0</span>（條件 (2)），所以
<span class='sym'>1 + 2μ ≥ 1 &gt; 0</span>，<strong>唔可能係零</strong>。
因此一定要 <span class='sym'>x₁ = 0</span>。</p>
<p>代返 (1) <span class='sym'>g(x*) = 0</span>：</p>
<p class='sym' style="margin:.4rem 0">2(0) + 4x₂² − 1 = 0 ⇒ 4x₂² = 1 ⇒ x₂ = 1/2</p>
<p>（<span class='sym'>x₂ &gt; 0</span>，所以淨係正根。）</p>
<p>代返 (5) 求 μ：</p>
<p class='sym' style="margin:.4rem 0">2(1/2)ln(1/2)[ln(1/2)+1] + 8μ(1/2) = 0<br>
ln(1/2)[ln(1/2)+1] + 4μ = 0<br>
4μ = −ln(1/2)[ln(1/2)+1]</p>
<p>用 <span class='sym'>ln(1/2) = −ln2 ≈ −0.6931</span>：</p>
<p class='sym' style="margin:.4rem 0">4μ = −(−0.6931)(−0.6931 + 1) = −(−0.6931)(0.3069) = 0.2127<br>
μ = 0.0532</p>
<p><strong>精確形式</strong>：</p>
<p class='sym' style="margin:.4rem 0">μ = −ln(1/2)[ln(1/2)+1]/4 = (ln2)(1 − ln2)/4 ≈ 0.0532 &gt; 0 符合</p>
<p>所以情況 B 得：</p>
<p class='sym' style="margin:.4rem 0">x<sup>b</sup> = [0, 1/2]<sup>T</sup>，μ<sup>b</sup> = (ln2)(1−ln2)/4 ≈ 0.0532</p>
<p><strong>檢查 μ ≥ 0</strong>：<span class='sym'>ln2 ≈ 0.6931 ∈ (0,1)</span>，所以
<span class='sym'>(1−ln2) &gt; 0</span>，<span class='sym'>μ &gt; 0</span> 符合 符合對偶可行性。</p>
"""),
]) + r"""

""" + ans("""
<p style="margin:0">(a) 兩個局部極值點：
<span class='sym'>x<sup>a</sup> = [0, e⁻¹]<sup>T</sup>，μ<sup>a</sup> = 0</span>；
<span class='sym'>x<sup>b</sup> = [0, 1/2]<sup>T</sup>，μ<sup>b</sup> = (ln2)(1−ln2)/4 ≈ 0.0532</span>。</p>
""") + r"""

""" + subhead("3.3", "(b) 25 分 — 二階驗證") + r"""

""" + steps([
    ("第一步：Hessian",
     "<p class='sym' style='margin:.4rem 0'>∂²L/∂x₁² = 2 + 4μ<br>"
     "∂²L/∂x₁∂x₂ = 0<br>"
     "∂²L/∂x₂² = 2[ln(x₂)]² + 6ln(x₂) + 2 + 8μ</p>"
     "<p><strong>點解 ∂²/∂x₂² 咁複雜？</strong>"
     "要對 <span class='sym'>2x₂(ln x₂)² + 2x₂ ln(x₂)</span> 再微分一次：</p>"
     "<p class='sym' style='margin:.4rem 0'>∂/∂x₂ [2x₂(ln x₂)²] = 2(ln x₂)² + 2x₂·2ln(x₂)/x₂ = 2(ln x₂)² + 4ln(x₂)<br>"
     "∂/∂x₂ [2x₂ ln(x₂)] = 2ln(x₂) + 2x₂·(1/x₂) = 2ln(x₂) + 2<br>"
     "合計 = 2(ln x₂)² + 4ln(x₂) + 2ln(x₂) + 2 = 2(ln x₂)² + 6ln(x₂) + 2 符合</p>"),
]) + r"""

""" + steps([
    ("第二步：逐個點判別",
     "<p><strong>點 a：</strong><span class='sym'>x<sup>a</sup> = [0, e⁻¹]<sup>T</sup></span>，<span class='sym'>μ = 0</span></p>"
     "<p class='sym' style='margin:.4rem 0'>ln(e⁻¹) = −1<br>"
     "∇²<sub>xx</sub>L = [ 2 , 0 ; 0 , 2(1) + 6(−1) + 2 + 0 ] = [ 2 , 0 ; 0 , −2 ]</p>"
     "<p><strong>約束唔起作用</strong>（<span class='sym'>g = −0.4587 &lt; 0</span>），"
     "所以<strong>冇臨界方向限制</strong> —— 任何方向都得。"
     "取 <span class='sym'>y = [0, 1]<sup>T</sup></span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>y<sup>T</sup>∇²<sub>xx</sub>L y = [0,1]·[0,−2]<sup>T</sup> = −2 &lt; 0</p>"
     "<p>二階必要條件（≥ 0）<strong>不成立</strong> → <strong>唔係局部極小點</strong> 違例"
     "（事實上係局部極大點。）</p>"
     "<p><strong>點 b：</strong><span class='sym'>x<sup>b</sup> = [0, 1/2]<sup>T</sup></span>，"
     "<span class='sym'>μ = (ln2)(1−ln2)/4</span></p>"
     "<p class='sym' style='margin:.4rem 0'>ln(1/2) = −ln2 ≈ −0.6931<br>"
     "2 + 4μ = 2 + 4(0.0532) = 2.2127<br>"
     "2(ln(1/2))² + 6ln(1/2) + 2 + 8μ = 2(0.4805) + 6(−0.6931) + 2 + 8(0.0532)<br>"
     "&nbsp;&nbsp;= 0.9610 − 4.1589 + 2 + 0.4254 = −0.7726</p>"
     "<p class='sym' style='margin:.4rem 0'>∇²<sub>xx</sub>L = [ 2.2127 , 0 ; 0 , −0.7726 ]</p>"
     "<p><strong>約束起作用</strong>（<span class='sym'>g = 0</span>），"
     "<span class='sym'>∇g(x<sup>b</sup>) = [4x₁, 8x₂]<sup>T</sup> = [0, 4]<sup>T</sup></span>。"
     "可行切方向要滿足：</p>"
     "<p class='sym' style='margin:.4rem 0'>[0, 4]·[y₁, y₂]<sup>T</sup> = 4y₂ = 0 ⇒ y₂ = 0<br>"
     "⟹ y = [t, 0]<sup>T</sup>，t ≠ 0</p>"
     "<p class='sym' style='margin:.4rem 0'>y<sup>T</sup>∇²<sub>xx</sub>L y = [t,0]·[2.2127t, 0]<sup>T</sup> = 2.2127t² &gt; 0 符合</p>"
     "<p>二階充分條件成立 → <strong>x<sup>b</sup> 係嚴格局部極小點</strong> 符合</p>"),
]) + r"""

""" + trap("""
<p style="margin:0">
<strong>點 a 嘅 Hessian 有個負數，唔代表有問題。</strong>
因為點 a 嘅約束唔起作用，臨界方向空間係<strong>全空間</strong>（2 維），
所以個負嘅 (2,2) entry 有份數 —— 結果係唔係極小點。
但點 b 嘅 (2,2) entry 雖然都係負（−0.7726），<strong>但無關痛癢</strong>，
因為切方向被迫 <span class='sym'>y₂ = 0</span>，個負數永遠乘唔到。
官方批改都明講呢點：“The negative (2,2) entry is harmless because y₂ = 0.”</p>
<p style="margin:.5rem 0 0"><strong>呢個就係點解二階測試只喺切方向做</strong> ——
如果將 Hessian 成體嚟測，會得出錯誤結論。</p>
""") + r"""

""" + ans("""
<p style="margin:0">(b) <span class='sym'>x<sup>a</sup> = [0, e⁻¹]<sup>T</sup></span>：
約束唔起作用，取 <span class='sym'>y = [0,1]<sup>T</sup></span> 得
<span class='sym'>y<sup>T</sup>∇²L y = −2 &lt; 0</span> → 二階必要條件不成立，
<strong>唔係</strong>局部極小點。<br>
<span class='sym'>x<sup>b</sup> = [0, 1/2]<sup>T</sup></span>：
切方向 <span class='sym'>y = [t, 0]<sup>T</sup></span>，
<span class='sym'>y<sup>T</sup>∇²L y = 2.2127t² &gt; 0</span> → 二階充分條件成立，
<strong>係嚴格局部極小點</strong>。<br>
<strong>結論：只有 <span class='sym'>[0, 1/2]<sup>T</sup></span> 係局部極小（嚴格）點。</strong></p>
""") + r"""

""" + rule("作業三 · 點樣攞分 checklist") + r"""

""" + note("交稿前逐格打勾", """
<ul class="check" style="margin-bottom:0">
  <li><strong>寫明 L = f + λh（加號）</strong> —— 呢門課嘅慣例。</li>
  <li><strong>寫低正則性</strong>：<span class='sym'>∇h = [1,1]<sup>T</sup> ≠ 0</span>（LICQ 成立）。</li>
  <li><strong>三條一階條件都寫</strong>：∂L/∂x₁、∂L/∂x₂、∂L/∂λ。</li>
  <li><strong>逐步微分過程</strong>（唔好只寫結果）。</li>
  <li><strong>消元步驟完整</strong>：點解 (1) 減 (2)？點解代 (3)？點解因式分解？</li>
  <li><strong>λ 都要算出嚟</strong>，唔淨係 x。</li>
  <li><strong>候選點代返驗算</strong>。</li>
  <li><strong>二階：先搵切方向</strong> <span class='sym'>y</span>（由 <span class='sym'>∇h(x*)<sup>T</sup>y = 0</span>），再計二次型。</li>
  <li><strong>“必要”同“充分”用啱</strong>：<span class='sym'>≥ 0</span> = 必要，<span class='sym'>&gt; 0</span> = 充分。</li>
  <li><strong>Q2：KKT 五條條件全寫</strong>，包括原始可行性、對偶可行性、互補鬆弛。</li>
  <li><strong>Q2：用互補鬆弛分兩個情況</strong>（μ = 0 / g = 0），兩個都要做。</li>
  <li><strong>Q2：可行性檢查唔好漏</strong>（<span class='sym'>(0,1)</span> 要剔走）。</li>
  <li><strong>Q2：記得檢查 μ ≥ 0</strong>，同 <span class='sym'>x₂ &gt; 0</span>。</li>
  <li><strong>Q2：約束唔起作用時用全空間做二階測試</strong>；起作用時用切方向。</li>
</ul>
""", "key") + r"""
"""

HW4 = r"""
<div class="rule">作業四 · 第 1 題（50 分）— 動態規劃：士多分配</div>

<div class="spec">
  <p class="spec__t">題目原文（中文重述）</p>
  <p style="margin:0.2rem 0 0.4rem">某連鎖店老闆買咗 <strong>5 箱</strong>新鮮士多。三間分店嘅預期銷售利潤分佈唔同，
  所以老闆想知點樣分配呢 5 箱去 3 間分店，令<strong>總期望利潤最大</strong>。
  行政上唔想拆箱（即每間分店分配到嘅箱數必須係整數），但可以一分都唔派。</p>
  <p style="margin:0 0 .4rem">下表係第 <span class='sym'>j</span> 間分店分配 <span class='sym'>x<sub>j</sub></span> 箱時嘅估計期望利潤
  <span class='sym'>p<sub>j</sub>(x<sub>j</sub>)</span>：</p>
</div>

""" + table("期望利潤表 p<sub>j</sub>(x<sub>j</sub>)",
    ["箱數 x<sub>j</sub>", "分店 1", "分店 2", "分店 3"],
    [
        ["0", "0", "0", "0"],
        ["1", "5", "6", "4"],
        ["2", "9", "11", "9"],
        ["3", "14", "15", "13"],
        ["4", "17", "19", "18"],
        ["5", "21", "22", "20"],
    ],
    aligns=["c", "r", "r", "r"]) + r"""

""" + subhead("4.1", "(a) 25 分 — 動態規劃建模") + r"""

""" + note("DP 六要素（課本 Ch.4 框架）", """
<p style="margin:0 0 .4rem">每一條 DP 題都要寫齊呢六樣，缺一樣都會扣分：</p>
<p class='sym' style="margin:.3rem 0"><strong>階段 (Stage)、狀態 (State)、決策 (Decision)、
轉移方程 (Transition)、遞推關係 (Recursive relation)、邊界條件 (Boundary condition)、目標 (Goal)</strong></p>
""") + r"""

""" + steps([
    ("第一步：階段 j 與狀態 y_j",
     "<p><strong>階段</strong> <span class='sym'>j</span> = 處理第 <span class='sym'>j</span> 間分店，"
     "<span class='sym'>j = 1, 2, 3</span>。</p>"
     "<p><strong>狀態</strong> <span class='sym'>y<sub>j</sub></span> = 喺開始分配第 <span class='sym'>j</span> 間分店時，"
     "<strong>仲有幾多箱未派</strong>（要派去分店 <span class='sym'>j, j+1, …, 3</span>）。"
     "<span class='sym'>y₁ = 5</span>，<span class='sym'>y<sub>j</sub> ∈ {0, 1, …, 5}</span>。</p>"
     "<p><strong>點解狀態唔可以用“仲剩幾多箱”而要用倒數 j？</strong>"
     "因為每間分店嘅利潤函數唔同，要由<strong>最後一間</strong>向前推，"
     "咁每一步嘅未來利潤只係一個數值（<span class='sym'>f*<sub>j+1</sub></span>），唔使記住之前點分。</p>"),
]) + r"""

""" + steps([
    ("第二步：決策與轉移方程",
     "<p><strong>決策</strong> <span class='sym'>x<sub>j</sub> ≡ x<sub>j</sub>(y<sub>j</sub>)</span> = 派去第 "
     "<span class='sym'>j</span> 間分店嘅箱數，<span class='sym'>x<sub>j</sub> ∈ {0, 1, …, y<sub>j</sub>}</span>。</p>"
     "<p><strong>轉移方程</strong>：</p>"
     "<p class='sym' style='margin:.4rem 0'>y<sub>j+1</sub> = y<sub>j</sub> − x<sub>j</sub></p>"
     "<p>即係“派走 <span class='sym'>x<sub>j</sub></span> 箱之後，剩低 <span class='sym'>y<sub>j</sub> − x<sub>j</sub></span> 箱"
     "去派後面嘅分店”。</p>"),
]) + r"""

""" + steps([
    ("第三步：遞推關係與邊界條件",
     "<p class='sym' style='margin:.4rem 0'>f<sub>j</sub>(y<sub>j</sub>, x<sub>j</sub>) = p<sub>j</sub>(x<sub>j</sub>) + f*<sub>j+1</sub>(y<sub>j</sub> − x<sub>j</sub>)<br>"
     "f*<sub>j</sub>(y<sub>j</sub>) = max<sub>0 ≤ x<sub>j</sub> ≤ y<sub>j</sub></sub> f<sub>j</sub>(y<sub>j</sub>, x<sub>j</sub>)</p>"
     "<p><strong>點解係 max？</strong>因為題目要求<strong>最大化</strong>期望利潤。"
     "（如果要最小化就改成 min —— 呢個係最容易寫錯嘅地方。）</p>"
     "<p><strong>邊界條件</strong>：最後一間分店派完就完：</p>"
     "<p class='sym' style='margin:.4rem 0'>f*<sub>3</sub>(y<sub>3</sub>) = p<sub>3</sub>(y<sub>3</sub>)，&nbsp; x*<sub>3</sub>(y<sub>3</sub>) = y<sub>3</sub></p>"
     "<p><strong>目標</strong>：<span class='sym'>f*<sub>1</sub>(5)</span>。</p>"),
]) + r"""

""" + subhead("4.2", "(b) 25 分 — 逐階段手算表") + r"""

""" + steps([
    ("階段 3（最後一間分店）：直接查表",
     "<p>因為只剩分店 3，冇其他選擇，所以 <span class='sym'>f*<sub>3</sub>(y<sub>3</sub>) = p<sub>3</sub>(y<sub>3</sub>)</span>：</p>"),
]) + r"""

""" + table("階段 3（分店 3）",
    ["y₃", "0", "1", "2", "3", "4", "5"],
    [
        ["f*₃(y₃)", "0", "4", "9", "13", "18", "20"],
        ["x*₃", "0", "1", "2", "3", "4", "5"],
    ],
    aligns=["l", "r", "r", "r", "r", "r", "r"]) + r"""

""" + steps([
    ("階段 2（分店 2）：逐格計 max",
     "<p>公式：<span class='sym'>f<sub>2</sub>(y<sub>2</sub>, x<sub>2</sub>) = p<sub>2</sub>(x<sub>2</sub>) + f*<sub>3</sub>(y<sub>2</sub> − x<sub>2</sub>)</span></p>"
     "<p><strong>逐行做（寫低計數過程，唔好只寫答案）</strong>：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><span class='sym'>y₂ = 1</span>：<span class='sym'>x₂=0</span> → "
     "<span class='sym'>p₂(0) + f*₃(1) = 0 + 4 = 4</span>；"
     "<span class='sym'>x₂=1</span> → <span class='sym'>p₂(1) + f*₃(0) = 6 + 0 = 6</span>。"
     "max = 6，<span class='sym'>x*₂ = 1</span>。</li>"
     "<li><span class='sym'>y₂ = 2</span>：<span class='sym'>x₂=0</span> → "
     "<span class='sym'>0 + 9 = 9</span>；<span class='sym'>x₂=1</span> → "
     "<span class='sym'>6 + 4 = 10</span>；<span class='sym'>x₂=2</span> → "
     "<span class='sym'>11 + 0 = 11</span>。max = 11，<span class='sym'>x*₂ = 2</span>。</li>"
     "<li><span class='sym'>y₂ = 3</span>：<span class='sym'>0+13=13</span>；"
     "<span class='sym'>6+9=15</span>；<span class='sym'>11+4=15</span>；"
     "<span class='sym'>15+0=15</span>。max = 15，<span class='sym'>x*₂ ∈ {1, 2, 3}</span>。</li>"
     "<li><span class='sym'>y₂ = 4</span>：<span class='sym'>0+18=18</span>；"
     "<span class='sym'>6+13=19</span>；<span class='sym'>11+9=20</span>；"
     "<span class='sym'>15+4=19</span>；<span class='sym'>19+0=19</span>。max = 20，<span class='sym'>x*₂ = 2</span>。</li>"
     "<li><span class='sym'>y₂ = 5</span>：<span class='sym'>0+20=20</span>；"
     "<span class='sym'>6+18=24</span>；<span class='sym'>11+13=24</span>；"
     "<span class='sym'>15+9=24</span>；<span class='sym'>19+4=23</span>；"
     "<span class='sym'>22+0=22</span>。max = 24，<span class='sym'>x*₂ ∈ {1, 2, 3}</span>。</li>"
     "</ul>"),
]) + r"""

""" + table("階段 2（分店 2）",
    ["y₂", "x₂=0", "x₂=1", "x₂=2", "x₂=3", "x₂=4", "x₂=5", "f*₂(y₂)", "x*₂"],
    [
        ["0", "0", "–", "–", "–", "–", "–", "<strong>0</strong>", "0"],
        ["1", "4", "6", "–", "–", "–", "–", "<strong>6</strong>", "1"],
        ["2", "9", "10", "11", "–", "–", "–", "<strong>11</strong>", "2"],
        ["3", "13", "15", "15", "15", "–", "–", "<strong>15</strong>", "1, 2, 3"],
        ["4", "18", "19", "20", "19", "19", "–", "<strong>20</strong>", "2"],
        ["5", "20", "24", "24", "24", "23", "22", "<strong>24</strong>", "1, 2, 3"],
    ],
    aligns=["l", "r", "r", "r", "r", "r", "r", "r", "l"]) + r"""

""" + steps([
    ("階段 1（分店 1）：y₁ = 5",
     "<p class='sym' style='margin:.4rem 0'>f<sub>1</sub>(5, x<sub>1</sub>) = p<sub>1</sub>(x<sub>1</sub>) + f*<sub>2</sub>(5 − x<sub>1</sub>)</p>"
     "<p>逐個 <span class='sym'>x₁</span> 計：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><span class='sym'>x₁=0</span>：<span class='sym'>0 + f*₂(5) = 0 + 24 = 24</span></li>"
     "<li><span class='sym'>x₁=1</span>：<span class='sym'>5 + f*₂(4) = 5 + 20 = <strong>25</strong></span></li>"
     "<li><span class='sym'>x₁=2</span>：<span class='sym'>9 + f*₂(3) = 9 + 15 = 24</span></li>"
     "<li><span class='sym'>x₁=3</span>：<span class='sym'>14 + f*₂(2) = 14 + 11 = <strong>25</strong></span></li>"
     "<li><span class='sym'>x₁=4</span>：<span class='sym'>17 + f*₂(1) = 17 + 6 = 23</span></li>"
     "<li><span class='sym'>x₁=5</span>：<span class='sym'>21 + f*₂(0) = 21 + 0 = 21</span></li>"
     "</ul>"),
]) + r"""

""" + table("階段 1（分店 1），y₁ = 5",
    ["x₁", "0", "1", "2", "3", "4", "5"],
    [
        ["p₁(x₁)", "0", "5", "9", "14", "17", "21"],
        ["f*₂(5−x₁)", "24", "20", "15", "11", "6", "0"],
        ["f₁(5, x₁)", "24", "<strong>25</strong>", "24", "<strong>25</strong>", "23", "21"],
    ],
    aligns=["l", "r", "r", "r", "r", "r", "r"]) + r"""

""" + steps([
    ("回溯（backtrack）搵出實際分配",
     "<p>由 <span class='sym'>x*₁ = 1</span> 開始跟住行：</p>"
     "<p class='sym' style='margin:.4rem 0'>y₁ = 5 → x*₁ = 1 → y₂ = 5 − 1 = 4<br>"
     "y₂ = 4 → x*₂ = 2 → y₃ = 4 − 2 = 2<br>"
     "y₃ = 2 → x*₃ = 2 → y₄ = 2 − 2 = 0 符合（全部派完）</p>"
     "<p>所以分配係 <strong>分店 1 得 1 箱、分店 2 得 2 箱、分店 3 得 2 箱</strong>，"
     "期望利潤 <span class='sym'>5 + 11 + 9 = 25</span>。</p>"
     "<p><strong>另一個最優解</strong>：<span class='sym'>x*₁ = 3</span> → "
     "<span class='sym'>y₂ = 2</span> → <span class='sym'>x*₂ = 2</span> → "
     "<span class='sym'>y₃ = 0</span> → <span class='sym'>x*₃ = 0</span>，"
     "利潤 <span class='sym'>14 + 11 + 0 = 25</span>。兩者都係最優，寫一個就得。</p>"),
]) + r"""

""" + ans("""
<p style="margin:0">最大總期望利潤 <span class='sym'>f*<sub>1</sub>(5) = 25</span>。
分配：<strong>分店 1 → 1 箱，分店 2 → 2 箱，分店 3 → 2 箱</strong>
（另一最優解：3 / 2 / 0）。</p>
""") + r"""

""" + trap("""
<p style="margin:0">
<strong>三個常見錯誤：</strong></p>
<ul style="margin:.4rem 0 0">
<li>遞推關係寫成 <span class='sym'>min</span>（最大化問題寫 min）。</li>
<li>階段 3 嘅 <span class='sym'>f*₃(0)</span> 寫成 <span class='sym'>p₃(0) = 0</span> 咁就啱，
  但 <span class='sym'>x*₃</span> 唔好漏寫 —— 評分會睇策略表。</li>
<li>只寫“最大利潤 = 25”而<strong>冇寫實際分配</strong>。題目問嘅係“幾多箱分配去每間分店”，
  所以一定要跟住表格回溯出 <span class='sym'>(x₁, x₂, x₃)</span>。</li>
</ul>
""") + r"""

""" + rule("作業四 · 第 2 題（50 分）— 動態規劃：投資策略") + r"""

""" + note("題目", """
<p style="margin:0 0 .4rem">你有 <strong>1 萬美元</strong>可投資，未來 3 年每年年初最多可以將
<strong>其中 1 萬美元</strong>投喺 A 或 B 其中一個投資（或者唔投資）。</p>
<ul style="margin:.3rem 0 .5rem">
<li><strong>投資 A</strong>：以機率 <span class='sym'>0.25</span> 全數蝕晒；以機率 <span class='sym'>0.75</span>
年尾拎返 <strong>2 萬美元</strong>（即賺 1 萬）。</li>
<li><strong>投資 B</strong>：以機率 <span class='sym'>0.9</span> 年尾拎返 <strong>1 萬美元</strong>（打和）；
以機率 <span class='sym'>0.1</span> 年尾拎返 <strong>2 萬美元</strong>。</li>
</ul>
<p style="margin:0">多出嚟嘅錢閒置。用 DP 搵出令“3 年後至少有 2 萬美元”嘅機率最大嘅投資策略。</p>
""") + r"""

""" + steps([
    ("第一步：狀態設計 —— 用『以萬為單位』",
     "<p><strong>階段</strong> <span class='sym'>t</span> = 第 <span class='sym'>t</span> 年，"
     "<span class='sym'>t = 1, 2, 3</span>（階段 4 = 第 3 年年尾）。</p>"
     "<p><strong>狀態</strong> <span class='sym'>y<sub>t</sub></span> = 第 <span class='sym'>t</span> 年年初持有嘅錢，"
     "以 1 萬美元為單位。<span class='sym'>y₁ = 1</span>。</p>"
     "<p><strong>點解要用單位而唔係元？</strong>因為狀態數目會細好多 —— "
     "由 1 萬到 5 萬只有 5 個狀態，DP 表畫得落。"
     "呢個係概率 DP 嘅標準技巧。</p>"
     "<p>每年最多派 1 單位出去，所以 <span class='sym'>y<sub>t</sub></span> 最多由 "
     "<span class='sym'>y₁ + 3 = 4</span>，即 <span class='sym'>y<sub>t</sub> ∈ {0, 1, 2, 3, 4}</span>。</p>"),
]) + r"""

""" + steps([
    ("第二步：決策與隨機轉移",
     "<p><strong>決策</strong> <span class='sym'>x<sub>t</sub> ∈ {A, B, N}</span>，"
     "其中 <span class='sym'>N</span> = 唔投資（錢閒置）。"
     "<strong>A 同 B 只喺 <span class='sym'>y<sub>t</sub> ≥ 1</span> 時可行</strong>（要有 1 萬先投得）。</p>"
     "<p><strong>轉移</strong>（<span class='sym'>y</span> 以萬為單位）：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><span class='sym'>x<sub>t</sub> = A</span>：<span class='sym'>y<sub>t+1</sub> = y<sub>t</sub> + 1</span>（機率 0.75，"
     "攞返 2 萬）；<span class='sym'>y<sub>t+1</sub> = y<sub>t</sub> − 1</span>（機率 0.25，蝕晒）。</li>"
     "<li><span class='sym'>x<sub>t</sub> = B</span>：<span class='sym'>y<sub>t+1</sub> = y<sub>t</sub> + 1</span>（機率 0.1，"
     "攞返 2 萬）；<span class='sym'>y<sub>t+1</sub> = y<sub>t</sub></span>（機率 0.9，攞返 1 萬）。</li>"
     "<li><span class='sym'>x<sub>t</sub> = N</span>：<span class='sym'>y<sub>t+1</sub> = y<sub>t</sub></span>（機率 1）。</li>"
     "</ul>"),
]) + r"""

""" + steps([
    ("第三步：遞推關係同邊界條件",
     "<p class='sym' style='margin:.4rem 0'>f<sub>t</sub>(y<sub>t</sub>, A) = 0.75 f*<sub>t+1</sub>(y<sub>t</sub> + 1) + 0.25 f*<sub>t+1</sub>(y<sub>t</sub> − 1)<br>"
     "f<sub>t</sub>(y<sub>t</sub>, B) = 0.10 f*<sub>t+1</sub>(y<sub>t</sub> + 1) + 0.90 f*<sub>t+1</sub>(y<sub>t</sub>)<br>"
     "f<sub>t</sub>(y<sub>t</sub>, N) = f*<sub>t+1</sub>(y<sub>t</sub>)<br>"
     "f*<sub>t</sub>(y<sub>t</sub>) = max<sub>x<sub>t</sub></sub> f<sub>t</sub>(y<sub>t</sub>, x<sub>t</sub>)</p>"
     "<p><strong>邊界條件</strong>：目標係“3 年後至少有 2 萬”，即 "
     "<span class='sym'>y₄ ≥ 2</span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>f*<sub>4</sub>(y<sub>4</sub>) = 1（若 y₄ ≥ 2）；0（若 y₄ &lt; 2）</p>"
     "<p><strong>目標</strong>：<span class='sym'>f*<sub>1</sub>(1)</span>。</p>"),
]) + r"""

""" + subhead("4.3", "(b) 25 分 — 逐年倒推表") + r"""

""" + steps([
    ("階段 3（第 3 年）",
     "<p>逐格計，例如 <span class='sym'>y₃ = 1</span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>f₃(1, A) = 0.75 f*₄(2) + 0.25 f*₄(0) = 0.75(1) + 0.25(0) = 0.75<br>"
     "f₃(1, B) = 0.10 f*₄(2) + 0.90 f*₄(1) = 0.10(1) + 0.90(0) = 0.10<br>"
     "f₃(1, N) = f*₄(1) = 0<br>"
     "⟹ f*₃(1) = 0.75，x*₃ = A</p>"
     "<p>其餘各格同理：</p>"),
]) + r"""

""" + table("階段 3（第 3 年）",
    ["y₃", "f₃(·, A)", "f₃(·, B)", "f₃(·, N)", "f*₃(y₃)", "x*₃"],
    [
        ["0", "–", "–", "0", "<strong>0</strong>", "N"],
        ["1", "0.75", "0.10", "0", "<strong>0.75</strong>", "A"],
        ["2", "0.75", "1", "1", "<strong>1</strong>", "B 或 N"],
        ["3", "1", "1", "1", "<strong>1</strong>", "A, B, N"],
        ["4", "1", "1", "1", "<strong>1</strong>", "A, B, N"],
    ],
    aligns=["l", "r", "r", "r", "r", "l"]) + r"""

""" + steps([
    ("階段 2（第 2 年）",
     "<p>例如 <span class='sym'>y₂ = 1</span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>f₂(1, A) = 0.75 f*₃(2) + 0.25 f*₃(0) = 0.75(1) + 0.25(0) = 0.75<br>"
     "f₂(1, B) = 0.10 f*₃(2) + 0.90 f*₃(1) = 0.10(1) + 0.90(0.75) = 0.10 + 0.675 = 0.775<br>"
     "f₂(1, N) = f*₃(1) = 0.75<br>"
     "⟹ f*₂(1) = 0.775，x*₂ = B</p>"),
]) + r"""

""" + table("階段 2（第 2 年）",
    ["y₂", "f₂(·, A)", "f₂(·, B)", "f₂(·, N)", "f*₂(y₂)", "x*₂"],
    [
        ["0", "–", "–", "0", "<strong>0</strong>", "N"],
        ["1", "0.75", "0.775", "0.75", "<strong>0.775</strong>", "B"],
        ["2", "0.9375", "1", "1", "<strong>1</strong>", "B 或 N"],
        ["3", "1", "1", "1", "<strong>1</strong>", "A, B, N"],
        ["4", "1", "1", "1", "<strong>1</strong>", "A, B, N"],
    ],
    aligns=["l", "r", "r", "r", "r", "l"]) + r"""

""" + steps([
    ("階段 1（第 1 年），y₁ = 1",
     "<p class='sym' style='margin:.4rem 0'>f₁(1, A) = 0.75 f*₂(2) + 0.25 f*₂(0) = 0.75(1) + 0.25(0) = 0.75<br>"
     "f₁(1, B) = 0.10 f*₂(2) + 0.90 f*₂(1) = 0.10(1) + 0.90(0.775) = 0.10 + 0.6975 = <strong>0.7975</strong><br>"
     "f₁(1, N) = f*₂(1) = 0.775<br>"
     "⟹ f*₁(1) = 0.7975，x*₁ = B</p>"),
]) + r"""

""" + table("階段 1（第 1 年），y₁ = 1",
    ["x₁", "A", "B", "N"],
    [["f₁(1, x₁)", "0.75", "<strong>0.7975</strong>", "0.775"]],
    aligns=["l", "r", "r", "r"]) + r"""

""" + steps([
    ("回溯投資策略 + 獨立驗算",
     "<p><strong>策略</strong>（狀態 = 該年年初持有幾多萬）：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li>第 1 年、持有 <span class='sym'>1</span> 萬 → 投 <strong>B</strong>。</li>"
     "<li>第 2 年、持有 <span class='sym'>1</span> 萬 → 投 <strong>B</strong>；持有 <span class='sym'>2</span> 萬或以上 → 唔投（或投 B）。</li>"
     "<li>第 3 年、持有 <span class='sym'>1</span> 萬 → 投 <strong>A</strong>；持有 <span class='sym'>2</span> 萬或以上 → 唔投（或投 B）。</li>"
     "</ul>"
     "<p><strong>用概率直接驗算</strong>（呢個係好嘅自查）：</p>"
     "<p class='sym' style='margin:.4rem 0'>"
     "P(達標) = P(B 失敗, B 失敗, A 成功) + P(B 失敗, B 成功) + P(B 成功)<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;= 0.9 × 0.9 × 0.75 + 0.9 × 0.1 + 0.1<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;= 0.6075 + 0.09 + 0.1 = <strong>0.7975</strong> 符合</p>"
     "<p>解讀：第 1、2 年都投 B 而 B“打和”（各 0.9），"
     "然後第 3 年投 A 成功（0.75）→ 0.6075；"
     "或者第 2 年 B 成功（0.1）而家已經有 2 萬 → 0.09；"
     "又或者第 1 年 B 就成功（0.1）→ 0.1。三種情況加埋啱啱好係 0.7975。</p>"),
]) + r"""

""" + ans("""
<p style="margin:0">3 年後至少有 2 萬美元嘅最大機率
<span class='sym'>f*<sub>1</sub>(1) = 0.7975</span>（≈ 79.75%），第一年投 <strong>B</strong>。
最優策略：持有 1 萬 → 投 B；持有 2 萬或以上 → 唔投（或投 B）；
第 3 年持有 1 萬 → 投 A。</p>
""") + r"""

""" + rule("作業四 · 點樣攞分 checklist") + r"""

""" + note("交稿前逐格打勾", """
<ul class="check" style="margin-bottom:0">
  <li><strong>DP 六要素寫齊</strong>：階段、狀態、決策、轉移方程、遞推關係、邊界條件、目標。</li>
  <li><strong>遞推關係用 max</strong>（係最大化問題）。</li>
  <li><strong>方向啱</strong>：由最後一間分店／最後一年倒推返去。</li>
  <li><strong>每一格都寫計數過程</strong>（至少示範一兩格），唔好只填表。</li>
  <li><strong>回溯出實際策略</strong>（Q1 分配表 / Q2 投資策略表）。</li>
  <li><strong>Q2：隨機轉移概率要啱</strong> —— A 係 0.75/0.25，B 係 0.1/0.9。</li>
  <li><strong>Q2：<span class='sym'>y = 0</span> 時 A、B 唔可行</strong>（表裡寫“–”）。</li>
  <li><strong>Q2：邊界條件 <span class='sym'>f*₄(y₄)</span> 係 0/1 指示函數</strong>，唔係機率。</li>
  <li><strong>Q2：用獨立方法驗算</strong> 0.7975，加分位。</li>
  <li><strong>兩題都要答</strong>。</li>
</ul>
""", "key") + r"""
"""

HW5 = r"""
<div class="rule">作業五 · 第 1 題（50 分）— 機台故障：Markov chain</div>

<div class="spec">
  <p class="spec__t">題目原文（中文重述）</p>
  <p style="margin:0.2rem 0 0.4rem">某製造商有一部機台，喺一日之始運作時，
  有機率 <span class='sym'>0.1</span> 喺日間某個時候故障。故障之後，<strong>第二日維修，並喺該日日終完成維修</strong>。</p>
  <dl>
    <dt>(a) 10 分</dt><dd>用 Markov chain 描述機台狀態嘅演變：識別每日日終嘅<strong>三個可能狀態</strong>，並構造 one-step transition matrix。</dd>
    <dt>(b) 10 分</dt><dd>求所有狀態嘅穩態概率（steady-state probabilities）。</dd>
    <dt>(c) 20 分</dt><dd>求<strong>所有 i, j</strong> 嘅期望首次到達時間（expected first passage time）
      <span class='sym'>μ<sub>ij</sub></span>，並用結果指出“維修完成之後，機台距離下次故障仲可以運作幾多個full day”嘅期望值。</dd>
    <dt>(d) 10 分</dt><dd>假設機台自上次維修完成之後已經連續運作咗 20 個 full day 而冇故障。
      咁之後距離下次故障仲可以運作幾多個 full day？同 (c)（維修啱啱完成嗰陣）嘅答案相比點？請解釋。</dd>
  </dl>
</div>

""" + subhead("5.1", "(a) 10 分 — 狀態定義與轉移矩陣") + r"""

""" + note("點樣定義狀態先係對？", """
<p style="margin:0 0 .4rem">狀態要<strong>包含足夠資訊</strong>，令“下一步點變”唔使靠過去歷史。
呢條機台最關鍵嘅資訊係：<strong>今日開工時係咪已經壞咗？</strong></p>
<p style="margin:0">所以每個日終都要分開“運作中”同“壞咗等維修”——
如果淨係分“正常／故障”兩個狀態，就分唔到“今日故障”同“昨日故障、今日修好”，
轉移概率就唔會係常數。</p>
""") + r"""

""" + steps([
    ("第一步：定義三個狀態",
     "<p><span class='sym'>X<sub>t</sub></span> = 第 <span class='sym'>t</span> 日<strong>日終</strong>時機台嘅狀態。</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><strong>狀態 0</strong>：機台<strong>運作中</strong>（日初開工，日間冇故障）。</li>"
     "<li><strong>狀態 1</strong>：機台<strong>今日故障</strong>（已壞，等聽日維修）。</li>"
     "<li><strong>狀態 2</strong>：機台<strong>今日完成維修</strong>（同新機一樣，可以即日開工）。</li>"
     "</ul>"
     "<p><strong>點解要分狀態 0 同狀態 2？</strong>"
     "兩者都係“機台可用”，但下一日嘅行為一樣（0.9 運作 / 0.1 故障），"
     "所以其實可以合併……不過為咗令狀態有清晰物理意義、"
     "並且方便寫出 (c) 嘅“維修完成之後”問題，<strong>分開三個狀態最穩陣</strong>，"
     "亦都係標準答案做法。</p>"),
]) + r"""

""" + steps([
    ("第二步：逐格計 one-step transition probability",
     "<p><strong>由狀態 0 出发</strong>（今日開工時正常）：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><span class='sym'>p₀₀ = 0.9</span> —— 今日冇故障，明日繼續運作。</li>"
     "<li><span class='sym'>p₀₁ = 0.1</span> —— 今日故障，明日維修。</li>"
     "<li><span class='sym'>p₀₂ = 0</span> —— 唔可能“今日啱啱維修好”，因為今日冇壞過。</li>"
     "</ul>"
     "<p><strong>由狀態 1 出发</strong>（今日故障，等聽日維修）：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><span class='sym'>p₁₂ = 1</span> —— 題目講明“維修喺第二日做、該日日終完成”，"
     "所以聽日日終一定係狀態 2。</li>"
     "<li><span class='sym'>p₁₀ = 0, p₁₁ = 0</span> —— 維修期間唔會運作，亦唔會連續兩日故障。</li>"
     "</ul>"
     "<p><strong>由狀態 2 出发</strong>（今日維修完成）：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><span class='sym'>p₂₀ = 0.9</span>、<span class='sym'>p₂₁ = 0.1</span> —— 同狀態 0 一樣，"
     "因為維修好嘅機台同新機冇分別。</li>"
     "<li><span class='sym'>p₂₂ = 0</span></li>"
     "</ul>"),
]) + r"""

""" + formula("轉移矩陣 P（列 = 由，行 = 去）", """
P = [ 0.9 , 0.1 , 0 ]<br>
&nbsp;&nbsp;&nbsp;&nbsp;[ 0 , &nbsp;&nbsp;0 , 1 ]<br>
&nbsp;&nbsp;&nbsp;&nbsp;[ 0.9 , 0.1 , 0 ]
""", """
每一行加埋要等於 1。呢個係自查方法。
""") + r"""

""" + note("點解係 Markov chain？", """
<p style="margin:0">因為 <span class='sym'>X<sub>t</sub></span> 已經記錄咗“機台係咪可用、壞咗未、啱啱修好未”。
已知 <span class='sym'>X<sub>t</sub></span>，下一個狀態嘅分佈就完全決定咗
（每個運作日獨立地以機率 0.1 故障；故障之後一定跟住一日維修）。
佢<strong>唔依賴更早嘅歷史</strong> ⟹ Markov 性質成立，而且轉移概率<strong>常數</strong>（齊次）。</p>
""") + r"""

""" + subhead("5.2", "(b) 10 分 — 穩態概率") + r"""

""" + steps([
    ("第一步：寫穩態方程組",
     "<p>穩態概率向量 <span class='sym'>π</span> 滿足 <span class='sym'>π = πP</span> 同 "
     "<span class='sym'>π₀ + π₁ + π₂ = 1</span>。逐條寫出：</p>"
     "<p class='sym' style='margin:.4rem 0'>"
     "(1) π₀ = 0.9π₀ + 0.9π₂ &nbsp;&nbsp;&nbsp;&nbsp;（由 πP 嘅第一個分量）<br>"
     "(2) π₁ = 0.1π₀ + 0.1π₂ &nbsp;&nbsp;&nbsp;&nbsp;（第二個分量）<br>"
     "(3) π₂ = π₁ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;（第三個分量）<br>"
     "(4) π₀ + π₁ + π₂ = 1</p>"),
]) + r"""

""" + steps([
    ("第二步：逐步化簡",
     "<p><strong>由 (3)</strong> 得 <span class='sym'>π₂ = π₁</span>。</p>"
     "<p><strong>代入 (2)</strong>：</p>"
     "<p class='sym' style='margin:.4rem 0'>π₁ = 0.1(π₀ + π₁)<br>"
     "π₁ − 0.1π₁ = 0.1π₀<br>"
     "0.9π₁ = 0.1π₀<br>"
     "π₀ = 9π₁ &nbsp;&nbsp;&nbsp;&nbsp;（除以 0.1 再除以 0.1）</p>"
     "<p><strong>代入 (4)</strong>：</p>"
     "<p class='sym' style='margin:.4rem 0'>9π₁ + π₁ + π₁ = 1<br>"
     "11π₁ = 1 ⟹ π₁ = 1/11</p>"
     "<p>所以 <span class='sym'>π₀ = 9/11</span>，<span class='sym'>π₂ = π₁ = 1/11</span>。</p>"
     "<p><strong>驗算 (1)</strong>：<span class='sym'>9/11 = 0.9(9/11) + 0.9(1/11) = 8.1/11 + 0.9/11 = 9/11</span> 符合</p>"),
]) + r"""

""" + ans("""
<p style="margin:0">(b) <span class='sym'>π = (9/11, 1/11, 1/11) ≈ (0.8182, 0.0909, 0.0909)</span>。
長遠嚟講，機台 11 日入面有 9 日運作中、1 日故障等維修、1 日啱啱維修好。</p>
""") + r"""

""" + subhead("5.3", "(c) 20 分 — 期望首次到達時間 μᵢⱼ") + r"""

""" + note("兩條公式（課本 §5.6.4）", """
<p class='sym' style="margin:.4rem 0">μ<sub>ij</sub> = 1 + Σ<sub>k≠j</sub> p<sub>ik</sub> μ<sub>kj</sub> &nbsp;&nbsp;&nbsp;(i ≠ j)<br>
μ<sub>ii</sub> = 1 / π<sub>i</sub> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(返回時間)</p>
<p style="margin:.4rem 0 0"><strong>點解？</strong>由 <span class='sym'>i</span> 出發，<strong>行一步</strong>（用咗 1 個時間單位），
然後如果唔係 <span class='sym'>j</span>，就繼續由 <span class='sym'>k</span> 出發等 <span class='sym'>μ<sub>kj</sub></span>。
<strong>記住“k ≠ j”</strong> —— 一到 <span class='sym'>j</span> 就停，唔再數。</p>
""") + r"""

""" + tabs([
    ("目標 j = 0（回到運作中）", r"""
<p class='sym' style='margin:.4rem 0'>μ₁₀ = 1 + p₁₂μ₂₀ = 1 + μ₂₀<br>
μ₂₀ = 1 + p₂₁μ₁₀ = 1 + 0.1μ₁₀</p>
<p>代：</p>
<p class='sym' style='margin:.4rem 0'>μ₁₀ = 1 + (1 + 0.1μ₁₀) = 2 + 0.1μ₁₀<br>
0.9μ₁₀ = 2 ⟹ <strong>μ₁₀ = 20/9 ≈ 2.2222</strong></p>
<p>再代返：<span class='sym'>μ₂₀ = 1 + 0.1(20/9) = 1 + 2/9 = <strong>11/9 ≈ 1.2222</strong></span></p>
<p class='sym' style='margin:.5rem 0'>返回時間：μ₀₀ = 1/π₀ = 11/9 ≈ 1.2222</p>
"""),
    ("目標 j = 1（故障）", r"""
<p class='sym' style='margin:.4rem 0'>μ₀₁ = 1 + p₀₀μ₀₁ = 1 + 0.9μ₀₁<br>
0.1μ₀₁ = 1 ⟹ <strong>μ₀₁ = 10</strong></p>
<p class='sym' style='margin:.4rem 0'>μ₂₁ = 1 + p₂₀μ₀₁ = 1 + 0.9(10) = <strong>10</strong></p>
<p class='sym' style='margin:.5rem 0'>返回時間：μ₁₁ = 1/π₁ = 11</p>
<p><strong>檢查</strong>：<span class='sym'>μ₁₁ = 1 + p₁₀μ₀₁ + p₁₂μ₂₁ = 1 + 0 + 10 = 11</span> 符合</p>
"""),
    ("目標 j = 2（維修完成）", r"""
<p class='sym' style='margin:.4rem 0'>μ₁₂ = 1 + p₁₀μ₀₂ + p₁₁μ₁₂ = 1 ⟹ <strong>μ₁₂ = 1</strong></p>
<p>（由狀態 1 出發，下一日日終一定維修好，所以 1 步就到。）</p>
<p class='sym' style='margin:.4rem 0'>μ₀₂ = 1 + p₀₀μ₀₂ + p₀₁μ₁₂ = 1 + 0.9μ₀₂ + 0.1(1)<br>
0.1μ₀₂ = 1.1 ⟹ <strong>μ₀₂ = 11</strong></p>
<p class='sym' style='margin:.5rem 0'>返回時間：μ₂₂ = 1/π₂ = 11</p>
<p><strong>檢查</strong>：<span class='sym'>μ₂₂ = 1 + p₂₀μ₀₂ = 1 + 0.9(11) = 10.9</span>……</p>
<p>更嚴謹啲：<span class='sym'>μ₂₂ = 1 + p₂₀μ₀₂ + p₂₁μ₁₂ = 1 + 0.9(11) + 0.1(1) = 1 + 9.9 + 0.1 = 11</span> 符合</p>
"""),
]) + r"""

""" + table("期望首次到達時間總表 μᵢⱼ",
    ["", "j = 0", "j = 1", "j = 2"],
    [
        ["i = 0", "11/9 (1.22)", "10", "11"],
        ["i = 1", "20/9 (2.22)", "11", "1"],
        ["i = 2", "11/9 (1.22)", "10", "11"],
    ],
    aligns=["l", "r", "r", "r"]) + r"""

""" + steps([
    ("第四步：回答 (c) 嘅問題 —— 維修完成之後仲可以運作幾多日？",
     "<p>“維修完成之後”對應<strong>狀態 2</strong>；“下次故障”對應<strong>狀態 1</strong>。"
     "所以要搵 <span class='sym'>μ₂₁</span>。</p>"
     "<p class='sym' style='margin:.4rem 0'>μ₂₁ = 10</p>"
     "<p><strong>直覺解釋</strong>：機台每個運作日獨立地以機率 0.1 故障，"
     "所以“距離下次故障嘅日數”係<strong>幾何分布</strong>，期望 = "
     "<span class='sym'>1/0.1 = 10</span> 日。呢個同 DP/馬可夫鏈計出嚟嘅答案一致，"
     "係好好嘅自查。</p>"),
]) + r"""

""" + ans("""
<p style="margin:0">(c) 期望首次到達時間見上表。
維修完成之後，機台距離下次故障仲期望運作 <strong>10 個 full day</strong>（<span class='sym'>μ₂₁ = 10</span>）。</p>
""") + r"""

""" + subhead("5.4", "(d) 10 分 — 已經連續運作 20 日之後") + r"""

""" + steps([
    ("比較兩種情況",
     "<p>情況 1（維修啱啱完成）：<span class='sym'>μ₂₁ = 10</span> 日。</p>"
     "<p>情況 2（已連續運作 20 日冇故障）：由 Markov 性質，"
     "<strong>將來嘅分佈只取決於當前狀態</strong>，而當前狀態仍然係狀態 2 "
     "（維修完成後一直冇故障 = 今日仍然運作中）。</p>"
     "<p>用條件概率寫清楚：</p>"
     "<p class='sym' style='margin:.4rem 0'>"
     "P(接下 n 日都冇故障 | 已連續 20 日冇故障) = 0.9ⁿ<br>"
     "= P(接下 n 日都冇故障 | 維修啱啱完成)</p>"
     "<p>兩個條件概率<strong>完全一樣</strong> ⟹ 剩餘日數嘅分佈完全一樣 ⟹ "
     "<strong>期望一樣，都係 10 日</strong>。</p>"),
]) + r"""

""" + trap("""
<p style="margin:0">
<strong>唔係“20 − 10”或者“20 日之後仲有 10 日”</strong> —— 咁就錯咗。
之前嗰 20 日<strong>唔會“用咗”任何嘢</strong>，因為幾何分布係<strong>無記憶</strong>（memoryless）嘅。
另外，題目 (d) 寫“compare with the corresponding result from (b)”，但實際上要比較嘅數字
<span class='sym'>μ₂₁ = 10</span> 係喺 (c) 度計出嚟嘅；如果你嚴格跟 (b) 比較，就要指出
如果連<strong>維修嗰一日</strong>都計埋，就係 <span class='sym'>μ₂₂ = 11</span>。
</p>
""") + r"""

""" + ans("""
<p style="margin:0">(d) <strong>一樣，都係 10 個 full day。</strong>
因為 Markov（無記憶）性質：將來嘅分佈只由當前狀態決定，
已連續運作 20 日呢個事實唔提供任何額外資訊。</p>
""") + r"""

""" + rule("作業五 · 第 2 題（50 分）— 賭徒破產") + r"""

""" + note("題目", """
<p style="margin:0 0 .4rem">賭徒每次下注 <strong>$1</strong>。每局贏嘅機率 <span class='sym'>0.3</span>，
輸嘅機率 <span class='sym'>0.7</span>。一直玩到<strong>破產（$0）</strong>或者<strong>累積到 $3</strong> 為止。
<span class='sym'>X<sub>t</sub></span> = 第 <span class='sym'>t</span> 局之後嘅身家（以元計），
<span class='sym'>0 &lt; X₀ &lt; 3</span>。</p>
""") + r"""

""" + subhead("5.5", "(a) 20 分 — 狀態空間與轉移矩陣") + r"""

""" + steps([
    ("第一步：狀態空間",
     "<p class='sym' style='margin:.4rem 0'>S = { 0, 1, 2, 3 }</p>"
     "<p>狀態 = 賭徒身家（元）。<span class='sym'>0</span> 同 <span class='sym'>3</span> 都要包括在內，"
     "因為遊戲喺呢兩個狀態<strong>結束</strong>。</p>"
     "<p>中間狀態 <span class='sym'>i = 1, 2</span>：每局下注 $1，"
     "贏咗變 <span class='sym'>i + 1</span>（機率 0.3），輸咗變 <span class='sym'>i − 1</span>（機率 0.7）。</p>"
     "<p><strong>吸收狀態</strong>：<span class='sym'>p₀₀ = 1</span>，<span class='sym'>p₃₃ = 1</span> —— "
     "破產或者贏到 $3 之後遊戲停止。</p>"),
]) + r"""

""" + formula("轉移矩陣 P", """
P = [ 1 , &nbsp;&nbsp;0 , &nbsp;&nbsp;0 , &nbsp;&nbsp;0 ]<br>
&nbsp;&nbsp;&nbsp;&nbsp;[ 0.7 , 0 , 0.3 , &nbsp;&nbsp;0 ]<br>
&nbsp;&nbsp;&nbsp;&nbsp;[ &nbsp;&nbsp;0 , 0.7 , &nbsp;&nbsp;0 , 0.3 ]<br>
&nbsp;&nbsp;&nbsp;&nbsp;[ &nbsp;&nbsp;0 , &nbsp;&nbsp;0 , &nbsp;&nbsp;0 , &nbsp;&nbsp;1 ]
""", """
列 = 由邊個狀態出發，行 = 去邊個狀態。每一行加埋 = 1。
""") + r"""

""" + subhead("5.6", "(b) 10 分 — 狀態類別（classes）") + r"""

""" + steps([
    ("逐個狀態分析",
     "<p><strong>狀態 0</strong>：<span class='sym'>p₀₀ = 1</span>，永遠留喺度 → "
     "<strong>吸收類 {0}</strong>，係 <strong>recurrent（常返）</strong> 類。</p>"
     "<p><strong>狀態 3</strong>：<span class='sym'>p₃₃ = 1</span> → <strong>吸收類 {3}</strong>，"
     "同樣係 recurrent 類。</p>"
     "<p><strong>狀態 1 同 2</strong>：</p>"
     "<ul style='margin:.4rem 0'>"
     "<li><span class='sym'>p₁₂ = 0.3 &gt; 0</span> ⟹ 1 可以去 2；"
     "<span class='sym'>p₂₁ = 0.7 &gt; 0</span> ⟹ 2 可以去 1。兩者<strong>互相通達</strong>（communicate）"
     "⟹ 組成同一個類 <strong>{1, 2}</strong>。</li>"
     "<li>但由 1 或 2 可以走去 0 或 3，而 0、3 永遠唔會返嚟 ⟹ "
     "類 {1, 2} <strong>唔係封閉類</strong> ⟹ 1 同 2 都係 <strong>transient（暫態）</strong>。</li>"
     "</ul>"),
]) + r"""

""" + ans("""
<p style="margin:0">(b) 三個類：<strong>{0}、{1, 2}、{3}</strong>。
{0} 同 {3} 係 recurrent（吸收）類；{1, 2} 係 transient 類。
整條鏈<strong>唔係不可約（not irreducible）</strong>，
係一條<strong>吸收 Markov chain</strong>。</p>
""") + r"""

""" + subhead("5.7", "(c) 10 分 — 吸收概率 a₁₀, a₂₀, a₁₃, a₂₃") + r"""

""" + note("公式與邊界條件", """
<p class='sym' style="margin:.4rem 0">a<sub>ij</sub> = Σ<sub>k</sub> p<sub>ik</sub> a<sub>kj</sub></p>
<p style="margin:.4rem 0">邊界：<span class='sym'>a<sub>jj</sub> = 1</span>；
如果 <span class='sym'>i</span> 係 recurrent 而 <span class='sym'>i ≠ j</span>，則 <span class='sym'>a<sub>ij</sub> = 0</span>。</p>
""") + r"""

""" + steps([
    ("吸收入狀態 0",
     "<p>邊界：<span class='sym'>a₀₀ = 1</span>，<span class='sym'>a₃₀ = 0</span>（已經喺 3 咗就唔會再去 0）。</p>"
     "<p class='sym' style='margin:.4rem 0'>"
     "(1) a₁₀ = 0.7a₀₀ + 0.3a₂₀ = 0.7 + 0.3a₂₀<br>"
     "(2) a₂₀ = 0.7a₁₀ + 0.3a₃₀ = 0.7a₁₀</p>"
     "<p>代 (2) 入 (1)：</p>"
     "<p class='sym' style='margin:.4rem 0'>a₁₀ = 0.7 + 0.3(0.7a₁₀) = 0.7 + 0.21a₁₀<br>"
     "0.79a₁₀ = 0.7 ⟹ <strong>a₁₀ = 0.7/0.79 = 70/79 ≈ 0.8861</strong><br>"
     "a₂₀ = 0.7(70/79) = <strong>49/79 ≈ 0.6203</strong></p>"),
]) + r"""

""" + steps([
    ("吸收入狀態 3",
     "<p>邊界：<span class='sym'>a₀₃ = 0</span>，<span class='sym'>a₃₃ = 1</span>。</p>"
     "<p class='sym' style='margin:.4rem 0'>"
     "(1) a₁₃ = 0.7a₀₃ + 0.3a₂₃ = 0.3a₂₃<br>"
     "(2) a₂₃ = 0.7a₁₃ + 0.3a₃₃ = 0.7a₁₃ + 0.3</p>"
     "<p>代 (1) 入 (2)：</p>"
     "<p class='sym' style='margin:.4rem 0'>a₂₃ = 0.7(0.3a₂₃) + 0.3 = 0.21a₂₃ + 0.3<br>"
     "0.79a₂₃ = 0.3 ⟹ <strong>a₂₃ = 0.3/0.79 = 30/79 ≈ 0.3797</strong><br>"
     "a₁₃ = 0.3(30/79) = <strong>9/79 ≈ 0.1139</strong></p>"),
]) + r"""

""" + note("自查：概率總和要等於 1", """
<p class='sym' style="margin:.4rem 0">a₁₀ + a₁₃ = (70 + 9)/79 = 79/79 = 1 符合<br>
a₂₀ + a₂₃ = (49 + 30)/79 = 79/79 = 1 符合</p>
<p style="margin:0">每一個出發狀態，最後必定被 0 或者 3 吸收，所以兩個概率加埋必為 1。
<strong>呢個係最好嘅自查</strong>。</p>
""") + r"""

""" + ans("""
<p style="margin:0">(c) <span class='sym'>a₁₀ = 70/79 ≈ 0.8861</span>、
<span class='sym'>a₂₀ = 49/79 ≈ 0.6203</span>、
<span class='sym'>a₁₃ = 9/79 ≈ 0.1139</span>、
<span class='sym'>a₂₃ = 30/79 ≈ 0.3797</span>。</p>
""") + r"""

""" + subhead("5.8", "(d) 10 分 — X₀ = 2 嘅期望局數") + r"""

""" + steps([
    ("第一步：寫期望方程",
     "<p>令 <span class='sym'>m<sub>i</sub></span> = 由狀態 <span class='sym'>i</span> 出發直到遊戲結束嘅期望局數。"
     "吸收狀態唔再玩，所以 <span class='sym'>m₀ = 0</span>，<span class='sym'>m₃ = 0</span>。</p>"
     "<p class='sym' style='margin:.4rem 0'>"
     "m₁ = 1 + 0.7m₀ + 0.3m₂ = 1 + 0.3m₂<br>"
     "m₂ = 1 + 0.7m₁ + 0.3m₃ = 1 + 0.7m₁</p>"
     "<p><strong>點解有個 1？</strong>因為無論贏定輸，都<strong>起碼玩咗一局</strong>，"
     "所以先計 1，再加埋之後嘅期望。</p>"),
]) + r"""

""" + steps([
    ("第二步：解方程",
     "<p>代 <span class='sym'>m₁ = 1 + 0.3m₂</span> 入第二條：</p>"
     "<p class='sym' style='margin:.4rem 0'>m₂ = 1 + 0.7(1 + 0.3m₂) = 1 + 0.7 + 0.21m₂ = 1.7 + 0.21m₂<br>"
     "0.79m₂ = 1.7 ⟹ <strong>m₂ = 1.7/0.79 = 170/79 ≈ 2.1519</strong></p>"
     "<p>順帶計 <span class='sym'>m₁ = 1 + 0.3(170/79) = 130/79 ≈ 1.6456</span>。</p>"),
]) + r"""

""" + steps([
    ("第三步：用基本矩陣 N 獨立驗算",
     "<p>暫態狀態 <span class='sym'>{1, 2}</span>，吸收狀態 <span class='sym'>{0, 3}</span>。"
     "暫態部分嘅 one-step 矩陣 N：</p>"
     "<p class='sym' style='margin:.4rem 0'>N = [ 0 , 0.3 ; 0.7 , 0 ]<br>"
     "I − N = [ 1 , −0.3 ; −0.7 , 1 ]<br>"
     "det(I − N) = (1)(1) − (−0.3)(−0.7) = 1 − 0.21 = 0.79<br>"
     "(I − N)<sup>−1</sup> = (1/0.79)·[ 1 , 0.3 ; 0.7 , 1 ]</p>"
     "<p>期望吸收時間 = <span class='sym'>(I − N)<sup>−1</sup>·<strong>1</strong></span>：</p>"
     "<p class='sym' style='margin:.4rem 0'>"
     "(I − N)<sup>−1</sup>·<strong>1</strong> = (1/0.79)·[ 1 + 0.3 , 0.7 + 1 ] = (1/0.79)·[ 1.3 , 1.7 ]<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;= [ 130/79 , 170/79 ] = [ 1.6456 , 2.1519 ]</p>"
     "<p>由狀態 2 出發 = <span class='sym'>170/79 ≈ 2.15</span> 局 符合 同上面一致。</p>"),
]) + r"""

""" + ans("""
<p style="margin:0">(d) 由 <span class='sym'>X₀ = 2</span> 出發，期望局數
<span class='sym'>m₂ = 170/79 ≈ 2.1519</span> 局。</p>
""") + r"""

""" + rule("作業五 · 點樣攞分 checklist") + r"""

""" + note("交稿前逐格打勾", """
<ul class="check" style="margin-bottom:0">
  <li><strong>狀態定義要有物理意義</strong>，並解釋點解要三個（唔兩個）狀態。</li>
  <li><strong>轉移矩陣每一行加埋 = 1</strong>，列行方向寫清楚（列 = 由，行 = 去）。</li>
  <li><strong>穩態方程要逐條寫出</strong> <span class='sym'>π = πP</span> 嘅每個分量，再逐步化簡。</li>
  <li><strong>用 <span class='sym'>πᵢ</span> 驗算</strong>（<span class='sym'>πP = π</span>）。</li>
  <li><strong>μᵢⱼ：i ≠ j 用 <span class='sym'>1 + Σ<sub>k≠j</sub></span>，i = j 用 <span class='sym'>1/π<sub>i</sub></span></strong>。</li>
  <li><strong>9 個 μ 值全部要列</strong>（3×3 表）。</li>
  <li><strong>(c) 講清楚對應邊個 μ</strong>：“維修完成”= 狀態 2，“下次故障”= 狀態 1，所以係 <span class='sym'>μ₂₁</span>。</li>
  <li><strong>(d) 用 Markov / 幾何無記憶解釋</strong>，唔係“20 − 10”。</li>
  <li><strong>Q2：類別要分清 recurrent / transient</strong>，並指出 {1,2} 唔封閉。</li>
  <li><strong>Q2：吸收概率要自查加埋 = 1</strong>。</li>
  <li><strong>Q2(d)：吸收狀態 <span class='sym'>m₀ = m₃ = 0</span></strong> 唔好漏寫。</li>
  <li><strong>兩題都要答</strong>。</li>
</ul>
""", "key") + r"""
"""



# =====================================================================
# 頁首導覽
# =====================================================================

INTRO = r"""
<div class="masthead">
  <p class="masthead__eyebrow">2526 · 五份作業 · 逐步手算教學</p>
  <h1>五份作業，逐步手算詳解</h1>
  <p class="masthead__lede">
    呢一頁收錄咗 2526 年五份作業嘅<strong>完整手算過程</strong> ——
    唔係只俾答案，而係逐一步寫清楚“喺紙上面點樣計、點樣砌表、點樣用尺畫圖”。
    跟住做，就係攞分嘅做法。
  </p>
</div>

<div class="note note--key">
  <p class="note__label">點樣用呢一頁</p>
  <ul style="margin-bottom:0">
    <li>每題分四塊：<strong>題目</strong>（中文重述，標明分數）→
        <strong>逐步手算</strong>（照住做）→ <strong>答案</strong>（綠框）→
        <strong>易錯位</strong>（橙色框）。</li>
    <li>所有數字都用 <span class='sym'>sympy</span> 逐個驗算過，可以直接抄落答題簿。</li>
    <li>每份作業尾有一張<strong>“點樣攞分”checklist</strong>，交稿前逐格打勾。</li>
    <li>每頁頂部嘅搜尋列可以搵任何一步（輸入“拉格朗日”、“穩態”、“不可行”⋯⋯）。</li>
  </ul>
</div>

""" + kcards([
    ("作業一 · 100 分", "純整數規劃：窮舉列舉 + 分支定界。<strong>手畫 LP 鬆弛圖</strong>（方格紙、尺）。", ""),
    ("作業二 · 100 分", "梯度、Hessian、Sylvester 準則、牛頓法迭代表。", "copper"),
    ("作業三 · 100 分", "拉格朗日乘子、KKT 條件、二階驗證。<strong>符號慣例</strong>要寫清楚。", "copper"),
    ("作業四 · 100 分", "動態規劃：資源分配 + 概率投資策略。", "copper"),
    ("作業五 · 100 分", "馬可夫鏈：穩態分佈、首次到達時間、吸收概率。", "copper"),
]) + r"""

""" + filter_bar("搜尋步驟、公式、易錯位…（例如“拉格朗日”、“穩態”、“不可行”）") + r"""

<div class="rule">全站導覽</div>

""" + toc_list([
    ("hw1", "作業一 · 窮舉列舉與分支定界"),
    ("hw2", "作業二 · 梯度、Hessian、牛頓法"),
    ("hw3", "作業三 · 拉格朗日乘子與 KKT"),
    ("hw4", "作業四 · 動態規劃"),
    ("hw5", "作業五 · 馬可夫鏈"),
]) + r"""

<div class="note note--exam">
  <p class="note__label">考試範圍提提</p>
  <p style="margin:0">終期試章程寫明 <strong>Scope: All materials</strong> ——
  <strong>課程全部內容都會考</strong>。歷屆試卷出過嘅主要係
  <strong>Chapter 2（Integer Programming）</strong> 同
  <strong>Chapter 3（Nonlinear Programming 3.1–3.5）</strong>，
  但<strong>唔代表其他章唔考</strong>：動態規劃同馬爾可夫鏈（2018 舊版第 4、5 章）
  亦都喺範圍內，所以呢兩份作業一定要寫齊，兩章亦都要溫。</p>
</div>
<p style="font-size:0.92rem;color:var(--ink-3)">
  註：DP 同 Markov 喺 2018 年舊版課程係第 4、5 章；2025–26 學年嘅講義將非線性規劃
  拆成第 3 至 6 章，DP/Markov 只保留喺舊版講義度。呢兩章嘅重點（貝爾曼方程、狀態轉移矩陣、
  穩態分佈）喺<a href="dpmk.html">動態規劃與馬爾可夫鏈</a>有完整概念教學，
  喺<a href="hw-guide.html">習題詳解</a>有完整手算教學。
</p>
"""

# =====================================================================
# 組裝
# =====================================================================

SECTIONS = [
    ("hw1", "作業一", HW1),
    ("hw2", "作業二", HW2),
    ("hw3", "作業三", HW3),
    ("hw4", "作業四", HW4),
    ("hw5", "作業五", HW5),
]


def build_body():
    parts = [INTRO]
    ff = {
        "hw1": "作業一 整數規劃 窮舉列舉 分支定界 B&B 方格紙 尺 LP 鬆弛 big-M 二元 BIP",
        "hw2": "作業二 梯度 Hessian 賽爾維斯特 Sylvester 牛頓法 Newton 靜止點 駐點 牛頓 迭代",
        "hw3": "作業三 拉格朗日 Lagrange 乘子 KKT 互補 等式約束 不等式約束 二次型 切方向 二階",
        "hw4": "作業四 動態規劃 DP 階段 狀態 決策 遞推 邊界 士多 投資 概率",
        "hw5": "作業五 馬可夫 Markov 鏈 轉移矩陣 穩態 首次到達 吸收 賭徒破產 機台故障",
    }
    for sid, name, html in SECTIONS:
        parts.append(f'<section id="{sid}" class="hwsec" data-ff="{ff[sid]}">')
        parts.append(html)
        parts.append("</section>")
    return "\n".join(parts)


if __name__ == "__main__":
    HERE = pathlib.Path(__file__).parent
    out = HERE.parent / "hw-guide.html"
    out.write_text(
        page(
            slug="hw-guide.html",
            title="五份作業逐步解",
            crumb="<b>習題詳解</b> · 作業逐步解",
            body=build_body(),
        ),
        encoding="utf-8",
    )
    print("wrote", out)
