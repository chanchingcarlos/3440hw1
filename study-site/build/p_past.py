#!/usr/bin/env python3
"""Build past-papers.html — 歷屆試卷拆解。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import page, docs, note, table, formula, ans, trap, steps, rule

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">檔案 · 三份試卷，一個模樣</p>
  <h1>歷屆試卷</h1>
  <p class="masthead__lede">
    至少由 2017–18 年開始，終期試都係用同一四樣料砌出嚟：一條整數規劃題、
    一條線搜索題、一條多維下降法題、一條約束最優化題。
    睇清呢三份卷，你已經知自己將要面對嘅形狀。
  </p>
</div>

""" + table("", ["試卷", "第1題", "第2題", "第3題", "第4題", "第5題", "合計"], [
    ["<strong>2525–26</strong> <span class='doc__d'>你將要考嗰份</span>", "15", "16", "16", "34", "19", "<strong>100</strong>"],
    ["<strong>2121–22</strong>", "26", "16", "37", "21", "—", "<strong>100</strong>"],
    ["<strong>1717–18</strong>", "12", "18", "70", "—", "—", "<strong>100</strong>"],
], aligns=["l", "r", "r", "r", "r", "r", "r"]) + r"""

<div class="note note--warn">
  <p class="note__label">舊題唔一定照抄得</p>
  <p style="margin:0">
    考試章程明講：<strong>“this year’s curriculum is new, so some questions in the past
    papers are no longer relevant.”</strong>
    即係話下面呢啲舊題<strong>唔可以照抄答案</strong> ——
    今年課程重新編排過章節（2025–26 版講義將非線性規劃由舊版嘅一章拆成第 3 至 6 章），
    所以要對住每條題嘅<strong>對應章節</strong>睇清楚先做。
    尤其係歷屆卷冇出過嘅動態規劃同馬爾可夫鏈，
    雖然舊卷冇題目參考，但一樣喺<strong>Scope: All materials</strong>範圍內。
  </p>
</div>

<div class="note note--key">
  <p class="note__label">要留意嘅規律</p>
  <p style="margin:0">
    2017–18 年到而家，每一份試卷都係<strong>完全相同嘅四個題目區塊，同樣次序</strong>。
    變嘅只係比重同具體函數。2526 係三份之中最短嗰份；1718 份最長，
    有一條 70 分嘅第三題。
  </p>
</div>

<div class="rule">1717–18 終期試</div>

""" + note("結構", """
<ul style="margin-bottom:0">
<li><strong>第 1 題（12 分）— IP 建模。</strong> 一條 either-or 約束：“以下 3 條約束<em>至少有一條</em>必須成立”。
(a) 要求搵出 <span class="sym">x<sub>1</sub></span>、<span class="sym">x<sub>2</sub></span> 嘅上界；
(b) 要求將問題 (P) 改寫成整數線性規劃，並<strong>為每個 big-M 常數指定一個下界</strong>。
注意指示：<em>無須求解</em>。</li>
<li><strong>第 2 題（18 分）— 一維線搜索。</strong>
<span class="sym">f(x) = e<sup>x</sup>/x²</span>，<span class="sym">x &gt; 0</span>。
(a) 求 <span class="sym">f′</span>、<span class="sym">f″</span>，並證明 <span class="sym">f</span> 嚴格凸。
(b) 喺 <span class="sym">[1, 4]</span> 上做<strong>二分搜索</strong>，<span class="sym">δ = 0.04</span>：
求 2 次求值後嘅假設極小點同其最大誤差 <span class="sym">E<sub>2</sub></span>；
求達到容差 0.1 所需嘅最少求值次數；並<strong>證明</strong>容差 0.02
<em>永遠</em>都唔可能喺有限次迭代內達到。</li>
</ul>
""", "key") + r"""

""" + docs([
    ("assets/pdf/final-1718.pdf", "1717–18 終期試卷", "試卷本身"),
    ("assets/pdf/midterm-1718.pdf", "1717–18 期中考卷", "1.5 小時；四條關於集合、凸性同導數嘅題"),
    ("assets/pdf/midterm-1718-solutions.pdf", "1717–18 期中考解答", ""),
    ("assets/pdf/midterm-1718-graphs.pdf", "1717–18 期中考圖紙附件", "原汁原味嘅方格紙"),
]) + r"""

<div class="note note--exam">
  <p class="note__label">呢份卷教到你咩</p>
  <p style="margin:0">
    兩件事。第一，<strong>“證明”係真指令</strong> —— 有三個部分分別要求你證明某件事，
    一個證明嘅價值高過一個答案。第二，<strong>二分搜索嗰條題喺 1718 終期試原封不動出現</strong>，
    同一個方法亦都出現喺 2122 同 2526 份卷。如果你可以喺時間壓力下乾淨咁砌出二分搜索嘅表，
    你已經穩陣拎到一大截分數。
  </p>
</div>

<div class="rule">2121–22 終期試</div>

""" + note("結構", """
<ul style="margin-bottom:0">
<li><strong>第 1 題（26 分）— 大型分支定界題。</strong> 一個用<em>圖形法</em>求解嘅 PIP，
    並要construct 分支定界樹。題目附帶嘅指示寫明：每個子問題都要畫一張圖、
    每個子問題用一整張方格紙、比例尺 2 厘米 = 1 單位、目標函數線要標明其
    <span class="sym">Z</span> 值。<strong>一棵樹 26 分</strong> —— 淨係畫圖每個節點就約 5 分。
    呢個係整份檔案最值得學嘅一條題。</li>
<li><strong>第 2 題（16 分）— 無約束一維。</strong>
<span class="sym">f(x) = e<sup>2x</sup> − e<sup>x</sup></span>：用一階必要條件同二階充分條件
導出極小點 <span class="sym">x* = −ln 2 ≈ −0.6931</span>，然後喺
<span class="sym">[−2, 0]</span> 上做<strong>二分搜索</strong>。</li>
<li><strong>第 3 題（37 分）— 多維。</strong>
<span class="sym">f(x) = x<sub>1</sub>² − x<sub>1</sub> sin x<sub>2</sub></span>：
梯度同三個駐點 <span class="sym">[0,0]<sup>T</sup></span>、
<span class="sym">[1/2, π/2]<sup>T</sup></span>、<span class="sym">[−1/2, −π/2]<sup>T</sup></span>；
Hessian 同邊啲係嚴格局部極小；然後喺線段
<span class="sym">[a<sub>0</sub>, b<sub>0</sub>]</span> 上用<strong>斐波那契搜索（N = 4）</strong>
做一次<strong>最陡下降</strong>迭代；最後由 <span class="sym">x<sup>(0)</sup> = [1, 0]<sup>T</sup></span>
做一次<strong>牛頓</strong>迭代（可用線搜索同／或修正 Hessian）。</li>
</ul>
""", "key") + r"""

""" + docs([
    ("assets/pdf/final-2122-solutions.pdf", "2121–22 終期試官方解答", "包括第 1 題用字符畫出嘅分支定界樹"),
]) + r"""

<div class="note note--exam">
  <p class="note__label">呢份卷教到你咩</p>
  <p style="margin:0">
    三個可以照搬嘅技巧。<strong>(i)</strong> 最陡下降嗰條題嘅答法係喺線段
    <span class="sym">[a<sub>0</sub>, b<sub>0</sub>]</span> 上做<em>線搜索</em>，
    其中 <span class="sym">b<sub>0</sub> = a<sub>0</sub> − ∇f(a<sub>0</sub>)</span> ——
    2526 第 4 題用黃金分割法做嘅就係同一件事。
    <strong>(ii)</strong> “三個局部極值點中揀一個”—— 唔要求你全部都分類。
    揀算術最乾淨嗰個做就得。<strong>(iii)</strong> 二階判別只需要
    <em>一個</em>方便嘅臨界方向，唔使處理整個子空間。
  </p>
</div>

<div class="rule">2525–26 終期試</div>

""" + note("結構", """
<ul style="margin-bottom:0">
<li><strong>第 1 題（15 分）— IP 建模連 big-M。</strong> 一個橫跨三部機器嘅生產模型，
    要求寫出二元形式、“三種產品最多只准做兩種”嘅約束，
    同埋連結約束 <span class="sym">x<sub>j</sub> ≤ M<sub>j</sub>y<sub>j</sub></span>
    並正確計出 <span class="sym">M<sub>j</sub></span>。</li>
<li><strong>第 2 題（16 分）— 列舉。</strong> 列舉一個細 IP 嘅所有可行整數點，
    逐個計 <span class="sym">z</span>，搵出最優解。陷阱係有一個點睇落似最優，
    其實違反咗資源約束。</li>
<li><strong>第 3 題（16 分）— 一個怪函數嘅線搜索。</strong> 先用微積分搵出極小點，
    再做<strong>二分搜索</strong>，三次迭代、<span class="sym">δ = 0.01</span>，
    最後得出假設極小點同其最大誤差。</li>
<li><strong>第 4 題（34 分）— 多維，四個小題。</strong>
(a) 駐點同 Hessian 正定性；(b) <strong>最陡下降連黃金分割線搜索</strong>；
(c) 由 <span class="sym">x<sup>(0)</sup> = [0.8, 0]<sup>T</sup></span> 做<strong>一次牛頓迭代</strong>，
    檢查 Hessian、檢查步長、需要時搵 <span class="sym">α</span>；(d) 修正 Hessian。</li>
<li><strong>第 5 題（19 分）— 約束。</strong> 一條等式約束問題：Lagrangian、
    駐點條件、乘子、Lagrangian 嘅 Hessian，
    再喺臨界方向上做二階判別，最後喺兩個候選解之間做選擇。</li>
</ul>
""", "key") + r"""

""" + docs([
    ("assets/pdf/final-2526.pdf", "2525–26 終期試卷", "試卷本身"),
    ("assets/pdf/final-2526-solutions.pdf", "2525–26 終期試官方解答", ""),
]) + r"""

<div class="note note--exam">
  <p class="note__label">呢份卷教到你咩</p>
  <p style="margin:0">
    2526 係最貼切嘅範本，因為佢就係同一份卷。每一條題目都喺
    <a href="exam-final-2526.html">2526 逐題解</a> 嗰頁有完整解答，連分數都標示咗。
  </p>
</div>

<div class="rule">1717–18 期中考</div>

""" + note("考核範圍", """
一條用同一批材料、但只有九十分鐘嘅抽樣題。第 1 題係一個製造流程，帶整數決策變數；
第 3 題係 <span class="sym">f(x) = x e<sup>x</sup></span> 嘅凸性；
第 4 題（32 分）處理集合
<span class="sym">S = {[x<sub>1</sub>, x<sub>2</sub>]<sup>T</sup> : x<sub>1</sub> &gt; 0,
−3 ≤ x<sub>2</sub> ≤ 3}</span> —— 開定閉、有界定無界、凸定非凸、同埋佢嘅內部 ——
之後再求梯度，最後喺上面做約束最優化。
集合類嘅題目會以多維題嘅 (a) 部分重返終期試，所以唔係可以跳過嘅選修題。
""", "key") + r"""

""" + docs([
    ("assets/pdf/midterm-1718.pdf", "1717–18 期中考卷", ""),
    ("assets/pdf/midterm-1718-solutions.pdf", "1717–18 期中考解答", ""),
    ("assets/pdf/midterm-1718-graphs.pdf", "1717–18 期中考圖紙附件", ""),
]) + r"""

<div class="rule">應該先做邊一份舊卷</div>

""" + table("", ["次序", "試卷", "原因"], [
    ["1", "2525–26 終期試，配逐題解",
     "就係你將會考嗰份。先開住解答做，之後閂埋解答再做過。"],
    ["2", "2121–22 終期試，只做第 1 題",
     "26 分嗰條分支定界題係成個檔案最難嘅畫圖題。畀佢一整張紙同一個鐘。"],
    ["3", "1717–18 終期試，只做第 2 題",
     "18 分嘅二分搜索，包括一個“容差永遠達唔到”嘅證明。呢個比任何教程都教得你多。"],
    ["4", "1717–18 期中考",
     "主課題穩陣之後，一次過做集合幾何同凸性，練時間壓力。"],
], aligns=["l", "l", "l"]) + r"""

<div class="note note--key">
  <p class="note__label">關於呢個檔案</p>
  <p style="margin:0">
    課程資料夾入面只留低三份舊卷，而且只有 2122 同 2526 兩份有官方解答。
    1718 終期試冇解答 —— 反而更有用，因為你可以老老實實做一次，
    然後用<em>方法</em>而唔係<em>答案</em>去對。
  </p>
</div>

<div class="note note--key">
  <p class="note__label">返去考試</p>
  <p style="margin:0">
    <a href="index.html">主頁</a> ·
    <a href="exam-final-2526.html">2526 逐題解</a> ·
    <a href="exam-day.html">考試日須知</a> ·
    <a href="formulas.html">公式速查表</a> ·
    <a href="library.html">PDF 資料庫</a>
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "past-papers.html"
    out.write_text(page(
        slug="past-papers.html",
        title="歷屆試卷",
        crumb="<b>歷屆試卷</b> · 1718 / 2122 / 2526",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
