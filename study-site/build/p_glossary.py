#!/usr/bin/env python3
"""Build glossary.html — 術語對照表（英文專有名詞 ＋ 中文解釋）。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import (page, note, table, rule, filter_bar, TERMS, termlist,
                   docs)

# 分組：每個術語歸邊一章
CHAPTERS = [
    ("第 2 章 — 整數規劃", "ch2-ip.html", [
        "integer_programming", "linear_integer_programming",
        "mixed_integer_programming", "pure_integer_programming",
        "binary_integer_programming", "big_m_constant", "big_m_method",
        "indicator_variable", "either_or_constraint",
        "exhaustive_enumeration", "branch_and_bound", "lp_relaxation",
        "incumbent", "fathomed_node", "integer_feasible_solution",
        "binding_constraint", "assumed_integer_solution",
        "feasible_region", "objective_function", "constraint",
        "optimal_solution", "dual_problem",
    ]),
    ("第 3 章 — 數學基礎", "ch0-background.html", [
        "hessian_matrix", "sylvesters_criterion", "positive_definite",
        "positive_semidefinite", "indefinite", "saddle_point",
        "strict_convexity", "taylor_expansion", "stationary_point",
    ]),
    ("第 3 章 §3.2 — 一維無約束最優化", "ch4-nlp-1d.html", [
        "unconstrained_optimization", "line_search", "unimodal_function",
        "interval_of_uncertainty", "fibonacci_search",
        "golden_section_search", "golden_ratio", "dichotomous_search",
        "bisection_method", "newton_raphson",
    ]),
    ("第 3 章 §3.3 — 多維無約束最優化", "ch5-nlp-nd.html", [
        "steepest_descent", "descent_direction", "step_length",
        "armijo_rule", "modified_hessian",
        "first_order_necessary_condition",
    ]),
    ("第 3 章 §3.4–3.5 — 約束最優化", "ch6-constrained.html", [
        "equality_constrained_optimization",
        "inequality_constrained_optimization", "lagrangian",
        "lagrange_multiplier", "kkt_conditions", "complementary_slackness",
        "second_order_sufficient_condition", "strict_local_minimizer",
        "tangent_space", "critical_direction", "quadratic_form",
    ]),
    ("動態規劃（今年作業四）— Dynamic Programming", "dpmk.html", [
        "dynamic_programming", "bellman_principle", "bellman_equation",
        "stage", "state", "decision", "transition_function",
        "return_function", "backward_recursion", "forward_recursion",
        "resource_allocation",
    ]),
    ("馬爾可夫鏈（今年作業五）— Markov Chains", "dpmk.html", [
        "markov_chain", "markov_property", "state_transition_matrix",
        "transition_probability", "n_step_transition_probability",
        "chapman_kolmogorov", "stationary_transition_probabilities",
        "accessibility", "communication", "irreducibility",
        "transient_state", "recurrent_state", "absorbing_state",
        "periodicity", "ergodicity",
        "steady_state_distribution", "expected_recurrence_time",
        "first_passage", "expected_first_passage_time",
        "fundamental_matrix", "absorption_probability",
    ]),
    ("馬爾可夫決策過程 — Markov Decision Processes", "dpmk.html", [
        "markov_decision_process", "value_function", "policy",
        "stationary_policy", "one_step_expected_revenue",
    ]),
]


def build_rows():
    """砌成一個大表，每一組一個章節標題行（data-ff 令 filter bar 搜得到）。"""
    rows = []
    for chap, href, keys in CHAPTERS:
        ch_en = chap.split("—")[0].strip()
        rows.append(
            f'<tr class="glo__chaprow"><td colspan="4" class="glo__chap">'
            f'{ch_en} · <a href="{href}">{chap.split("—", 1)[1].strip()}</a></td></tr>')
        for k in keys:
            d = TERMS.get(k)
            if not d:
                continue
            alt = " ".join(d.get("alt", []))
            hay = f"{d['en']} {d['zh']} {d.get('note','')} {alt} {chap}"
            page_link = (f'<a href="{d["page"]}">{d["page"].replace(".html","")}</a>'
                         if d.get("page") else "—")
            rows.append(
                f'<tr data-ff="{hay}">'
                f'<td class="glo__en">{d["en"]}</td>'
                f'<td class="glo__zh">{d["zh"]}</td>'
                f'<td class="glo__note">{d.get("note","")}</td>'
                f'<td class="glo__page">{page_link}</td>'
                f'</tr>')
    return "\n".join(rows)


BODY = r"""
<div class="masthead">
  <p class="masthead__eyebrow">參考 · 中英術語對照表</p>
  <h1>術語對照表</h1>
  <p class="masthead__lede">
    2525–26 終期試卷全英文書寫。呢一頁把全科每一個重要概念嘅
    <strong>英文專有名詞</strong>同<strong>中文解釋</strong>放在同一行，
    等你喺考場睇到英文題目嗰陣，唔使再猜呢個詞係咩意思。
  </p>
</div>

""" + filter_bar("搜尋英文、中文、關鍵字…  例如“big-M”、“KKT”、“分支定界”、“KKT”、“fibonacci”") + r"""

<div class="note note--exam">
  <p class="note__label">點用呢一頁</p>
  <ul style="margin-bottom:0">
    <li>睇卷嗰陣如果撞到一個唔明嘅英文詞，就喺上面打個關鍵字搜。</li>
    <li>每條術語都指返去網站對應嗰一頁，方便你即時重溫做題步驟。</li>
    <li>寫答案嗰陣：<strong>技術詞用英文</strong>（考官睇英文答卷），
      <strong>解釋用中文</strong>。呢個比例喺
      <a href="formulas.html">公式速查表</a> 最後一段有講。</li>
  </ul>
</div>

<div class="rule">全科術語（English → 中文 → 解釋 → 見邊一頁）</div>

<div class="tbl-wrap">
<table class="glo__tbl">
<thead>
<tr>
  <th style="width:24%">English 術語</th>
  <th style="width:16%">中文</th>
  <th>解釋 ／ 點解重要</th>
  <th style="width:12%">見邊一頁</th>
</tr>
</thead>
<tbody>
""" + build_rows() + r"""
</tbody>
</table>
</div>

<div class="rule">答卷常用英文句式 — 照抄就得分</div>

""" + table("", ["場合", "英文原句", "中文意思"], [
    ["證明正定",
     "Its leading principal minors are 3 and 55. Both are positive, so "
     "∇²f is positive definite by Sylvester's criterion.",
     "其首領主子式為 3 同 55，兩者皆正，故 ∇²f 由賽爾維斯特準則知為正定。"],
    ["fathom 測試",
     "Bound ≈ 23.33 &gt; z* = 23, so test 1 fails. The LP relaxation has no "
     "feasible solution, so it is fathomed by test 2.",
     "上界約 23.33 大過 z* = 23，故測試 1 失敗；LP 鬆弛無可行解，故由測試 2 剪枝。"],
    ["LP 解係整數",
     "The optimal solution of the LP relaxation is integral, so the node is "
     "fathomed by test 3 and becomes the incumbent solution.",
     "LP 鬆弛嘅最優解為整數，故該節點由測試 3 剪枝，並成為當前最優解。"],
    ["分支變數",
     "The first fractional variable in natural order is x₁ = 3.75, so we "
     "branch on x₁.",
     "自然次序下第一個非整數變數為 x₁ = 3.75，故喺 x₁ 上分支。"],
    ["KKT 互補",
     "The multiplier μ₁ = 0 by complementary slackness since g₁(x*) &lt; 0.",
     "由於 g₁(x*) &lt; 0，由互補條件知乘子 μ₁ = 0。"],
    ["切空間",
     "The critical direction y must satisfy ∇h(x*)ᵀy = 0.",
     "臨界方向 y 必須滿足 ∇h(x*)ᵀy = 0。"],
    ["嚴格局部極小",
     "Hence x* is a strict local minimizer.",
     "故 x* 係嚴格局部極小點。"],
    ["大 M",
     "M₁ = min{⌊480/8⌋, ⌊320/5⌋, ⌊150/3⌋} = min{60, 64, 50} = 50.",
     "大 M 常數取遍所有含該變數約束之比值下限，並向下取整。"],
], aligns=["l", "l", "l"]) + r"""

<div class="rule">出處</div>

""" + docs([
    ("assets/pdf/final-2526.pdf", "2525–26 終期試卷（全英文）", "試卷原題，可對照術語"),
    ("assets/pdf/final-2526-solutions.pdf", "2525–26 終期試官方解答", "官方英文句式來源"),
    ("assets/pdf/lec-ch02.pdf", "第 2 章 — 整數規劃", "IP 建模術語"),
    ("assets/pdf/lec-ch06.pdf", "第 3 章 §3.4–3.5 — 約束最優化", "Lagrangian、KKT 術語"),
]) + r"""

<div class="note note--key">
  <p class="note__label">返去考試</p>
  <p style="margin:0">
    <a href="index.html">主頁</a> ·
    <a href="exam-final-2526.html">2526 逐題解</a> ·
    <a href="formulas.html">公式速查表</a> ·
    <a href="exam-day.html">考試日須知</a>
  </p>
</div>
"""

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent.parent / "glossary.html"
    out.write_text(page(
        slug="glossary.html",
        title="術語對照表",
        crumb="<b>參考</b> · 術語對照表（English＋中文）",
        body=BODY,
    ), encoding="utf-8")
    print("wrote", out)
