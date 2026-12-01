#!/usr/bin/env python3
"""Build quiz.html — 互動自測測驗（選擇題 + 即時計分 + 解析）。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import page, note, table, rule, quiz, kcards, subhead

Q = [
    # ---------------- 整數規劃 ----------------
    dict(tag="第2章", a=1, opts=[
        "PIP 一定要有連續變數",
        "MIP 一定包含連續變數",
        "MIP 可以冇連續變數",
        "BIP 唔可以有二元變數",
    ], q="關於整數規劃三種類型，以下邊一項<strong>正確</strong>？",
       exp="<strong>MIP（混合整數規劃）</strong>係“可以包含”連續變數，唔係“一定包含”。"
           "MIP 嘅定義正正就係容許部分變數係連續嘅，所以一個純 BIP 都算 MIP 嘅特例。"
           "PIP 就係全部變數都係整數，冇連續變數。"),

    dict(tag="第2章", a=2, opts=[
        "加一個鬆弛變數 s ≥ 0 就得",
        "加一個二元變數 y，同時令 LHS ≤ M(1 − y)",
        "將不等式改寫成等式",
        "乘一個好大嘅常數",
    ], q="一條 <span class='sym'>≥</span> 型約束要建模成一個<strong>唔需要 big-M</strong>嘅模型，"
        "應該點做？",
       exp="<span class='sym'>≥</span> 型約束通常唔加鬆弛變數就得 —— 因為方向本身已經限制咗變數。"
           "big-M 係用嚟處理<strong>邏輯</strong>（either-or、if-then）嘅，唔係用嚟處理普通資源約束。"
           "如果題目要求用 indicator 變數，咁就係選項 B 嗰種寫法。"),

    dict(tag="第2章", a=0, opts=[
        "y = 1 表示“唔做”，y = 0 表示“做”",
        "y = 1 表示“做”，y = 0 表示“唔做”",
        "y 嘅值唔重要",
        "y 必須等於 x",
    ], q="二元變數 <span class='sym'>y<sub>j</sub></span> 通常點樣定義？",
       exp="標準慣例：<strong>yⱼ = 1 表示做活動 j，yⱼ = 0 表示唔做</strong>。"
           "咁寫大 M 目標函數 <span class='sym'>−M Σyⱼ</span> 的時候，先係自然咁激勵佢去做。"
           "如果你寫反咗，個 M 就會反效果。"),

    dict(tag="第2章", a=3, opts=[
        "y₁ + y₂ + y₃ ≤ 1",
        "y₁ + y₂ + y₃ = 1",
        "y₁ + y₂ + y₃ ≤ 2",
        "y₁ + y₂ + y₃ = 3",
    ], q="2526 終期試第 1 題要求“最多只做兩種產品”，正確嘅模型係邊個？"
        "（假設 y₁, y₂, y₃ 係三種產品嘅指示變數）",
       exp="“<strong>最多</strong>兩種”係一個 ≤ 約束，所以 <span class='sym'>y₁ + y₂ + y₃ ≤ 2</span>。"
           "如果寫 <span class='sym'>= 2</span> 就錯咗 —— 咁就變成“一定做兩種”。"
           "同理如果題目話“唔做”，就係 <span class='sym'>y = 0</span>；如果話“最多做一種”，就係 ≤ 1。"),

    dict(tag="第2章", a=1, opts=[
        "係，因為佢解唔到 LP",
        "唔係，因為佢有連續變數",
        "唔係，因為 LP 鬆弛緊係可行嘅",
        "唔知道",
    ], q="一個 MILP 問題可唔可以用線性規劃（LP）方法求解？",
       exp="<strong>可以</strong>。用 LP 鬆弛（即放寬所有整數限制）去求解，"
           "然後用分支定界去收緊 —— 呢個正正就係分支定界法嘅第一步。"
           "所以選項 A 錯，鬆弛一定係可行嘅（除非原問題本身就不可行）。"),

    # ---------------- 分支定界 ----------------
    dict(tag="第2章", a=2, opts=[
        "上界比現有最佳解差",
        "LP 鬆弛冇可行解",
        "LP 鬆弛嘅最優解係整數",
        "變數太多",
    ], q="分支定界嘅<strong>第三個 fathom 測試</strong>（fathom test 3）係邊個條件？",
       exp="測試 3：<strong>LP 鬆弛嘅最優解喺所有整數變數上都係整數</strong> —— "
           "咁我哋已經搵到呢個節點嘅最優解，可以 fathom（淘汰）佢。"
           "選項 A 係測試 1（用上界比較），B 係測試 2。"),

    dict(tag="第2章", a=1, opts=[
        "z̄* ≥ z*",
        "z̄* ≤ z*",
        "z̄* = z*",
        "無關係",
    ], q="LP 鬆弛問題嘅最優值 <span class='sym'>z̄*</span> 同原問題最優值 <span class='sym'>z*</span>"
        "有咩關係？",
       exp="鬆弛令可行域變大，所以最優值<strong>唔會變差</strong>：<span class='sym'>z̄* ≤ z*</span>。"
           "正因為咁，鬆弛值可以當做<strong>上界</strong>，用嚟 fathom 掉一啲唔會贏嘅節點。"),

    dict(tag="第2章", a=3, opts=[
        "只需要畫一個節點",
        "所有節點畫喺同一張紙上面",
        "每個節點用一整張方格紙，比例尺 2 cm = 1 單位",
        "用 A4 白紙，比例尺 1 cm = 1 單位",
    ], q="分支定界樹嘅<strong>繪圖規定</strong>係邊個？",
       exp="<strong>每個節點要一整張方格紙</strong>，比例尺 <strong>2 厘米 = 1 單位</strong>，"
           "軸要標明名稱同單位，約束邊界線同目標函數線要<strong>用尺畫</strong>，"
           "目標線要註明其 Z 值。用錯比例尺、冇用尺、或者幾張圖疊埋，"
           "成張圖會係 <strong>0 分</strong>。呢個係 2526 卷嘅評分準則。"),

    dict(tag="第2章", a=0, opts=[
        "必須返去對之前未 fathom 嘅節點重套測試 1",
        "唔需要做任何嘢",
        "要重新計 z* 但唔使再 fathom",
        "個程序會終止",
    ], q="測試 3 令現有最佳解變大之後，應該點做？",
       exp="<strong>必須返去對所有之前未 fathom 嘅節點重新套用測試 1</strong>，用新嘅 <span class='sym'>z*</span>。"
           "因為啱啱嗰啲節點嘅上界可能而家已經細過新嘅最佳解。"
           "漏咗呢一步係好常見、而且代價好大嘅錯。"),

    # ---------------- 數學基礎 ----------------
    dict(tag="第3章", a=1, opts=[
        "a₁₁ > 0 而 det(A) > 0",
        "a₁₁ > 0 而 det(A) ≥ 0",
        "所有主子式 ≥ 0",
        "特徵值全部 ≥ 0",
    ], q="一個實對稱 2×2 矩陣 <span class='sym'>A</span> 係<strong>正定</strong>嘅充要條件係？",
       exp="<strong>Sylvester 準則（首領主子式）</strong>：<span class='sym'>a₁₁ > 0</span> 且 "
           "<span class='sym'>det(A) = a₁₁a₂₂ − a₁₂² > 0</span>。"
           "選項 C 係半正定嘅條件（用所有主子式），D 係另一個測試但唔係 Sylvester 準則。"),

    dict(tag="第3章", a=0, opts=[
        "唔需要",
        "需要，而且要寫出所用嘅測試名",
        "需要，一定要用特徵值測試",
        "需要，一定要列出所有主子式",
    ], q="如果題目要求“prove that <span class='sym'>f</span> is strictly convex”"
        "而 Hessian 存在，你需要證明啲咩？",
       exp="因為 Hessian <span class='sym'>∇²f</span> <strong>正定</strong> 係嚴格凸嘅充分條件，"
           "所以要證明正定。答題時寫明所用嘅測試（例如 Sylvester 準則）同計算過程。"
           "唔需要特徵值測試 —— 呢個方法計特徵多項式，麻煩好多而且唔係 Sylvester 準則。"),

    dict(tag="第3章", a=2, opts=[
        "f(x) = x²",
        "f(x) = x",
        "f(x) = |x|",
        "f(x) = x³",
    ], q="以下邊一個函數<strong>唔係</strong>嚴格凸嘅？",
       exp="<span class='sym'>f(x) = |x|</span> 係凸嘅，但<strong>唔係</strong>嚴格凸 —— "
           "因為 <span class='sym'>f(−1) = f(1) = 1</span>，兩點之間嘅直線唔會低過函數值，"
           "等號成立。單調遞增唔等於嚴格凸。"
           "<span class='sym'>x³</span> 喺 ℝ 上更加唔係凸嘅（f″ = 6x 會變號）。"),

    dict(tag="第3章", a=1, opts=[
        "正定",
        "半正定",
        "不定",
        "負定",
    ], q="矩陣 <span class='sym'>A = [[3, −1], [−1, 3]]</span> 係乜嘢性質？",
       exp="<span class='sym'>a₁₁ = 3 > 0</span>，<span class='sym'>det = 3×3 − (−1)² = 8 > 0</span>，"
           "所以<strong>正定</strong>（特徵值 2 同 4）。"),

    # ---------------- 線搜索 ----------------
    dict(tag="第4章", a=2, opts=[
        "x₁ = a + τL₀",
        "x₁ = a + (1 − τ)L₀",
        "x₁ = b − τL₀",
        "x₁ = (a + b)/2",
    ], q="黃金分割搜索第一次求值點 <span class='sym'>x₁</span> 應該放喺邊？"
        "（<span class='sym'>τ = 0.618</span>，<span class='sym'>L₀ = b − a</span>）",
       exp="黃金分割：<span class='sym'>x₁ = a + τL₀</span>，<span class='sym'>x₂ = b − τL₀</span>。"
           "之後每次都將新點對稱放喺保留咗嘅區間入面。"
           "注意 τ = 0.618 係細嘅嗰個，唔係 1 − τ = 0.382。"),

    dict(tag="第4章", a=1, opts=[
        "L₀/F_N",
        "L₀/F_N + δ",
        "τL₀",
        "L₀/2",
    ], q="斐波那契搜索第 <span class='sym'>N</span> 個求值點之後，最終不確定區間嘅長度"
        "<span class='sym'>L<sub>N</sub></span> 係？（<span class='sym'>δ</span> 為容差修正）",
       exp="<span class='sym'>L<sub>N</sub> = L₀/F<sub>N</sub></span> 或 "
           "<span class='sym'>L₀/F<sub>N</sub> + δ</span>（視乎有冇加 δ 修正）。"
           "黃金分割就係 <span class='sym'>τ<sup>N−1</sup>L₀</span>，二分就係 <span class='sym'>L₀/2<sup>N</sup></span>。"
           "選項 C 係黃金分割第一次迭代嘅長度。"),

    dict(tag="第4章", a=3, opts=[
        "f(x₁) < f(x₂) ⇒ 保留 [a, x₂]",
        "f(x₁) < f(x₂) ⇒ 保留 [x₁, b]",
        "f(x₁) > f(x₂) ⇒ 保留 [a, x₂]",
        "兩邊都保留",
    ], q="淘汰法：若 <span class='sym'>f(x₁) < f(x₂)</span>，應該保留邊個區間？",
       exp="<strong>保留 [a, x₂]</strong>。因為 f 喺 x₂ 之前一直下降，"
           "極小點唔會喺 x₁ 左邊，所以 x₁ 嗰邊可以淘汰。"
           "呢個判斷寫唔寫出嚟係有分別嘅 —— 評分準則要求你寫出淘汰理由。"),

    dict(tag="第4章", a=0, opts=[
        "唔可以，因為 δ 固定咗",
        "可以，N 夠大便得",
        "唔可以，因為二分法太慢",
        "唔可以，因為要唔到導數",
    ], q="1718 終期試要求<strong>證明</strong>二分搜索用固定 δ 永遠達唔到容差 "
        "<span class='sym'>ε = 0.02</span>。點解？",
       exp="二分搜索嘅最終區間長度有<strong>下界 δ</strong>："
           "<span class='sym'>L<sub>N</sub> = (L₀/2<sup>N/2</sup> + δ)(1 − 1/2<sup>N/2</sup>)</span>。"
           "當 N → ∞，長度趨近 δ 而唔係 0。所以只要 δ &gt; ε，"
           "就永遠達唔到個容差 —— 呢個就係要你證明嘅嘢。"),

    dict(tag="第4章", a=2, opts=[
        "1",
        "1.618",
        "2",
        "無窮大",
    ], q="牛頓法嘅收斂階係幾多？",
       exp="牛頓法收斂階係 <strong>2</strong>（二次收斂）—— 前提係 <span class='sym'>x₀</span> 夠近 "
           "<span class='sym'>x*</span> 且 f″ 唔為零。"
           "假位置法係 <strong>1.618</strong>（黃金比例），平分法係 1。"),

    # ---------------- 多維 ----------------
    dict(tag="第5章", a=1, opts=[
        "x(0) − α∇f(x(0))",
        "x(0) − α[∇f(x(0))]ᵀ∇²f(x(0))⁻¹",
        "x(0) − ∇f(x(0))",
        "x(0) − α∇f(x(0))ᵀ∇²f(x(0))",
    ], q="牛頓法嘅迭代式 <span class='sym'>x(1) = x(0) + …</span> 應該點寫？",
       exp="牛頓法：<span class='sym'>x(k+1) = x(k) − α[∇f(x(k))]ᵀ∇²f(x(k))⁻¹</span>。"
           "最陡下降法就係 <span class='sym'>x(k+1) = x(k) − α∇f(x(k))</span>（冇 Hessian）。"
           "記得 <span class='sym'>∇²f</span> 必須<strong>正定</strong> 先保證下降。"),

    dict(tag="第5章", a=0, opts=[
        "方向一定係下降方向（局部）",
        "方向可能唔係下降方向",
        "一定會發散",
        "同 Hessian 冇關",
    ], q="如果 Hessian <span class='sym'>∇²f</span> 係<strong>半正定但唔係正定</strong>，"
        "牛頓方向 <span class='sym'>d = −[∇f]ᵀ∇²f⁻¹</span> 會點？",
       exp="如果 <span class='sym'>∇²f</span> 唔係正定，Hessian 就<strong>唔可逆</strong>，"
           "方向根本<strong>未定義</strong>（計唔到）。呢個就係點解牛頓法要加線搜索同"
           "修正 Hessian 嘅原因 —— 唔加嘅話，f 唔夠凹就會出事。"),

    dict(tag="第5章", a=3, opts=[
        "最陡下降法",
        "牛頓法",
        "共軛梯度法",
        "坐標下降法",
    ], q="以下邊種方法<strong>唔需要</strong>線搜索就保證收斂？",
       exp="<strong>牛頓法</strong>（配合正定 Hessian）唔需要線搜索就保證收斂 —— "
           "因為正定 Hessian 令每一步都係下降方向，步長 1 就得。"
           "最陡下降法如果唔加線搜索，步長細咗就慢、大咗就發散，唔保證收斂。"),

    dict(tag="第5章", a=2, opts=[
        "步長要細",
        "步長要適當",
        "步長無所謂",
        "唔使線搜索",
    ], q="最陡下降法要點樣先可以保證收斂？",
       exp="最陡下降法<strong>一定要配合線搜索</strong>先有保證。"
           "步長太細收斂慢，太大會發散 —— 正確做法係沿下降方向做一維線搜索，"
           "搵到令 f 最細嘅步長。"),

    # ---------------- KKT ----------------
    dict(tag="第6章", a=1, opts=[
        "∇f(x*) = 0",
        "∇f(x*) + Σλᵢ∇hᵢ(x*) = 0",
        "∇f(x*) − Σλᵢ∇hᵢ(x*) = 0",
        "∇²f(x*) = 0",
    ], q="等式約束問題嘅拉格朗日一階必要條件係邊個？"
        "（<span class='sym'>h(x) = 0</span>）",
       exp="<span class='sym'>∇f(x*) + Σλᵢ∇hᵢ(x*) = 0</span> —— 呢門課用 <strong>+ 號</strong> 慣例。"
           "選項 C 係用 − 號嘅教材，兩者差一個符號 flip，<strong>唔可以混用</strong>。"
           "2526 卷喺 <span class='sym'>x* = [±1, 0]ᵀ</span> 得到 <span class='sym'>λ* = 1</span>，就係用 + 號計。"),

    dict(tag="第6章", a=0, opts=[
        "只可以喺臨界方向上做",
        "可以對所有方向做",
        "唔需要做二階測試",
        "只可以喺座標軸方向做",
    ], q="等式約束問題嘅二階條件，<span class='sym'>y</span> 要滿足咩限制？",
       exp="<span class='sym'>y</span> 要滿足 <span class='sym'>∇hᵢ(x*)ᵀy = 0</span>（對每個 i）。"
           "呢啲就係<strong>臨界方向（切方向）</strong>，佢哋構成一個 (n − m) 維子空間。"
           "只喺呢個子空間上做二階測試 —— 將 Hessian 成體去測係錯嘅。"),

    dict(tag="第6章", a=3, opts=[
        "yᵀ∇²L y > 0",
        "yᵀ∇²L y < 0",
        "yᵀ∇²L y ≥ 0",
        "yᵀ∇²L y = 0",
    ], q="二階<strong>充分</strong>條件要求二次型點樣？",
       exp="<strong>充分</strong>條件：<span class='sym'>yᵀ∇²L y > 0</span>（對所有臨界方向）"
           "⇒ 嚴格局部極小點。"
           "<strong>必要</strong>條件就係 <span class='sym'>≥ 0</span>。"
           "如果係 = 0，就<strong>判斷唔到</strong> —— 要搵更高階導數。"),

    dict(tag="第6章", a=2, opts=[
        "μ = 0，約束唔起作用",
        "g(x) = 0，約束起作用",
        "兩者都要試",
        "唔使理 μ",
    ], q="KKT 條件入面，點樣決定一條不等式約束“起作用”定“唔起作用”？",
       exp="睇互補鬆弛條件 <span class='sym'>μⱼgⱼ(x) = 0</span>："
           "<strong>μⱼ = 0</strong> 意味住約束<strong>唔起作用</strong>（gⱼ 可以 <  0）；"
           "<strong>gⱼ(x) = 0</strong> 意味住約束<strong>起作用</strong>。"
           "答題時要<strong>逐條約束分兩種情況</strong>去搵候選點，再驗證邊啲符合 KKT。"),

    # ---------------- 題型辨識 ----------------
    dict(tag="題型", a=1, opts=[
        "最速下降法",
        "斐波那契搜索",
        "牛頓法",
        "二分搜索",
    ], q="考試題目寫明“with <strong>N function evaluations</strong>”—— 呢個描述最可能指邊種方法？",
       exp="“with N function evaluations”係<strong>縮區間法</strong>嘅特徵：斐波那契、黃金分割、"
           "二分、窮舉 —— 全部都預先定咗 N 個求值。"
           "如果題目點名咗邊種方法，就用嗰種 —— <strong>唔好用“更好”嗰種代替</strong>。"
           "最速下降法同牛頓法屬於下降演算法，唔係縮區間法。"),

    dict(tag="題型", a=3, opts=[
        "列舉所有整數點",
        "解 LP 鬆弛",
        "畫分支定界樹",
        "寫 big-M 數值",
    ], q="“Exhaustive enumeration”同“Branch and bound”嘅分別喺邊？",
       exp="<strong>窮舉列舉</strong>：檢查<em>每一個</em>整數組合，砌一張表。"
           "<strong>分支定界</strong>：解 LP 鬆弛、用上界 fathom 節點、分支再分枝，砌一棵樹。"
           "兩者都要求你畫圖，但分支定界要<strong>每個節點一整張方格紙</strong>。"),

    dict(tag="題型", a=0, opts=[
        "精確值，或者至少準確至 3 個有效數字",
        "四捨五入到小數點後兩位",
        "保留三位小數",
        "任何精度都可以",
    ], q="考試對數值答案嘅精度要求係？",
       exp="要<strong>精確值</strong>，或者至少準確至 <strong>3 個有效數字</strong>。"
           "寫 <span class='sym'>0.667</span> 當成 2/3 係唔夠嘅；"
           "最好直接寫分數或者精確值（例如 <span class='sym'>x* = 17/26</span>）。"),

    dict(tag="題型", a=2, opts=[
        "每題另起一頁，頂部寫題號",
        "可以寫喺同一頁",
        "寫完一題先可以寫下一題",
        "冇規定",
    ], q="答題簿嘅格式要求係？",
       exp="<strong>每題另起一頁，並在每頁頂部清楚寫上題號。</strong>"
           "唔寫題號會直接扣分 —— 尤其係有五題、而且有大量圖嘅情況。"),

    dict(tag="DP", a=1, opts=[
        "由第一個階段開始，逐階段向後推",
        "由最後一個階段開始，逐階段向前推（倒推法）",
        "邊行邊計，唔需要預先砌表",
        "隨意，兩種都得",
    ], q="動態規劃嘅<strong>倒推法</strong>（backward recursion）係點樣行嘅？",
       exp="倒推法係<strong>由最後一個階段開始</strong>砌起。"
           "先計「仲得一個階段」時每個狀態嘅最優值，再向前一個階段推。"
           "砌出嘅表係「階段 × 狀態」，每一格都係「本階段收益 + 下一階段最優值」嘅最大值。"
           "向前推嘅原因好簡單：最後一個階段嘅答案唔需要靠任何後續決定，所以可以先計。"),

    dict(tag="DP", a=2, opts=[
        "狀態越多越好，咁樣最靈活",
        "狀態一定要細過收益",
        "狀態要足以決定「由呢度開始仲可以做咩」，唔可以兩個唔同時點共用同一狀態",
        "狀態同階段數目一樣就夠",
    ], q="揀 DP 嘅<strong>狀態</strong>（state）嗰陣，最重要嘅判準係咩？",
       exp="有效狀態嘅條件係：<strong>由同一個狀態出發，之後仲有咩選擇係完全一樣嘅</strong>。"
           "如果兩個唔同時點雖然狀態標籤一樣，但之後嘅可行選擇唔同，咁就要拆開做兩個狀態。"
           "狀態太細會失去「由呢度可以做咩」嘅資訊，太大會令表爆炸 —— "
           "呢個就係 DP 最核心嘅建模技巧。"),

    dict(tag="Markov", a=0, opts=[
        "P(i,j) = 由狀態 i 一步去到狀態 j 嘅機率，每行加埋等於 1",
        "P(i,j) = 由狀態 j 一步去到狀態 i 嘅機率，每行加埋等於 1",
        "P(i,j) = 狀態 i 同 j 之間嘅相關係數",
        "P(i,j) = 狀態 i 停留喺 j 嘅期望時間",
    ], q="馬爾可夫鏈嘅轉移機率矩陣 <span class='sym'>P</span>，"
       "<span class='sym'>P<sub>ij</sub></span> 應該點理解？",
       exp="<span class='sym'>P<sub>ij</sub> = P(X<sub>t+1</sub> = j | X<sub>t</sub> = i)</span>，"
           "即係「已知而家喺狀態 i，下一個時刻去狀態 j」嘅機率。"
           "係<strong>列</strong>睇：每一行加埋等於 1（由某個狀態出發，下一個狀態總係有一個）。"
           "寫表時記住呢個方向，就唔會整到轉置。"),

    dict(tag="Markov", a=1, opts=[
        "π = πP",
        "π = Pπ",
        "π = πP²",
        "π = π − P",
    ], q="穩態分佈（steady-state distribution）<span class='sym'>π</span> 滿足邊個方程？",
       exp="<strong>π = πP</strong>，即係「用 π 做分佈行一次轉移之後，分佈唔變」。"
           "配合 <span class='sym'>Σ π<sub>i</sub> = 1</span> 求解。"
           "要留意方向：<span class='sym'>π</span> 係<strong>行向量</strong>所以寫 <span class='sym'>πP</span>；"
           "如果用列向量就寫 <span class='sym'>π<sup>T</sup> = P<sup>T</sup>π<sup>T</sup></span>。"
           "計完之後一定要<strong>代返去驗算</strong> πP 係咪等於 π。"),

    dict(tag="Markov", a=3, opts=[
        "1.5",
        "2",
        "2.5",
        "3",
    ], q="吸收鏈：每一步有機率 <span class='sym'>0.5</span> 離開暫態狀態進入吸收狀態，"
       "其餘 <span class='sym'>0.5</span> 機率留返喺原狀。"
       "由暫態狀態出發到達吸收狀態嘅<strong>期望步數</strong>係幾多？",
       exp="<strong>2 步。</strong>呢個係幾何分佈：期望 = <span class='sym'>1/p = 1/0.5 = 2</span>。"
           "用矩陣寫法：<span class='sym'>t = N(I − Q)<sup>−1</sup></span>，"
           "其中 <span class='sym'>Q</span> 係暫態之間嘅轉移矩陣、"
           "<span class='sym'>N = (I − Q)<sup>−1</sup></span> 係基本矩陣 —— "
           "呢條 <span class='sym'>(I − Q)<sup>−1</sup></span> 幾乎每次都一定考，記熟佢。"),

    dict(tag="題型", a=1, opts=[
        "12 月 5 日之前登記 1 至 2 部科學計算機",
        "完全唔需要登記",
        "考試當日登記就得",
        "可以登記 5 部",
    ], q="計算機登記嘅要求係？",
       exp="須於 <strong>12 月 5 日（六）</strong>前登記 <strong>1 至 2 部</strong>。"
           "只限科學計算機；不可與人共用，亦無後備。登記唔妥可能直接被判取消資格。"),
]

BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">自測</p>
  <h1>自測測驗</h1>
  <p class="masthead__lede">
    36 條題目，每一條都對應歷屆試卷真實出過嘅題型，或者係 DP／馬爾可夫鏈嘅核心概念。
    每條都有解析，答錯會即刻話你知錯喺邊同正確答案係咩。
    當係考前嘅快速體檢 —— 全部答啱先好過背書。
  </p>
</div>

<div class="note note--key">
  <p class="note__label">點樣用</p>
  <ul style="margin-bottom:0">
    <li>揀一個答案就鎖咗，<strong>即時顯示啱定錯</strong>，下面會出解析。</li>
    <li>上面嘅圓形計分器會實時更新百分比。</li>
    <li>全部答完之後，返去睇<strong>解析嗰啲你做錯咗</strong>嘅題 —— 嗰啲先係你嘅弱項。</li>
    <li>80% 以上：可以直接衝去寫答題簿。50% 以下：建議先重讀
      <a href="formulas.html">公式速查表</a>。</li>
  </ul>
</div>

""" + quiz(Q) + r"""

<div class="rule">答錯咗？去邊度補</div>

<div class="grid grid--3">
  <div class="card">
    <p class="card__tag">整數規劃</p>
    <h3>第 2 章</h3>
    <p>9 種建模技巧、big-M 推導、either-or 同 if-then 邏輯。</p>
    <a class="card__link" href="ch2-ip.html">開啟</a>
  </div>
  <div class="card">
    <p class="card__tag">分支定界</p>
    <h3>列舉法同 B&amp;B</h3>
    <p>三個 fathom 測試、樹點點畫、圖紙規定同 0 分陷阱。</p>
    <a class="card__link" href="ch3-bnb.html">開啟</a>
  </div>
  <div class="card">
    <p class="card__tag">數學基礎</p>
    <h3>第 3 章</h3>
    <p>Sylvester 準則、凸性定義、集合性質 —— 全部要背。</p>
    <a class="card__link" href="ch0-background.html">開啟</a>
  </div>
  <div class="card">
    <p class="card__tag">線搜索</p>
    <h3>第 3 章 §3.2 一維無約束</h3>
    <p>六種方法、區間運算、收斂率對照表。可以用模擬器砌表。</p>
    <a class="card__link" href="ch4-nlp-1d.html">開啟</a>
  </div>
  <div class="card">
    <p class="card__tag">多維下降</p>
    <h3>第 3 章 §3.3 多維無約束</h3>
    <p>最陡下降、牛頓法、線搜索、修正 Hessian。</p>
    <a class="card__link" href="ch5-nlp-nd.html">開啟</a>
  </div>
  <div class="card">
    <p class="card__tag">約束最優化</p>
    <h3>第 3 章 §3.4–3.5 約束最優化</h3>
    <p>Lagrangian、KKT 條件、臨界方向同二階判別。</p>
    <a class="card__link" href="ch6-constrained.html">開啟</a>
  </div>
  <div class="card">
    <p class="card__tag">動態規劃</p>
    <h3>2018 舊版 第 4 章</h3>
    <p>貝爾曼原理、狀態設計、倒推法砌表。</p>
    <a class="card__link" href="dpmk.html">開啟</a>
  </div>
  <div class="card">
    <p class="card__tag">馬爾可夫鏈</p>
    <h3>2018 舊版 第 5 章</h3>
    <p>轉移矩陣、穩態分佈、吸收鏈同 MDP。</p>
    <a class="card__link" href="dpmk.html">開啟</a>
  </div>
</div>

<div class="rule">再深入啲</div>

""" + kcards([
    ("完整公式", "全科核心公式一頁紙，每條有中文解釋同“幾時用”。", "copper"),
    ("逐題解答", "2526 終期試五條題嘅完整官方解答拆解，每一步都有分數分配。", "copper"),
    ("歷屆試卷", "1718、2122、2526 三份舊卷逐題拆解，標明對應邊一章。", "copper"),
    ("線搜索模擬器", "自己砌表之前先喺度試一次，睇下淘汰過程點樣行。", "copper"),
]) + r"""
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "quiz.html"
    out.write_text(page(
        slug="quiz.html",
        title="自測測驗",
        crumb="<b>自測</b> · 36 題 · 即時計分",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out, "—", len(Q), "questions")
