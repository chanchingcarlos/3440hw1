#!/usr/bin/env python3
"""Build dpmk.html — 2018 舊版講義第 4–5 章：動態規劃、馬爾可夫鏈、馬爾可夫決策過程。

章號提醒：呢兩章喺 2018 年吳志光博士嘅講義係第 4、5 章；
2025–26 學年嘅現行講義重新編過章（第 2 章 IP、第 3 章 NLP 數學基礎、
第 4–6 章非線性規劃），DP／Markov 唔再出現。考試章程寫明
“Scope: All materials”，所以呢兩章一樣要溫。

所有數字都用 numpy 驗算過（見 build/verify_dpmk.py，120 項檢查全過）。
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from common import (page, docs, note, table, eq, formula, ans, trap, steps, rule,
                   subhead, tool, kcards, tabs, fold, toc_list, mc_calc, dp_table,
                   reset_terms)

reset_terms()

# =====================================================================
#  頁首
# =====================================================================
INTRO = r"""
<div class="masthead">
  <p class="masthead__eyebrow">今年評核內容 · DP／Markov／MDP · 全範圍必溫</p>
  <h1>動態規劃、馬爾可夫鏈<br>同馬爾可夫決策過程</h1>
  <p class="masthead__lede">
    今年<strong>作業四同作業五</strong>就係動態規劃同馬爾可夫鏈 ——
    即係話呢兩章係今年課程正式評核嘅一部分。
    2025–26 學年嘅講義重新編過章，冇再單獨出呢兩章，所以要靠 2018 舊版講義嘅內容補返概念。
    呢一頁補嘅就係嗰份概念教學，唔靠作業題碰運氣。
  </p>
  <p class="masthead__note">
    <strong>呢頁要點</strong>　DP 靠“寫齊六要素，再砌倒推表”；
    Markov 靠“砌轉移矩陣，再解聯立方程”。兩樣都係砌表嘅手藝，唔係公式題。
  </p>
</div>

<div class="note note--exam">
  <p class="note__label">點解要加呢兩章</p>
  <ul style="margin-bottom:0">
    <li>今年<strong>作業四</strong>（士多分配）就係<strong>動態規劃</strong>，
        今年<strong>作業五</strong>（機台故障）就係<strong>馬爾可夫鏈</strong> ——
        呢兩章係今年課程正式評核嘅內容，唔係補充材料。</li>
    <li>考試章程寫明 <strong>Scope: All materials</strong>，所以終期試一樣會考。</li>
    <li>DP 同 Markov 喺 2018 年舊版講義係第 4 章同第 5 章；
        2025–26 學年嘅講義重新編過章，冇再單獨出呢兩章。</li>
    <li>歷屆終期試（1718、2122）都冇出過呢類題目，
        所以只能靠 2018 舊版講義同今年作業嘅題型去掌握出題角度。</li>
  </ul>
  <p style="margin:.5rem 0 0">
    所以呢一頁係用舊版講義嘅內容補返概念教學：第一章講 DP，第二章講馬爾可夫鏈，
    第三章講馬爾可夫決策過程（MDP）。每章都有一個完整手算例子，
    全部數字都驗算過。
  </p>
</div>
"""

# =====================================================================
#  目錄同要點卡
# =====================================================================
TOC = toc_list([
    ("dp", "第一章 · 動態規劃"),
    ("dp-ex43", "1.3 手算：貨物分配"),
    ("dp-ex44", "1.4 手算：牛奶分配"),
    ("mk", "第二章 · 馬爾可夫鏈"),
    ("mk-steady", "2.4 穩態分佈"),
    ("mk-absorb", "2.6 吸收鏈"),
    ("mdp", "第三章 · 馬爾可夫決策過程"),
])

KCARDS = kcards([
    ("DP · 六要素",
     "階段、狀態、決策、轉移方程、遞推關係、邊界條件。<strong>缺一樣都扣分</strong>。",
     "copper"),
    ("DP · 方向",
     "倒推法：最後階段向前推（剩幾多嘢）；正推法：第一階段向後推（做咗幾多）。",
     ""),
    ("Markov · 矩陣",
     "行 = 由邊個狀態出發，列 = 去邊個狀態；<strong>每一行加埋要等於 1</strong>。",
     "teal"),
    ("Markov · 穩態",
     "解 <span class='sym'>π = πP</span> 加 <span class='sym'>Σπ = 1</span>；"
     "M + 2 條方程、M + 1 個未知數，所以<strong>有一條係多餘</strong>。", "teal"),
    ("Markov · 吸收",
     "重新排列狀態順序 → <span class='sym'>P = [N A; 0 I]</span> → "
     "<span class='sym'>(I − N)<sup>−1</sup></span> 乜都有。", "teal"),
    ("MDP · 關鍵",
     "行動會影響轉移機率，亦影響即時同未來收益；"
     "所以遞推式多咗一個 <span class='sym'>max<sub>k</sub></span>。", "moss"),
    ("出處",
     "全部來自 2018 年吳志光博士嘅講義第 4 章（76 頁）、"
     "第 5 章（82 頁）同 §5.8（24 頁）。", "amber"),
])

# =====================================================================
#  組裝各章
# =====================================================================
import dpmk_dp_a          # noqa: E402
import dpmk_dp_b          # noqa: E402
import dpmk_dp_c          # noqa: E402
import dpmk_mk_a          # noqa: E402
import dpmk_mk_b          # noqa: E402
import dpmk_mdp           # noqa: E402

DP_A = dpmk_dp_a.HEAD + dpmk_dp_a.SIX + dpmk_dp_a.RECUR
DP_B = dpmk_dp_b.EX43
DP_C = dpmk_dp_c.EX44
MK_A = dpmk_mk_a.MK_HEAD + dpmk_mk_a.MK_NSTEP + dpmk_mk_a.MK_CLASS
MK_B = dpmk_mk_b.MK_STEADY + dpmk_mk_b.MK_PASSAGE + dpmk_mk_b.MK_ABSORB
MDP = dpmk_mdp.MDP

# =====================================================================
#  互動組件
# =====================================================================
MC_WIDGET = tool(
    "馬爾可夫鏈轉移矩陣計算器",
    mc_calc(P=[[0.8, 0.2], [0.6, 0.4]], states=["0 乾", "1 雨"], n=2),
    badge="互動",
    hint="改 P 同 n 睇吓 Pⁿ 點樣變。預設就係天氣問題嘅轉移矩陣。",
)

DP_WIDGET = tool(
    "貝爾曼倒推表生成器",
    dp_table(items=[
        {"name": "貨物 1（每單位 65，佔 2 容量）", "v": 65, "w": 2},
        {"name": "貨物 2（每單位 30，佔 1 容量）", "v": 30, "w": 1},
        {"name": "貨物 3（每單位 80，佔 3 容量）", "v": 80, "w": 3},
    ], Y=5, sense="max"),
    badge="互動",
    hint="用“名稱:單位收益:單位消耗”格式輸入，最多 40 單位資源。"
         "預設就係 Example 4.3 嘅三種貨物。",
)

MC_WIDGET2 = tool(
    "吸收鏈計算器（附帶基本矩陣）",
    mc_calc(P=[[0.2, 0.1, 0.7, 0.0],
               [0.1, 0.2, 0.5, 0.2],
               [0.0, 0.0, 1.0, 0.0],
               [0.0, 0.0, 0.0, 1.0]],
           states=["1", "2", "0 吸收", "3 吸收"], n=5),
    badge="互動",
    hint="呢個係信用評級問題嘅重排矩陣（Example 5.29）。"
         "將 n 調大就會見到 Pⁿ 收斂去吸收概率。",
)

WIDGETS = r"""
<div class="subhead"><span class="subhead__n">工具</span><h2>互動計算器</h2></div>

<p>
  下面三個工具可以即刻驗證你手算嘅答案。
  如果你砌嘅表同計算器出嚟唔同，就一定有一邊錯 —— 呢個係最好嘅自查方法。
</p>
"""

# =====================================================================
#  期末總結
# =====================================================================
SUMMARY = r"""
<div class="rule">三章總結</div>

<div class="tbl-wrap"><table>
  <caption>DP / Markov / MDP 對照表</caption>
  <thead><tr><th></th><th>動態規劃</th><th>馬爾可夫鏈</th>
    <th>馬爾可夫決策過程</th></tr></thead>
  <tbody>
    <tr><td><strong>你做緊乜</strong></td>
      <td>拆解多階段決策問題</td><td>描述狀態隨機演變</td>
      <td>控制狀態隨機演變</td></tr>
    <tr><td><strong>核心結構</strong></td>
      <td>六要素 ＋ 倒推表</td><td>轉移矩陣 <span class="sym">P</span></td>
      <td>轉移矩陣 <span class="sym">P<sup>k</sup></span> ＋ 收益 <span class="sym">R<sup>k</sup></span></td></tr>
    <tr><td><strong>關鍵式</strong></td>
      <td><span class="sym">f<sub>j</sub> = max<sub>x</sub>
      {r<sub>j</sub>(x) + f*<sub>j+1</sub>}</span></td>
      <td><span class="sym">P<sup>(n)</sup> = P<sup>n</sup></span>、
        <span class="sym">π = πP</span></td>
      <td><span class="sym">f<sub>t</sub>(i,k) = v<sup>k</sup><sub>i</sub> +
        Σ<sub>j</sub> p<sup>k</sup><sub>ij</sub> f*<sub>t+1</sub>(j)</span></td></tr>
    <tr><td><strong>方向</strong></td>
      <td>倒推（後往前）</td><td>冇方向，但有極限</td>
      <td>有限期倒推；長期窮舉策略</td></tr>
    <tr><td><strong>典型題</strong></td>
      <td>資源分配、設備更換、存貨</td>
      <td>天氣、賭博、機台故障、信用評級</td>
      <td>園丁施肥、廣告投放</td></tr>
  </tbody>
</table></div>

<h3>考試寫題自檢清單</h3>

<ol>
  <li>DP 題：有冇寫齊<strong>六要素</strong>（階段、狀態、決策、轉移、遞推、邊界）？
    目標 <span class="sym">f*<sub>1</sub>(Y)</span> 寫咗未？</li>
  <li>DP 題：砌表嗰陣，每一格嘅<strong>計數過程</strong>寫咗未？
    唔好淨係填數字。</li>
  <li>Markov 題：轉移矩陣<strong>行同列冇掉轉</strong>？
    每行加埋係咪等於 1？</li>
  <li>Markov 題：解穩態方程嗰陣，講明咗<strong>刪走邊條</strong>方程。</li>
  <li>Markov 題：如果係吸收鏈，有冇<strong>重新排列狀態順序</strong>？</li>
  <li>MDP 題：一步期望收益係咪用
    <span class="sym">Σ<sub>j</sub> p<sub>ij</sub> r<sub>ij</sub></span>
    （逐格相乘）而唔係矩陣乘積？</li>
  <li>MDP 題：答嘅係<strong>有限期</strong>定<strong>長期</strong>？寫低咗未？</li>
</ol>

<div class="note note--exam">
  <p class="note__label">同其他頁嘅關係</p>
  <p style="margin:0">
    呢一頁係<strong>概念教學</strong>。
    <a href="hw-guide.html#hw4">作業四逐步解</a>有 DP 嘅完整手算題目
    （士多投資同機台維修），
    <a href="hw-guide.html#hw5">作業五逐步解</a>有 Markov 鏈嘅完整手算題目
    （機台狀態同賭徒破產）。
    兩邊嘅數字唔重複，可以對住練。
  </p>
</div>
"""

REFS = docs([
    ("assets/pdf/lec-ch04-dynamic-programming-2018.pdf",
     "2018 舊版講義 · 第 4 章 動態規劃", "76 頁；本頁第一章出處"),
    ("assets/pdf/lec-ch05-markov-chains-2018.pdf",
     "2018 舊版講義 · 第 5 章 馬爾可夫鏈", "82 頁；本頁第二章出處"),
    ("assets/pdf/lec-ch05b-markov-decision-2018.pdf",
     "2018 舊版講義 · §5.8 馬爾可夫決策過程", "24 頁；本頁第三章出處"),
    ("assets/pdf/lec-ch04.pdf",
     "2025–26 現行講義 · 第 4 章 一維無約束", "對照：現行講義冇 DP 同 Markov"),
    ("assets/pdf/lec-ch05.pdf",
     "2025–26 現行講義 · 第 5 章 多維無約束", "對照：同上"),
])

# =====================================================================
#  build
# =====================================================================
def build_body():
    return "\n".join([
        INTRO,
        TOC,
        KCARDS,
        f'<section id="dp">\n{DP_A}\n{DP_B}\n{DP_C}\n</section>',
        f'<section id="mk">\n{MK_A}\n{MK_B}\n</section>',
        f'<section id="mdp">\n{MDP}\n</section>',
        WIDGETS,
        MC_WIDGET,
        DP_WIDGET,
        MC_WIDGET2,
        SUMMARY,
        rule("原文出處"),
        REFS,
    ])


if __name__ == "__main__":
    HERE = pathlib.Path(__file__).parent
    out = HERE.parent / "dpmk.html"
    out.write_text(
        page(
            slug="dpmk.html",
            title="動態規劃、馬爾可夫鏈同馬爾可夫決策過程",
            crumb="<b>DP／Markov／MDP</b> · 今年評核內容",
            body=build_body(),
        ),
        encoding="utf-8",
    )
    print("wrote", out)
