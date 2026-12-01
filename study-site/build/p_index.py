#!/usr/bin/env python3
"""Build index.html — 首頁。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, docs, note, table, formula, ans, trap, steps, rule,
                   kcards, timeline, tool, line_search, filter_bar, badge,
                   masthead, index_list)

BODY = r"""
""" + masthead(
    "香港中文大學 · 系統工程及工程管理學系 · SEEM3440",
    "運籌學（二）終期試溫習",
    "呢度放咗我自己整理嘅講義筆記、2526 逐題解、全部歷屆試卷同課程 PDF。"
    "每頁都跟住答題簿應該寫嘅方式寫：先寫設定，再做運算，最後落結論。"
) + r"""

<div class="note note--exam">
  <p class="note__label">呢兩件事最易令人失分，而且同數學無關</p>
  <ul style="margin-bottom:0">
    <li><strong>圖表嘅呈現方式係全有或全無。</strong> 每個分支定界節點要用<em>一整張</em>方格紙，比例尺 <strong>2 厘米 = 1 單位</strong>，兩條軸要標明名稱同單位，所有約束邊界線同最優目標函數線都要<em>用尺畫</em>，目標線要註明其 <em>Z</em> 值。在答題簿上草圖、冇用尺、或者將幾張圖疊埋一張，全部都係 <strong>0 分</strong>。</li>
    <li><strong>計錯機登記唔妥，可能直接被判取消資格。</strong> 12 月 5 日之前一定要登記。</li>
  </ul>
</div>

<div class="rule">互動工具 — 唔使死背，可以試</div>

<p>
  呢六個工具可以喺度即刻試手：砌線搜索表之前先模擬一次、
  唔肯定個 Hessian 正唔正定就查一下、
  big-M 唔知點計就填個數入去、KKT 唔記得步驟就睇佢逐步行。
</p>

""" + kcards([
    ("線搜索模擬器", "六種方法逐次迭代，圖上面標住 f(x)。砌表之前先喺度試一次。<a href='ch4-nlp-1d.html'>第 3 章 §3.2</a>", "copper"),
    ("Hessian 檢查器", "填三個數，即刻知係正定、半正定、定唔定。<a href='ch0-background.html'>第 3 章</a>", "copper"),
    ("big-M 計算器", "填入上下界，話你知 M 嘅最細安全值同點樣寫模型。<a href='ch2-ip.html'>第 2 章</a>", "copper"),
    ("KKT 助手", "自動搵駐點、計 λ、再喺臨界方向做二階測試。<a href='ch6-constrained.html'>第 3 章 §3.4–3.5</a>", "copper"),
    ("自測測驗", "36 條題型，即時計分同逐條解析。<a href='quiz.html'>入去做</a>", "copper"),
    ("公式速查表", "25 條核心公式，打個字就出。<a href='formulas.html'>入去查</a>", "copper"),
]) + r"""

<div class="rule">全課程地圖</div>

<p>
  講義有五章，但考試分佈唔平均。整數規劃（第 2 章）大約佔四分之一分數，而且都係“程序要求最多”嘅部分 ——
  手畫圖、big-M 推導、分支定界樹。其餘四分之三屬於非線性規劃（第 3 章），
  數學上比較統一但廣度大得多：導數與 Hessian、二階最優性條件、六種線搜索法、下降演算法，
  以至拉格朗日乘子同 KKT 條件。
</p>

<div class="note note--key">
  <p class="note__label">點樣對返講義</p>
  <p style="margin:0">
    呢個網站嘅編號<strong>跟講義原樣</strong>：第 2 章 = Integer Programming，
    第 3 章 = Nonlinear Programming（再分 §3.1 數學基礎、§3.2 一維無約束、
    §3.3 多維無約束、§3.4 等式約束、§3.5 不等式約束）。
    動態規劃同馬爾可夫鏈喺 2018 舊版講義係第 4、5 章，
    今年講義重新編過章就冇再單獨出 —— 但佢哋係<strong>今年作業四同作業五</strong>嘅內容，
    而且考試章程寫明 <strong>Scope: All materials</strong>，所以一樣要溫，
    內容喺<a href="dpmk.html">動態規劃與馬爾可夫鏈</a>。
  </p>
</div>

""" + index_list([
    ("講義第 2 章 — 整數規劃", [
        ("§2", "ch2-ip.html", "整數規劃建模",
         "點樣將一個故事寫成模型。BIP、PIP、MIP 嘅標準式；二元編碼；either-or 約束；if-then 邏輯；固定成本問題；以及點樣揀啱 big-M 常數，令你嘅答案經得起查。",
         "9 種題型 · 通常佔 15 至 26 分"),
        ("§2", "ch3-bnb.html", "列舉法與分支定界",
         "窮舉列舉表、LP 鬆弛、三個 fathom 測試，同埋點樣畫一棵 marker 睇得明嘅分支定界樹 — 一個節點一張圖。",
         "程序要求最多、風險最高嘅部分"),
    ]),
    ("講義第 3 章 — 非線性規劃", [
        ("§3.1", "ch0-background.html", "數學基礎",
         "集合、凸性、泰勒定理，同判斷正定嘅三個方法 — Sylvester 準則、特徵值測試、主子式測試 — 每個都附上所需條件。",
         "第二部分所有內容嘅地基"),
        ("§3.2", "ch4-nlp-1d.html", "一維無約束最優化",
         "六種線搜索法並排比較：窮舉、二分、斐波那契、黃金分割、平分、假位置法。區間運算、函數求值次數、收斂率對照表。",
         "2017 年至今每份試卷都有"),
        ("§3.3", "ch5-nlp-nd.html", "多維無約束最優化",
         "最陡下降法、牛頓法，同兩個保證全域收斂嘅修補方法：線搜索同修正 Hessian。牛頓法幾時會崩，同埋點樣補救。",
         "通常只要求做一次迭代"),
        ("§3.4–3.5", "ch6-constrained.html", "約束最優化",
         "等式約束嘅拉格朗日乘子條件、不等式約束嘅 KKT 條件，以及只限於臨界方向（切空間）嘅二階判別法。",
         "通常就係最後一題"),
    ]),
    ("今年評核內容 — 全範圍必溫", [
        ("DP", "dpmk.html", "動態規劃",
         "貝爾曼最優性原理、階段／狀態／決策／轉移方程／遞推關係／邊界條件六要素，"
         "再倒推砌表。有兩個完整手算例子（貨物分配、牛奶分配），可以自己砌表試多次。",
         "今年作業四 · 考試章程寫 Scope: All materials"),
        ("Markov", "dpmk.html", "馬爾可夫鏈",
         "狀態轉移機率矩陣、n 步轉移、穩態分佈、吸收鏈同基本矩陣。"
         "今年作業五就係呢類題（機台故障），答題簿要求寫出矩陣同聯立方程。",
         "今年作業五 · 考試章程寫 Scope: All materials"),
        ("MDP", "dpmk.html", "馬爾可夫決策過程",
         "狀態集、決策集、轉移機率、收益、折扣因子五樣嘢，同 Bellman 最優方程。"
         "內容較簡，通常唔會獨立出題。",
         "舊版 §5.8 · 簡介為主"),
    ]),
    ("參考資料", [
        ("附錄", "formulas.html", "公式速查表",
         "全科 25 條核心公式一頁紙，每條都有中文解釋同埋“幾時用”。可以打字搜尋。",
         "開卷考試必備"),
        ("附錄", "quiz.html", "自測測驗",
         "36 條題型，即時計分，每條都有完整解析同返去邊度補。",
         "做完一遍再睇逐題解"),
        ("附錄", "past-papers.html", "歷屆試卷",
         "三份舊卷逐題拆解，標明每條題目對應邊一章，並附建議溫習次序。",
         "2122 · 1718 · 2526"),
        ("附錄 D", "library.html", "PDF 資料庫",
         "121 份 PDF：五個年份嘅講義、每代十一份教程、五份作業同解答、三份試卷同你自己嘅批改稿。",
         "全部可線上查閱"),
        ("附錄 E", "exam-day.html", "考試日須知",
         "可以帶咩、計算機登記、答題簿規則、圖紙規定、缺席程序，以至一張可以印出嚟帶入體育館嘅清單。",
         "考前一晚再睇一次"),
    ]),
]) + r"""

<div class="rule">2526 終期試逐題完整解答</div>

<p>
  <strong>2526final.pdf</strong> 係最近一份考試，亦係最能預測你將會面對嘅一份。
  <a href="exam-final-2526.html">完整逐題解</a> 重現五條題目嘅每一行官方解答、分數分配，
  同埋學生最容易失分嘅位。每一步都有編號，每一題結尾都有答案欄。
</p>

<div class="grid grid--3">
  <div class="card">
    <p class="card__tag">第 1 題 · 15 分</p>
    <h3>產品組合 + big-M</h3>
    <p>將一個生產問題寫成 IP 模型，再加“最多只做兩種產品”嘅線性限制，並且要有理據地計出 big-M 上界。</p>
    <p class="chap__meta">答案：M₁ = 50，M₂ = 80，M₃ = 75</p>
    <a class="card__link" href="exam-final-2526.html#q1">睇解答</a>
  </div>
  <div class="card">
    <p class="card__tag">第 2 題 · 16 分</p>
    <h3>窮舉列舉</h3>
    <p>一個三變數整數規劃，用完全列舉法求解。計出每個變數上界嗰一步，同列舉表本身一樣值分。</p>
    <p class="chap__meta">答案：(2, 1, 1)，z = 9</p>
    <a class="card__link" href="exam-final-2526.html#q2">睇解答</a>
  </div>
  <div class="card">
    <p class="card__tag">第 3 題 · 16 分</p>
    <h3>斐波那契搜索</h3>
    <p>先用微積分搵出極小點，再用斐波那契搜索法做四次函數求值。</p>
    <p class="chap__meta">答案：x* = 4.505</p>
    <a class="card__link" href="exam-final-2526.html#q3">睇解答</a>
  </div>
  <div class="card">
    <p class="card__tag">第 4 題 · 34 分</p>
    <h3>凸性與牛頓法</h3>
    <p>全份卷最大嘅一題：梯度、Hessian、用首領主子式證明嚴格凸性、黃金分割法做線搜索，同埋一次牛頓迭代連線搜索。</p>
    <p class="chap__meta">答案：x(1) = [0.144, −0.32]ᵀ</p>
    <a class="card__link" href="exam-final-2526.html#q4">睇解答</a>
  </div>
  <div class="card">
    <p class="card__tag">第 5 題 · 19 分</p>
    <h3>拉格朗日乘子</h3>
    <p>等式約束問題：Lagrangian、一階必要條件、兩個局部極值點，再喺切空間上做二階充分性判別。</p>
    <p class="chap__meta">答案：(±1, 0) 兩個都係嚴格局部極小</p>
    <a class="card__link" href="exam-final-2526.html#q5">睇解答</a>
  </div>
  <div class="card">
    <p class="card__tag">考試章程抄件</p>
    <h3>考試資料一覽</h3>
    <p>日期、時間、地點、範圍同計算機登記死線，全部抄喺度，直接印出嚟睇就得。</p>
    <a class="card__link" href="exam-day.html">睇清單</a>
  </div>
</div>

<div class="rule">建議溫習計劃</div>

""" + timeline([
    ("第 1–3 日", "由頭到尾讀完 2526 逐題解",
     "然後合埋書自己做晒五條題。呢份最接近真考試 —— 先做過，你就知邊幾章最需要時間。"),
    ("第 4–8 日", "第 2 章全部：建模技巧，然後列舉同分支定界",
     "所有圖都用紙重新畫一次。分支定界分數最集中、亦最機械，你隻手要用熟把尺。"),
    ("第 9–14 日", "第 3 章 §3.1 至 §3.5：基礎、線搜索、下降法、約束最優化",
     "佔全卷四分之三。呢幾章嘅作業題要用計時方式做。"),
    ("第 15 日", "如果仲未做，就登記你嘅計算機",
     "截止日係 12 月 5 日。冇第二次機會，當日亦冇後備機。"),
    ("第 16–18 日", "重讀公式速查表同考試日須知",
     "練習畫一整套方格紙。溫故知新，唔係學新嘢。到呢時你應該已經可以一眼認出題型。"),
]) + r"""

<div class="note note--warn">
  <p class="note__label">學術誠信</p>
  <p style="margin:0">
    呢個資料庫入面嘅講義、教程、作業解答同試卷都係課程本身嘅教學材料，只供你溫習之用，唔好轉發。
    每份作業都有簽署嘅原創聲明，而大學對使用 AI 協助完成作業有明確政策 ——
    提交作業前請先睇清楚老師嘅具體指示。
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "index.html"
    out.write_text(page(
        slug="index.html",
        title="主頁",
        crumb="<b>SEEM3440</b> · 運籌學（二）· 終期試溫習",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
