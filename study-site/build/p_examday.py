#!/usr/bin/env python3
"""Build exam-day.html — 考試日須知。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import page, docs, note, table, formula, ans, trap, steps, rule

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">考試安排 · 12 月 17 日（四）</p>
  <h1>考試日須知</h1>
  <p class="masthead__lede">
    呢一頁講晒考試日嗰啲同數學無關嘅嘢：可以帶咩、唔可以帶咩、答題簿點運作，
    同埋考試前本身要處理嘅死線。
  </p>
</div>

<div class="spec">
  <p class="spec__t">一覽</p>
  <dl>
    <dt>日期</dt><dd>12 月 17 日（四）</dd>
    <dt>時間</dt><dd>12:30 – 14:30（共 2 小時）</dd>
    <dt>地點</dt><dd>大學體育館</dd>
    <dt>到達時間</dt><dd>至少提早 15 分鐘，即 12:15 前</dd>
    <dt>計算機登記</dt><dd><strong>12 月 5 日（六）</strong>之前</dd>
    <dt>期中考</dt><dd><strong>今年冇期中考</strong>（Fall 2026 無 Mid-Term Examination）</dd>
    <dt>範圍</dt><dd><strong>全部內容</strong>（考試章程寫 “Scope: All materials”）</dd>
  </dl>
</div>

<div class="note note--warn">
  <p class="note__label">範圍：全部內容</p>
  <p style="margin:0">
    考試章程寫住 <strong>Scope: All materials</strong>，即係<strong>課程全部內容都會考</strong>，
    包括動態規劃同馬爾可夫鏈（2018 舊版講義嘅第 4、5 章）。
    歷屆終期試雖然冇出過呢兩章嘅題目，但<strong>唔代表唔會考</strong> ——
    今年課程已經重新編排過章節（見
    <a href="dpmk.html">動態規劃與馬爾可夫鏈</a>），所以要照全部內容溫。
  </p>
</div>

<div class="rule">准帶與禁帶</div>

""" + table("", ["", "物品", "細節"], [
    ["<strong style='color:var(--ok)'>准</strong>", "紙本書冊與筆記",
     "開卷。只可以帶紙本副本。"],
    ["<strong style='color:var(--ok)'>准</strong>", "已登記嘅計算機",
     "每人 1 至 2 部，須事先登記。只限科學計算機。"],
    ["<strong style='color:var(--no)'>禁</strong>", "電腦、平板、iPad、智能手機、智能手錶",
     "<strong>一律不准。</strong> 其他所有電子器材同樣禁止。"],
    ["<strong style='color:var(--no)'>禁</strong>", "任何數碼形式嘅資料",
     "嚴禁。包括手機上嘅 PDF、電子閱讀器筆記、雲端共享文件。"],
    ["<strong style='color:var(--no)'>禁</strong>", "共用計算機",
     "考生之間不可共用。"],
    ["<strong style='color:var(--no)'>禁</strong>", "後備計算機",
     "<strong>一概不提供。</strong> 你部壞咗就冇第二部。"],
    ["<strong style='color:var(--no)'>禁</strong>", "未登記嘅計算機",
     "使用未登記嘅計算機不獲允許，亦有可能被取消資格。"],
], aligns=["c", "l", "l"]) + r"""

<div class="note note--warn">
  <p class="note__label">計算機登記 — 最易中伏嘅死線</p>
  <p>
    你必須喺 <strong>12 月 5 日（六）</strong>之前，為終期試登記 <strong>1 至 2 部計算機</strong>。
    只有列喺
    <a href="https://www1.se.cuhk.edu.hk/~ckng/calculator.pdf" target="_blank" rel="noopener">Approved Calculators List</a>
    上面嘅計算機先會被接受。一般而言，貼有
    <strong>"H.K.E.A.A. APPROVED"</strong> 標籤嘅計算機係可以接受嘅。
  </p>
  <p style="margin:0">
    <strong>本課程不接受非科學計算機。</strong> 即使係獲批準用於其他科目嘅普通四則運算
    計算機，都會被拒絕。
  </p>
</div>

<div class="rule">作答格式與數值慣例</div>

""" + table("", ["要求", "實際操作"], [
    ["每題另起一頁", "每條題目都開新一頁。唔好將兩條題目寫在同一頁。"],
    ["頁頂寫題號", "喺<em>每</em>頁頂部清楚寫低題號。如果頁數延續，都要再寫一次。"],
    ["數值答案", "須為精確值，或至少準確至 <strong>3 個有效數字</strong>（除非題目另有說明）。"],
    ["要有足夠步驟", "要攞满分就必須展示足夠嘅中間步驟。只寫答案得唔到幾多分。"],
    ["交回所有紙", "題目紙、草稿紙、答題簿同方格紙都要一併交回。"],
], aligns=["l", "l"]) + r"""

<div class="rule">方格紙規則</div>

<p>
  如果你份卷有分支定界或者圖形題，畫圖嘅規定係硬性嘅。任何一項做錯，
  成張圖就係 <strong>0 分</strong> —— 就算數學完全啱都一樣。
</p>

""" + table("", ["規則", "要求"], [
    ["用紙", "<strong>每個分支定界節點用一整張方格紙。</strong> 一個節點，一張紙。"],
    ["比例", "<strong>2 厘米 = 1 單位。</strong> 比例尺用錯就係 0 分。"],
    ["用尺", "<strong>用尺</strong>畫出<strong>所有</strong>約束邊界線同最優目標函數線。唔用尺畫就係 0 分。"],
    ["唔好合併", "<strong>唔可以將幾張圖合併埋一張。</strong> 咁做就係 0 分。"],
    ["唔好草圖", "唔可以喺答題簿上草圖。圖一定要畫喺方格紙上。"],
    ["坐標軸", "兩條軸都要標明名稱同正確單位。"],
    ["目標線", "畫出最優目標函數線，並<strong>註明其 Z 值</strong>。"],
    ["可行域", "可行嘅話：塗上陰影，或者展示所有函數約束同符號約束嘅可行方向。"],
    ["不可行", "不可行嘅話：必須展示<strong>所有</strong>約束嘅可行方向，以證明不可行。"],
    ["最優解", "清楚標出所有最優解（如果有嘅話）。"],
], aligns=["l", "l"]) + r"""

<div class="note note--exam">
  <p class="note__label">實戰提示</p>
  <p style="margin:0">
    帶兩把有直邊嘅尺、一支铅笔畫輔助線，同一塊好嘅擦膠。
    先畫好坐標軸，然後用尺畫約束線，<em>之後</em>先計任何嘢。
    2121–22 份卷畀咗 26 分一棵分支定界樹，即係每個節點大約 5 分淨係畀畫圖。
  </p>
</div>

<div class="rule">缺席與補考</div>

""" + steps([
    ("以書面形式向 REGISTRAR 申請",
     "如果你無法應考，必須<strong>於考試日期起 5 個工作日內</strong>，以書面形式向 REGISTRAR "
     "申請批准缺席。"),
    ("因病或因傷須附醫生信",
     "如因病或受傷，申請<strong>必須</strong>附上醫生信，證明你未能應考。"),
    ("同時通知老師",
     "你亦必須<strong>於考試日期起 5 個工作日內</strong>通知<strong>你嘅老師</strong>，"
     "俾佢可以預先準備補考卷。"),
    ("查閱大學規例",
     "詳情見 <a href='http://www.res.cuhk.edu.hk/en-gb/examinations/information' "
     "target='_blank' rel='noopener'>res.cuhk.edu.hk — 考試資訊</a>。"),
]) + r"""

<div class="note note--warn">
  <p class="note__label">兩個死線，同樣都係五個工作日</p>
  <p style="margin:0">
    好多人做咗向 REGISTRAR 嘅申請就唔記得通知老師，或者掉轉頭。
    <strong>兩樣都要做</strong>，而且兩樣嘅五個工作日都係由考試日期起計。
    漏咗任何一樣，都可能失去補考資格。
  </p>
</div>

<div class="rule">可以印出嚟嘅清單</div>

""" + note("要帶", """
<ul style="margin-bottom:0">
<li><span class="tick tick--ok">准</span> 已登記嘅計算機（1 至 2 部），電芯新嘅</li>
<li><span class="tick tick--ok">准</span> 印出嘅講義 — 2025–26 現行版（第 2 章 IP、第 3 至 6 章 NLP）＋ 2018 舊版 DP／Markov 兩章</li>
<li><span class="tick tick--ok">准</span> 印出嘅教程筆記同作業解答</li>
<li><span class="tick tick--ok">准</span> 印出嘅 2526 終期試卷同解答</li>
<li><span class="tick tick--ok">准</span> 印出嘅公式速查表（呢個網站嘅<a href="formulas.html">公式頁</a>）</li>
<li><span class="tick tick--ok">准</span> 方格紙（多啲 — 每個 B&amp;B 節點一整張）</li>
<li><span class="tick tick--ok">准</span> 尺（兩把）、鉛筆、擦膠、黑色同藍色原子筆</li>
<li><span class="tick tick--ok">准</span> 學生證／准考證</li>
</ul>
""", "key") + r"""

""" + note("唔好帶", """
<ul style="margin-bottom:0">
<li><span class="tick tick--no">禁</span> 手機、智能手錶、平板、手提電腦 — 一部都唔得</li>
<li><span class="tick tick--no">禁</span> 耳機或任何收音設備</li>
<li><span class="tick tick--no">禁</span> 非科學計算機，就算當作後備都唔得</li>
<li><span class="tick tick--no">禁</span> 任何數碼副本 — 手機上、USB 手指、或者手錶都唔得</li>
</ul>
""", "warn") + r"""

<div class="rule">120 分鐘時間分配</div>

""" + table("", ["時間", "題目", "原因"], [
    ["0:00 – 0:15", "全卷睇一次", "決定做題次序。搵出你最快可以做埋嗰條題。"],
    ["0:15 – 0:30", "第 1 題（15 分）", "識得 big-M 推導嘅話，建模好快。呢啲分先袋住。"],
    ["0:30 – 0:50", "第 2 題（16 分）", "列舉係機械動作。但時間壓力之下表格好易寫錯。"],
    ["0:50 – 1:15", "第 3 題（16 分）", "斐波那契搜索要砌一張好仔細嘅表。"],
    ["1:15 – 2:05", "第 4 題（34 分）", "最大嗰條。有圖嘅話，時間就係喺度花。"],
    ["2:05 – 2:25", "第 5 題（19 分）", "拉格朗日乘子。時間唔夠就做 (a) 同 (b)，再寫低二階判別框架。"],
    ["2:25 – 2:30", "檢查", "每條題都有號、每頁有題號、坐標軸有單位、目標線有 Z 值。"],
], aligns=["l", "l", "l"]) + r"""

<div class="note note--key">
  <p class="note__label">最後五分鐘唔係可唔可以，而係必須預留</p>
  <p style="margin:0">
    漏咗頁頂題號、漏咗目標線嘅 Z 值、漏咗坐標軸單位 ——
    呢啲都係平時唔會留意、但一望就知嘅分。將檢查放入計劃之內，
    唔好靠“記得”。
  </p>
</div>

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/final-2526.pdf", "2526 終期試卷", "上面重現嘅指示原文"),
    ("assets/pdf/final-2122-solutions.pdf", "2121–22 終期試解答", "26 分嗰條畫圖題嘅示範解答"),
    ("assets/pdf/midterm-1718.pdf", "1717–18 期中考", "畫圖指示嘅原始版本"),
]) + r"""

<div class="note note--exam">
  <p class="note__label">今年課程改咗，舊題未必用得</p>
  <p style="margin:0">
    考試章程明講：<strong>“this year’s curriculum is new, so some questions in the past
    papers are no longer relevant.”</strong>
    即係話歷屆試卷入面啲題目，<strong>唔一定再適用</strong> —— 你要對照
    <a href="past-papers.html">歷屆試卷逐題拆解</a>睇清楚每條題對應邊一章，
    唔好將舊題嘅答案直接照抄。
  </p>
</div>

<div class="note note--key">
  <p class="note__label">返去考試</p>
  <p style="margin:0">
    <a href="index.html">主頁</a> ·
    <a href="exam-final-2526.html">2526 逐題解</a> ·
    <a href="past-papers.html">歷屆試卷</a> ·
    <a href="formulas.html">公式速查表</a> ·
    <a href="library.html">PDF 資料庫</a>
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "exam-day.html"
    out.write_text(page(
        slug="exam-day.html",
        title="考試日須知",
        crumb="<b>考試日</b> · 安排、規則與清單",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
