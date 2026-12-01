# -*- coding: utf-8 -*-
"""Extra TERMS entries for the DP / Markov / MDP page (dpmk.html)."""

EXTRA_TERMS = {
    "markov_property": {
        "en": "Markovian Property", "zh": "馬可夫性質",
        "note": "下一個狀態嘅條件分佈只取決於當前狀態，唔理更早嘅歷史。",
        "page": "dpmk.html", "alt": ["Markov property", "Markovian"],
    },
    "transition_probability": {
        "en": "One-step Transition Probability", "zh": "一步轉移機率",
        "note": "p_ij = P(X_{t+1} = j | X_t = i)；係狀態 i 嘅下一格去向。",
        "page": "dpmk.html", "alt": ["transition probability"],
    },
    "n_step_transition_probability": {
        "en": "n-step Transition Probability", "zh": "n 步轉移機率",
        "note": "p^(n)_ij = P(X_{t+n} = j | X_t = i)；等於 P^n 嘅第 (i,j) 格。",
        "page": "dpmk.html", "alt": ["n-step transition"],
    },
    "chapman_kolmogorov": {
        "en": "Chapman-Kolmogorov Equations", "zh": "查普曼－柯爾莫哥洛夫方程",
        "note": "n 步轉移可以拆成兩段，所以 P^(n) = P^n。",
        "page": "dpmk.html", "alt": ["Chapman-Kolmogorov"],
    },
    "stationary_transition_probabilities": {
        "en": "Stationary Transition Probabilities", "zh": "齊次轉移機率",
        "note": "轉移機率唔隨時間變；咁 n 步轉移先至淨係得返係 P^n。",
        "page": "dpmk.html", "alt": ["stationary"],
    },
    "accessibility": {
        "en": "Accessibility", "zh": "可達性",
        "note": "i 到 j 即係有機會由 i 走到 j，即係某個 n 步轉移機率大過零。",
        "page": "dpmk.html", "alt": ["accessible"],
    },
    "communication": {
        "en": "Communication", "zh": "相通",
        "note": "i 同 j 互相可達就叫相通；互相相通嘅狀態組成一個類。",
        "page": "dpmk.html", "alt": ["communicate"],
    },
    "irreducibility": {
        "en": "Irreducibility", "zh": "不可約性",
        "note": "如果得一個類，即係所有狀態互相相通，呢條鏈就係不可約嘅。",
        "page": "dpmk.html", "alt": ["irreducible"],
    },

    "first_passage": {
        "en": "First Passage Time", "zh": "首次到達時間",
        "note": "由狀態 i 第一次到達狀態 j 所做嘅轉移次數；i = j 就叫返回時間。",
        "page": "dpmk.html", "alt": ["first passage", "passage time"],
    },
    "absorbing_state": {
        "en": "Absorbing State", "zh": "吸收狀態",
        "note": "p_ii = 1；一入去就唔會再離開。",
        "page": "dpmk.html", "alt": ["absorbing state"],
    },
    "transient_state": {
        "en": "Transient State", "zh": "暫留狀態",
        "note": "離開之後就永遠唔會再返嚟。",
        "page": "dpmk.html", "alt": ["transient state"],
    },
    "recurrent_state": {
        "en": "Recurrent State", "zh": "常返狀態",
        "note": "離開之後會返嚟，而且期望返回時間有限。",
        "page": "dpmk.html", "alt": ["recurrent state"],
    },
    "periodicity": {
        "en": "Periodicity", "zh": "週期性",
        "note": "只可以喺某啲間隔先返到嚟；非週期先至可以講極限。",
        "page": "dpmk.html", "alt": ["periodic"],
    },
    "expected_recurrence_time": {
        "en": "Expected Recurrence Time", "zh": "期望返回時間",
        "note": "μ_ii = 1 / π_i；長期每 1/π_i 次轉移返到狀態 i 一次。",
        "page": "dpmk.html", "alt": ["recurrence time"],
    },
    "expected_first_passage_time": {
        "en": "Expected First Passage Time", "zh": "期望首次到達時間",
        "note": "μ_ij = 1 + Σ_{k≠j} p_ik μ_kj。",
        "page": "dpmk.html", "alt": ["first passage time"],
    },
    "fundamental_matrix": {
        "en": "Fundamental Matrix", "zh": "基本矩陣",
        "note": "(I − N)^-1；吸收鏈嘅所有長期期望都由佢計出嚟。",
        "page": "dpmk.html", "alt": ["fundamental matrix"],
    },
    "absorption_probability": {
        "en": "Absorption Probability", "zh": "吸收概率",
        "note": "由 (I − N)^-1 A 計出；係最終跌入某個吸收狀態嘅概率。",
        "page": "dpmk.html", "alt": ["absorption probability"],
    },
    "stationary_policy": {
        "en": "Stationary Policy", "zh": "靜態策略",
        "note": "唔隨時間改變嘅決策規則；MDP 長期最優化嘅基本單位。",
        "page": "dpmk.html", "alt": ["stationary policy"],
    },
    "ergodicity": {
        "en": "Ergodicity", "zh": "遍历性",
        "note": "不可約而且非週期；呢種情況下長期極限先至等於穩態分佈。",
        "page": "dpmk.html", "alt": ["ergodic"],
    },
    "one_step_expected_revenue": {
        "en": "One-step Expected Revenue", "zh": "一步期望收益",
        "note": "v^k_i = Σ_j p^k_ij r^k_ij；MDP 嘅第一步計算。",
        "page": "dpmk.html", "alt": ["expected revenue"],
    },
}
