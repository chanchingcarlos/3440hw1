/* ============================================================
   SEEM3440 互動工具 — 共用 JS
   所有功能以 data-* 屬性驅動，頁面只需放 HTML 容器。
   ============================================================ */
(function () {
  "use strict";

  /* ---------- 小工具 ---------- */
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  function fmt(x, d) {
    if (!isFinite(x)) return "—";
    d = d === undefined ? 4 : d;
    const r = Number(x.toFixed(d));
    return String(r);
  }
  function fmtSci(x) {
    if (!isFinite(x)) return "—";
    if (x === 0) return "0";
    const a = Math.abs(x);
    if (a >= 1e-4 && a < 1e6) return String(Number(x.toPrecision(6)));
    return x.toExponential(3);
  }
  function el(tag, cls, html) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html !== undefined) n.innerHTML = html;
    return n;
  }

  /* ============================================================
     1. 一維線搜索模擬器
     ============================================================ */
  const FNS = {
    quad: { name: "二次函數 f(x) = (x−c)² + d", f: (x, c, d) => (x - c) * (x - c) + d, df: (x, c) => 2 * (x - c) },
    quart: { name: "四次函數 f(x) = (x−c)⁴ + d", f: (x, c, d) => Math.pow(x - c, 4) + d, df: (x, c) => 4 * Math.pow(x - c, 3) },
    expo: { name: "指數+餘弦 f(x) = e^(cos x)", f: (x) => Math.exp(Math.cos(x)), df: (x) => -Math.sin(x) * Math.exp(Math.cos(x)) },
    poly6: { name: "六次多項式 f(x)=12x⁶+3x⁴−12x+7", f: (x) => 12 * Math.pow(x, 6) + 3 * Math.pow(x, 4) - 12 * x + 7, df: (x) => 72 * Math.pow(x, 5) + 12 * Math.pow(x, 3) - 12 }
  };

  function fib(n) { const f = [1, 1]; for (let i = 2; i <= n; i++) f.push(f[i - 1] + f[i - 2]); return f; }

  /* 一維線搜索：每次迭代由目前區間 [a,b] 出發，計出新求值點同淘汰方向。
     st = { a, b, f, df, d2, x0, kept, fibIdx } */
  function lineSearchStep(method, st, N, delta) {
    const f = st.f;
    const L = st.b - st.a;

    // 淘汰方向：f(x1) < f(x2) ⇒ 極小點喺 [a, x2]；否則喺 [x1, b]
    function eliminate(x1, x2, f1, f2) {
      return f1 < f2
        ? { a: st.a, b: x2, why: "f(x₁) < f(x₂) ⇒ 極小點喺 x₁ 同 x₂ 之間，淘汰 [x₂, b]" }
        : { a: x1, b: st.b, why: "f(x₁) ≥ f(x₂) ⇒ 極小點喺 x₂ 右邊，淘汰 [a, x₁]" };
    }

    switch (method) {
      case "exhaustive": {
        const Nn = Math.max(2, N | 0);
        const xs = [];
        for (let k = 1; k <= Nn; k++) xs.push(st.a + (k / (Nn + 1)) * L);
        const vals = xs.map((x) => ({ x, f: f(x) }));
        let best = 0;
        for (let i = 1; i < vals.length; i++) if (vals[i].f < vals[best].f) best = i;
        const a = best === 0 ? st.a : xs[best - 1];
        const b = best === vals.length - 1 ? st.b : xs[best + 1];
        return {
          a, b, evals: vals,
          note: `窮舉搜索：喺 ${Nn} 個等距點求值，最好嘅係 x${best + 1} = ${fmt(xs[best], 5)}，`
              + `保留左右鄰居 [${fmt(a, 4)}, ${fmt(b, 4)}]。`
        };
      }

      case "dichot": {
        // 二分搜索：兩個求值點喺中點左右各 δ/2
        const Lk = L / 2 + delta / 2;
        const x1 = st.a + Lk / 2 - delta / 2, x2 = st.a + Lk / 2 + delta / 2;
        const f1 = f(x1), f2 = f(x2);
        const e = eliminate(x1, x2, f1, f2);
        return {
          a: e.a, b: e.b, evals: [{ x: x1, f: f1 }, { x: x2, f: f2 }],
          note: `二分搜索：x₁ = ${fmt(x1, 5)}，x₂ = ${fmt(x2, 5)}（中點左右各 δ/2 = ${fmt(delta / 2, 5)}）。${e.why}`
        };
      }

      case "fib": {
        // 斐波那契：每次迭代只需要一個新求值點，另一個重用上一個
        const F = fib(Math.max(3, N) + 4);
        const idx = st.fibIdx === undefined ? N : st.fibIdx;
        // r = F_{N-k-1} / F_{N-k+1}（k 為已完成迭代次數）
        const r = F[idx - 1] / F[idx + 1];
        let x1, x2, note;
        if (st.kept && st.kept.x !== undefined) {
          // 重用上一個保留嘅點
          const kx = st.kept.x, kf = st.kept.f;
          if (st.kept.side === "left") {
            x2 = st.b - r * L;   // 新點喺右邊
            x1 = kx;
          } else {
            x1 = st.a + r * L;   // 新點喺左邊
            x2 = kx;
          }
          const f2 = f(x2);
          const e = st.kept.side === "left"
            ? (kf < f2 ? { a: st.a, b: x2, why: "f(x₁) < f(x₂) ⇒ 淘汰 [x₂, b]" }
                       : { a: x1, b: st.b, why: "f(x₁) ≥ f(x₂) ⇒ 淘汰 [a, x₁]" })
            : (kf < f(x1) ? { a: st.a, b: x1, why: "f(x₁) < f(x₂) ⇒ 淘汰 [x₁, b]" }
                          : { a: x2, b: st.b, why: "f(x₁) ≥ f(x₂) ⇒ 淘汰 [a, x₂]" });
          const f1 = st.kept.side === "left" ? kf : f(x1);
          note = `斐波那契第 ${st.iter + 1} 次迭代：重用 x₁ = ${fmt(kx, 5)}，新求值點 x = ${fmt(st.kept.side === "left" ? x2 : x1, 5)}。${e.why}`;
          return {
            a: e.a, b: e.b,
            evals: [{ x: st.kept.side === "left" ? x2 : x1, f: st.kept.side === "left" ? f2 : f(x1) }],
            kept: { x: st.kept.side === "left" ? x1 : x2, f: st.kept.side === "left" ? f1 : f2, side: st.kept.side === "left" ? "right" : "left" },
            note
          };
        }
        // 第一次迭代：兩個點都要計
        x1 = st.a + r * L;
        x2 = st.b - r * L;
        const f1 = f(x1), f2 = f(x2);
        const e = eliminate(x1, x2, f1, f2);
        // 保留 f 較小嗰個點，下一輪重用
        const keepLeft = f1 <= f2;
        return {
          a: e.a, b: e.b,
          evals: [{ x: x1, f: f1 }, { x: x2, f: f2 }],
          kept: { x: keepLeft ? x1 : x2, f: keepLeft ? f1 : f2, side: keepLeft ? "left" : "right" },
          note: `斐波那契第 1 次迭代：r = F${idx - 1}/F${idx + 1} = ${fmt(r, 6)}，`
              + `x₁ = a + rL₀ = ${fmt(x1, 5)}，x₂ = b − rL₀ = ${fmt(x2, 5)}。${e.why}`
        };
      }

      case "golden": {
        const tau = (Math.sqrt(5) - 1) / 2;
        if (st.kept && st.kept.x !== undefined) {
          // 重用保留咗嘅點，新點對稱放喺另一邊
          const kx = st.kept.x, kf = st.kept.f;
          const side = st.kept.side;
          const nx = side === "left" ? st.b - tau * L : st.a + tau * L;
          const fn = f(nx);
          const e = side === "left"
            ? (kf < fn ? { a: st.a, b: nx, why: "f(x₁) < f(x₂) ⇒ 淘汰 [x₂, b]" }
                       : { a: kx, b: st.b, why: "f(x₁) ≥ f(x₂) ⇒ 淘汰 [a, x₁]" })
            : (fn < kf ? { a: st.a, b: kx, why: "f(x₁) < f(x₂) ⇒ 淘汰 [x₁, b]" }
                        : { a: nx, b: st.b, why: "f(x₁) ≥ f(x₂) ⇒ 淘汰 [a, x₂]" });
          return {
            a: e.a, b: e.b,
            evals: [{ x: nx, f: fn }],
            kept: { x: side === "left" ? kx : nx, f: side === "left" ? kf : fn, side: side === "left" ? "right" : "left" },
            note: `黃金分割第 ${st.iter + 1} 次迭代：重用 x = ${fmt(kx, 5)}，新點 = ${fmt(nx, 5)}。${e.why}`
          };
        }
        const x1 = st.a + tau * L, x2 = st.b - tau * L;
        const f1 = f(x1), f2 = f(x2);
        const e = eliminate(x1, x2, f1, f2);
        const keepLeft = f1 <= f2;
        return {
          a: e.a, b: e.b,
          evals: [{ x: x1, f: f1 }, { x: x2, f: f2 }],
          kept: { x: keepLeft ? x1 : x2, f: keepLeft ? f1 : f2, side: keepLeft ? "left" : "right" },
          note: `黃金分割第 1 次迭代：τ = ${fmt(tau, 6)}，x₁ = a + τL₀ = ${fmt(x1, 5)}，`
              + `x₂ = b − τL₀ = ${fmt(x2, 5)}。${e.why}`
        };
      }

      case "bisect": {
        const x1 = (st.a + st.b) / 2;
        const g1 = st.df(x1);
        const ga = st.df(st.a);
        const keep = g1 * ga < 0 ? [st.a, x1] : [x1, st.b];
        return {
          a: keep[0], b: keep[1], evals: [{ x: x1, f: f(x1) }],
          note: `平分法：x₁ = (a+b)/2 = ${fmt(x1, 5)}，g(x₁) = f′(${fmt(x1, 5)}) = ${fmt(g1, 5)}。`
              + (keep[1] === x1
                  ? `與 g(a) = ${fmt(ga, 5)} 同號 ⇒ 根喺 [x₁, b]，保留 [${fmt(keep[0], 4)}, ${fmt(keep[1], 4)}]`
                  : `與 g(a) = ${fmt(ga, 5)} 異號 ⇒ 根喺 [a, x₁]，保留 [${fmt(keep[0], 4)}, ${fmt(keep[1], 4)}]`)
        };
      }

      case "newton": {
        const x0 = st.x0 !== undefined ? st.x0 : (st.a + st.b) / 2;
        const g1 = st.df(x0), g2 = st.d2 ? st.d2(x0) : st.df2(x0);
        if (Math.abs(g2) < 1e-12) {
          return { a: st.a, b: st.b, evals: [], note: "f″(x₀) ≈ 0，牛頓法用唔落（要改用線搜索）。" };
        }
        const x1 = x0 - g1 / g2;
        return {
          a: Math.min(x0, x1), b: Math.max(x0, x1),
          evals: [{ x: x0, f: f(x0) }], next: x1,
          note: `牛頓法：x₀ = ${fmt(x0, 5)}，f′(x₀) = ${fmt(g1, 5)}，f″(x₀) = ${fmt(g2, 5)}，`
              + `x₁ = x₀ − f′/f″ = ${fmt(x1, 5)}`
        };
      }
    }
    return { a: st.a, b: st.b, evals: [], note: "" };
  }

  function initLineSearch(root) {
    const cfg = {
      fn: "quad", c: 0.5, d: 0, a: 0, b: 1, N: 6, delta: 0.01,
      method: "fib"
    };
    try { Object.assign(cfg, JSON.parse(root.dataset.cfg || "{}")); } catch (e) {}

    const state = { a: cfg.a, b: cfg.b, hist: [], x0: undefined, kept: undefined, iter: 0, fibIdx: undefined };

    root.innerHTML = `
      <div class="ls">
        <div class="ls__ctrl">
          <label class="fld"><span>函數</span>
            <select class="ls__fn">
              <option value="quad">f(x) = (x−c)² + d</option>
              <option value="quartic">f(x) = (x−c)⁴ + d</option>
              <option value="expo">f(x) = e^(cos x)</option>
              <option value="poly6">f(x) = 12x⁶+3x⁴−12x+7</option>
            </select>
          </label>
          <label class="fld"><span>方法</span>
            <select class="ls__method">
              <option value="fib">斐波那契搜索</option>
              <option value="golden">黃金分割搜索</option>
              <option value="dichot">二分搜索 Dichotomous</option>
              <option value="exhaustive">窮舉搜索</option>
              <option value="bisect">平分法（一階導數）</option>
              <option value="newton">牛頓法</option>
            </select>
          </label>
          <label class="fld"><span>下界 a</span><input type="number" class="ls__a" step="0.1" value="${cfg.a}"></label>
          <label class="fld"><span>上界 b</span><input type="number" class="ls__b" step="0.1" value="${cfg.b}"></label>
          <label class="fld"><span>中心 c</span><input type="number" class="ls__c" step="0.1" value="${cfg.c}"></label>
          <label class="fld"><span>N（求值次數）</span><input type="number" class="ls__n" step="1" value="${cfg.N}"></label>
          <label class="fld"><span>δ</span><input type="number" class="ls__d" step="0.001" value="${cfg.delta}"></label>
        </div>
        <div class="ls__plotwrap">
          <svg class="ls__plot" viewBox="0 0 640 320" preserveAspectRatio="xMidYMid meet" role="img" aria-label="線搜索區間示意圖"></svg>
        </div>
        <div class="ls__stats" aria-live="polite"></div>
        <div class="ls__actions">
          <button class="btn btn--primary ls__reset">重設區間</button>
          <button class="btn ls__step">做一步</button>
          <button class="btn ls__run">跑到最後</button>
          <button class="btn ls__clear">清空紀錄</button>
        </div>
        <div class="ls__out"></div>
      </div>`;

    const $fn = $(".ls__fn", root), $me = $(".ls__method", root);
    $fn.value = cfg.fn; $me.value = cfg.method;

    function readCfg() {
      return {
        fn: $fn.value,
        c: parseFloat($(".ls__c", root).value) || 0,
        d: 0,
        a: parseFloat($(".ls__a", root).value) || 0,
        b: parseFloat($(".ls__b", root).value) || 1,
        N: Math.max(2, parseInt($(".ls__n", root).value, 10) || 6),
        delta: parseFloat($(".ls__d", root).value) || 0.01
      };
    }
    function mkFn(c) {
      const key = $fn.value;
      const base = FNS[key];
      const f = (x) => base.f(x, c, 0);
      let df, df2;
      if (key === "quad") { df = (x) => 2 * (x - c); df2 = () => 2; }
      else if (key === "quartic") { df = (x) => 4 * Math.pow(x - c, 3); df2 = (x) => 12 * Math.pow(x - c, 2); }
      else if (key === "expo") { df = (x) => -Math.sin(x) * Math.exp(Math.cos(x)); df2 = (x) => -Math.cos(x) * Math.exp(Math.cos(x)) + Math.pow(Math.sin(x), 2) * Math.exp(Math.cos(x)); }
      else { df = (x) => 72 * Math.pow(x, 5) + 12 * Math.pow(x, 3) - 12; df2 = (x) => 360 * Math.pow(x, 4) + 36 * Math.pow(x, 2); }
      return { f, df, df2, d2: df2, name: base.name };
    }

    function draw() {
      const c = readCfg();
      const fn = mkFn(c.c);
      const svg = $(".ls__plot", root);
      const W = 640, H = 320, ml = 52, mr = 18, mt = 18, mb = 42;
      const pw = W - ml - mr, ph = H - mt - mb;

      // sample function over [a-?, b+?]
      const lo = Math.min(c.a, c.c - 1), hi = Math.max(c.b, c.c + 1);
      const N = 300, xs = [], ys = [];
      for (let i = 0; i <= N; i++) {
        const x = lo + (hi - lo) * i / N;
        xs.push(x); ys.push(fn.f(x));
      }
      let ymin = Math.min.apply(null, ys), ymax = Math.max.apply(null, ys);
      if (ymax - ymin < 1e-9) { ymax = ymin + 1; }
      const pad = (ymax - ymin) * 0.12;
      ymin -= pad; ymax += pad;

      const X = (x) => ml + (x - lo) / (hi - lo) * pw;
      const Y = (y) => mt + ph - (y - ymin) / (ymax - ymin) * ph;

      let s = "";
      // grid
      s += `<rect x="${ml}" y="${mt}" width="${pw}" height="${ph}" fill="#fff" stroke="var(--paper-line)"/>`;
      for (let i = 0; i <= 6; i++) {
        const x = lo + (hi - lo) * i / 6, px = X(x);
        s += `<line x1="${px}" y1="${mt}" x2="${px}" y2="${mt + ph}" stroke="var(--paper-line)" stroke-width="1" stroke-dasharray="3 4"/>`;
        s += `<text x="${px}" y="${mt + ph + 17}" class="ax" text-anchor="middle">${fmt(x, 2)}</text>`;
      }
      for (let i = 0; i <= 4; i++) {
        const y = ymin + (ymax - ymin) * i / 4, py = Y(y);
        s += `<line x1="${ml}" y1="${py}" x2="${ml + pw}" y2="${py}" stroke="var(--paper-line)" stroke-width="1" stroke-dasharray="3 4"/>`;
        s += `<text x="${ml - 8}" y="${py + 4}" class="ax" text-anchor="end">${fmt(y, 2)}</text>`;
      }
      // curve
      let d = "";
      for (let i = 0; i < xs.length; i++) d += (i ? "L" : "M") + fmt(X(xs[i]), 2) + " " + fmt(Y(ys[i]), 2);
      s += `<path d="${d}" fill="none" stroke="var(--ink)" stroke-width="2.1" stroke-linejoin="round"/>`;
      // current interval
      const a = state.a, b = state.b;
      s += `<rect x="${X(a)}" y="${mt}" width="${X(b) - X(a)}" height="${ph}" fill="var(--copper)" opacity="0.13"/>`;
      s += `<line x1="${X(a)}" y1="${mt}" x2="${X(a)}" y2="${mt + ph}" stroke="var(--copper)" stroke-width="2.4"/>`;
      s += `<line x1="${X(b)}" y1="${mt}" x2="${X(b)}" y2="${mt + ph}" stroke="var(--copper)" stroke-width="2.4"/>`;
      s += `<text x="${X(a)}" y="${mt + 14}" class="ax ax--b" text-anchor="middle">a</text>`;
      s += `<text x="${X(b)}" y="${mt + 14}" class="ax ax--b" text-anchor="middle">b</text>`;
      // evaluated points
      state.hist.forEach((h, i) => {
        const px = X(h.x), py = Y(h.f);
        const last = i === state.hist.length - 1;
        s += `<circle cx="${px}" cy="${py}" r="${last ? 6 : 4.4}" fill="${last ? "var(--teal)" : "var(--copper)"}" stroke="#fff" stroke-width="1.8"/>`;
        s += `<text x="${px}" y="${py - 11}" class="ax ax--p" text-anchor="middle">${fmt(h.f, 4)}</text>`;
      });
      // midpoint / assumed minimiser
      const mid = (a + b) / 2;
      s += `<line x1="${X(mid)}" y1="${mt}" x2="${X(mid)}" y2="${mt + ph}" stroke="var(--teal)" stroke-width="1.6" stroke-dasharray="5 4"/>`;
      s += `<circle cx="${X(mid)}" cy="${Y(fn.f(mid))}" r="3" fill="var(--teal)"/>`;
      s += `<text x="${ml + 8}" y="${mt + 14}" class="ax ax--b">x* = ½(a+b) = ${fmt(mid, 4)}</text>`;
      svg.innerHTML = s;

      // stats
      const L = b - a, E = L / 2;
      const nEval = state.hist.length;
      $(".ls__stats", root).innerHTML = `
        <div class="stat"><span class="stat__k">當前區間</span><span class="stat__v">[${fmt(a, 4)}, ${fmt(b, 4)}]</span></div>
        <div class="stat"><span class="stat__k">區間長度 L</span><span class="stat__v">${fmt(L, 5)}</span></div>
        <div class="stat"><span class="stat__k">假設極小點 x*</span><span class="stat__v">${fmt(mid, 5)}</span></div>
        <div class="stat"><span class="stat__k">最大誤差 E</span><span class="stat__v">${fmt(E, 5)}</span></div>
        <div class="stat"><span class="stat__k">累計求值次數</span><span class="stat__v">${nEval}</span></div>`;
    }

    function stepOnce(push) {
      const c = readCfg();
      const fn = mkFn(c.c);
      const st = {
        a: state.a, b: state.b, f: fn.f, df: fn.df, d2: fn.d2,
        x0: state.x0, kept: state.kept, iter: state.iter, fibIdx: state.fibIdx
      };
      const res = lineSearchStep($me.value, st, c.N, c.delta);
      if (res.next !== undefined) state.x0 = res.next;
      if (res.kept !== undefined) state.kept = res.kept;
      res.evals.forEach((e) => state.hist.push(e));
      state.a = res.a; state.b = res.b;
      state.iter = (state.iter || 0) + 1;
      if (push) {
        const rows = res.evals.map((e) => `<tr><td class="num">${fmt(e.x, 5)}</td><td class="num">${fmt(e.f, 5)}</td></tr>`).join("");
        $(".ls__out", root).insertAdjacentHTML("afterbegin",
          `<div class="ls__log"><p class="ls__logt">${res.note}</p>
           ${rows ? `<table class="mini"><thead><tr><th>x</th><th>f(x)</th></tr></thead><tbody>${rows}</tbody></table>` : ""}
           <p class="ls__logk">新區間 [${fmt(res.a, 4)}, ${fmt(res.b, 4)}]　長度 ${fmt(res.b - res.a, 5)}　E = ${fmt((res.b - res.a) / 2, 5)}</p></div>`);
      }
      draw();
    }

    $(".ls__reset", root).addEventListener("click", () => {
      const c = readCfg();
      state.a = c.a; state.b = c.b; state.hist = []; state.x0 = undefined;
      state.kept = undefined; state.iter = 0; state.fibIdx = undefined;
      $(".ls__out", root).innerHTML = "";
      draw();
    });
    $(".ls__step", root).addEventListener("click", () => stepOnce(true));
    $(".ls__run", root).addEventListener("click", () => {
      const maxIt = 60;
      let steps = 0;
      for (let i = 0; i < maxIt; i++) {
        const before = state.b - state.a;
        stepOnce(true);              // 每一步都要記低，唔係淨係最後一步
        steps++;
        const after = state.b - state.a;
        // 區間已經收窄到無再收窄，或者細到冇意思，就停
        if (Math.abs(after - before) < 1e-12) break;
        if (after < 1e-6) break;
        if (steps >= maxIt) break;
      }
      $(".ls__out", root).scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
    $(".ls__clear", root).addEventListener("click", () => { $(".ls__out", root).innerHTML = ""; });
    ["input", "change"].forEach((ev) => {
      root.addEventListener(ev, (e) => {
        if (e.target.matches("input,select")) {
          const c = readCfg();
          state.a = c.a; state.b = c.b; state.hist = []; state.x0 = undefined;
          state.kept = undefined; state.iter = 0; state.fibIdx = undefined;
          $(".ls__out", root).innerHTML = "";
          draw();
        }
      });
    });
    draw();
  }

  /* ============================================================
     2. 2×2 Hessian 正定檢查器
     ============================================================ */
  function initDefinite(root) {
    root.innerHTML = `
      <div class="dt">
        <div class="dt__in">
          <label class="fld"><span>a₁₁</span><input type="number" class="dt__a11" value="4" step="0.5"></label>
          <label class="fld"><span>a₁₂ = a₂₁</span><input type="number" class="dt__a12" value="1" step="0.5"></label>
          <label class="fld"><span>a₂₂</span><input type="number" class="dt__a22" value="3" step="0.5"></label>
        </div>
        <div class="dt__out" aria-live="polite"></div>
        <div class="dt__note">
          <p><strong>正定（strictly convex）</strong> ⟺ <span class="sym">a₁₁ &gt; 0</span> 且 <span class="sym">a₁₁a₂₂ − a₁₂² &gt; 0</span></p>
          <p><strong>半正定</strong> ⟺ <span class="sym">a₁₁ ≥ 0</span> 且 <span class="sym">a₁₁a₂₂ − a₁₂² ≥ 0</span></p>
          <p><strong>不定</strong> ⟺ 行列式 &lt; 0　·　<strong>負定</strong> ⟺ <span class="sym">a₁₁ &lt; 0</span> 且行列式 &gt; 0</p>
        </div>
      </div>`;
    const out = $(".dt__out", root);
    function upd() {
      const a11 = parseFloat($(".dt__a11", root).value) || 0;
      const a12 = parseFloat($(".dt__a12", root).value) || 0;
      const a22 = parseFloat($(".dt__a22", root).value) || 0;
      const det = a11 * a22 - a12 * a12;
      let verdict, cls, why;
      if (a11 > 0 && det > 0) { verdict = "正定 · Positive Definite"; cls = "ok"; why = " Sylvester 準則：首領主子式 a₁₁ > 0 且 det(A) > 0 全部成立。"; }
      else if (a11 < 0 && det > 0) { verdict = "負定 · Negative Definite"; cls = "bad"; why = " a₁₁ < 0 且 det(A) > 0 ⇒ 負定（二階充分條件要用）。"; }
      else if (det < 0) { verdict = "不定 · Indefinite"; cls = "warn"; why = " det(A) < 0，特徵值一正一負。啱啱呢個駐點係鞍點，唔係極值。"; }
      else if (a11 === 0 && a12 === 0 && a22 >= 0) { verdict = "半正定（退化）· PSD"; cls = "mid"; why = " 兩個特徵值都 ≥ 0 但其中一個係 0，唔算嚴格正定。"; }
      else { verdict = "半正定 · Positive Semidefinite"; cls = "mid"; why = " det(A) = 0，特徵值其中一個係 0。嚴格凸性唔成立。"; }
      out.innerHTML = `
        <div class="dt__verdict dt__verdict--${cls}">
          <span class="dt__vt">${verdict}</span>
          <span class="dt__det">det = ${a11}×${a22} − ${a12}² = ${fmt(det, 4)}</span>
        </div>
        <p class="dt__why">${why}</p>`;
    }
    root.addEventListener("input", upd);
    upd();
  }

  /* ============================================================
     3. Big-M / IP 建模助手
     ============================================================ */
  function initBigM(root) {
    root.innerHTML = `
      <div class="bm">
        <div class="bm__in">
          <label class="fld fld--wide"><span>約束描述</span>
            <input class="bm__desc" placeholder="例如：x₁ + 2x₂ ≥ 10"></label>
          <label class="fld"><span>左邊係</span>
            <select class="bm__type">
              <option value="<=">≤ （資源上限）</option>
              <option value="=">= （等於）</option>
              <option value=">=">≥ （資源下限）</option>
            </select></label>
          <label class="fld"><span>x₁ 係</span><input type="number" class="bm__c1" value="1" step="0.5"></label>
          <label class="fld"><span>x₂ 係</span><input type="number" class="bm__c2" value="2" step="0.5"></label>
          <label class="fld"><span>x₁ ≤</span><input type="number" class="bm__u1" value="8" step="1"></label>
          <label class="fld"><span>x₂ ≤</span><input type="number" class="bm__u2" value="6" step="1"></label>
          <label class="fld"><span>x₁ ≥</span><input type="number" class="bm__l1" value="0" step="1"></label>
          <label class="fld"><span>x₂ ≥</span><input type="number" class="bm__l2" value="0" step="1"></label>
          <button class="btn btn--primary bm__go">計 big-M</button>
        </div>
        <div class="bm__out" aria-live="polite"></div>
      </div>`;
    const out = $(".bm__out", root);
    $(".bm__go", root).addEventListener("click", () => {
      const c1 = parseFloat($(".bm__c1", root).value) || 0;
      const c2 = parseFloat($(".bm__c2", root).value) || 0;
      const u1 = parseFloat($(".bm__u1", root).value) || 0;
      const u2 = parseFloat($(".bm__u2", root).value) || 0;
      const l1 = parseFloat($(".bm__l1", root).value) || 0;
      const l2 = parseFloat($(".bm__l2", root).value) || 0;
      const type = $(".bm__type", root).value;
      const desc = ($(".bm__desc", root).value || "").trim();
      const LHS = `${fmt(c1, 4)}x₁ ${c2 < 0 ? "−" : "+"} ${fmt(Math.abs(c2), 4)}x₂`;
      let M, expr, note, kind;
      if (type === "<=") {
        kind = "資源上限型（≤）";
        // M must be big enough to make the constraint always satisfied when slack=0
        const maxLHS = c1 * Math.max(u1, l1) + c2 * Math.max(u2, l2);
        const minLHS = c1 * Math.min(u1, l1) + c2 * Math.min(u2, l2);
        const rhs = c1 * u1 + c2 * u2; // placeholder
        M = Math.max(0, -minLHS) + 1;
        expr = `${LHS} + M·s ≤ ${fmt(M, 2)} · 0 + (原右邊)`;
        note = "≤ 型：加一個鬆弛變數 s ≥ 0 就得，通常<strong>唔需要</strong> big-M。真正嘅大 M 出現在 ≥ 型。";
      } else if (type === ">=") {
        kind = "資源下限型（≥）— 必須用 big-M 或 indicator 變數";
        const maxLHS = c1 * u1 + c2 * u2;
        M = Math.max(0, maxLHS);
        expr = `${LHS} − M(1 − y) ≤ ${fmt(M, 2)} · (原右邊)`;
        note = `當 y = 1：約束照計。當 y = 0：變成 ${LHS} − ${fmt(M, 2)} ≤ RHS，因為 ${LHS} 最大只會係 ${fmt(maxLHS, 2)}，所以自動滿足。M 要夠大但唔好離譜 —— 用 ${fmt(M, 2)} 就係最細嘅安全值。`;
      } else {
        kind = "等式型（=）";
        const maxLHS = c1 * u1 + c2 * u2;
        M = Math.max(0, maxLHS);
        expr = `${LHS} − M(1 − y) + M(1 − y') = (原右邊)`;
        note = "= 型要用<strong>兩個</strong>二元變數 y 同 y′（y + y′ ≤ 1），M 嘅最細安全值係 ${fmt(M, 2)}。";
      }
      out.innerHTML = `
        <div class="bm__res">
          <p class="bm__kind">${kind}</p>
          <p class="bm__expr"><span class="sym">${expr}</span></p>
          <p class="bm__note">${note}</p>
          <p class="bm__m">最細安全 big-M = <strong>${fmt(M, 2)}</strong></p>
        </div>`;
    });
  }

  /* ============================================================
     4. KKT / 拉格朗日助手（二維等式約束）
     ============================================================ */
  function initKKT(root) {
    root.innerHTML = `
      <div class="kk">
        <div class="kk__in">
          <label class="fld fld--wide"><span>f(x₁, x₂)</span><input class="kk__f" value="(x1^2 + e^x2)/(x2 + 1)"></label>
          <label class="fld fld--wide"><span>h(x₁, x₂)</span><input class="kk__h" value="-x1^2 + x2 + 1"></label>
          <label class="fld"><span>鎖定 x₂ =</span><input class="kk__x2" type="number" step="0.5" placeholder="留空＝唔鎖"></label>
          <button class="btn btn--primary kk__go">逐步求解</button>
        </div>
        <div class="kk__out" aria-live="polite"></div>
      </div>`;
    const out = $(".kk__out", root);

    // 極小符號解析器：支援 x1, x2、常數、+ - * ^、括號、sin/cos/exp/ln/sqrt
    // 返回一個節點樹，可以同時做數值求值同符號偏導。
    function parse(src) {
      let i = 0;
      const s = src.replace(/\s+/g, "").replace(/\u2212/g, "-").replace(/\u00d7/g, "*");
      const peek = () => s[i];
      const eat = (c) => { if (s[i] === c) { i++; return true; } return false; };

      function expr() {
        let n = term();
        for (;;) {
          if (eat("+")) n = { t: "bin", op: "+", a: n, b: term() };
          else if (eat("-")) n = { t: "bin", op: "-", a: n, b: term() };
          else return n;
        }
      }
      function term() {
        let n = unary();
        for (;;) {
          if (eat("*")) n = { t: "bin", op: "*", a: n, b: unary() };
          else if (eat("/")) n = { t: "bin", op: "/", a: n, b: unary() };
          else return n;
        }
      }
      // ^ 的底數只可以係「原子」（括號、數字、變數、函數），唔可以係 unary 表達式 ——
      // 否則 -x1^2 會被解析成 (-x1)^2，但數學上 -x1^2 = -(x1^2)。
      // unary() 負責處理前置負號，所以底數用 primary()。
      function power() {
        const base = primary();
        if (eat("^")) return { t: "bin", op: "^", a: base, b: unary() };
        return base;
      }
      function unary() {
        if (eat("-")) return { t: "neg", a: power() };
        if (eat("+")) return unary();
        return power();
      }
      function primary() {
        if (eat("(")) { const n = expr(); if (!eat(")")) throw new Error("缺少右括號"); return n; }
        const fn = /^(sin|cos|tan|exp|ln|log|sqrt|abs)/.exec(s.slice(i));
        if (fn) {
          i += fn[0].length;
          if (!eat("(")) throw new Error("函數 " + fn[0] + " 後面要加括號");
          const arg = expr();
          if (!eat(")")) throw new Error("缺少右括號");
          return { t: "fn", name: fn[0], a: arg };
        }
        const m = /^[0-9]*\.?[0-9]+(?:[eE][-+]?[0-9]+)?/.exec(s.slice(i));
        if (m) { i += m[0].length; return { t: "num", v: parseFloat(m[0]) }; }
        // e 當作一個常數（2526 試題 f = (x₁² + e^(x₂))/(x₂+1) 入面嘅 e）
        if (s[i] === "e" || s[i] === "E") { i++; return { t: "num", v: 2.718281828459045 }; }
        const v = /^[xX][12]/.exec(s.slice(i));
        if (v) { i += v[0].length; return { t: "var", k: v[0].toLowerCase() === "x1" ? 0 : 1 }; }
        throw new Error("睇唔明嘅字元：" + JSON.stringify(s[i] || "結尾"));
      }
      const root = expr();
      if (i < s.length) throw new Error("多咗內容：" + JSON.stringify(s.slice(i)));
      return root;
    }

    function evalNode(n, x1, x2) {
      switch (n.t) {
        case "num": return n.v;
        case "var": return n.k === 0 ? x1 : x2;
        case "neg": return -evalNode(n.a, x1, x2);
        case "bin": {
          const a = evalNode(n.a, x1, x2), b = evalNode(n.b, x1, x2);
          switch (n.op) {
            case "+": return a + b;
            case "-": return a - b;
            case "*": return a * b;
            case "/": return b === 0 ? NaN : a / b;
            case "^": {
              // 定義域保護：負底數配非整數次方，或者 0^負數，都係 NaN
              if (a < 0 && !Number.isInteger(b)) return NaN;
              if (a === 0 && b < 0) return NaN;
              const r = Math.pow(a, b);
              return Number.isFinite(r) ? r : NaN;
            }
          }
          break;
        }
        case "fn": {
          const a = evalNode(n.a, x1, x2);
          switch (n.name) {
            case "sin": return Math.sin(a);
            case "cos": return Math.cos(a);
            case "tan": return Math.tan(a);
            case "exp": { const r = Math.exp(a); return Number.isFinite(r) ? r : NaN; }
            case "ln": case "log": return a > 0 ? Math.log(a) : NaN;
            case "sqrt": return a >= 0 ? Math.sqrt(a) : NaN;
            case "abs": return Math.abs(a);
          }
          break;
        }
      }
      return NaN;
    }

    // 符號偏導 ∂n/∂x_k
    function derivNode(n, k) {
      switch (n.t) {
        case "num": return { t: "num", v: 0 };
        case "var": return { t: "num", v: n.k === k ? 1 : 0 };
        case "neg": return { t: "neg", a: derivNode(n.a, k) };
        case "fn": {
          const u = evalNode(n.a, 0, 0);
          const du = derivNode(n.a, k);
          let df;
          switch (n.name) {
            case "sin": df = { t: "bin", op: "*", a: { t: "fn", name: "cos", a: n.a }, b: du }; break;
            case "cos": df = { t: "neg", a: { t: "bin", op: "*", a: { t: "fn", name: "sin", a: n.a }, b: du } }; break;
            case "tan": df = { t: "bin", op: "*", a: { t: "num", v: 1 + Math.pow(Math.tan(u), 2) }, b: du }; break;
            case "exp": df = { t: "bin", op: "*", a: { t: "fn", name: "exp", a: n.a }, b: du }; break;
            case "ln": case "log": df = { t: "bin", op: "/", a: du, b: n.a }; break;
            case "sqrt": df = { t: "bin", op: "/", a: du, b: { t: "bin", op: "*", a: { t: "num", v: 2 }, b: { t: "fn", name: "sqrt", a: n.a } } }; break;
            case "abs": df = { t: "num", v: 0 }; break;
          }
          return df;
        }
        case "bin": {
          const a = evalNode(n.a, 0, 0), b = evalNode(n.b, 0, 0);
          const da = derivNode(n.a, k), db = derivNode(n.b, k);
          switch (n.op) {
            case "+": return { t: "bin", op: "+", a: da, b: db };
            case "-": return { t: "bin", op: "-", a: da, b: db };
            case "*": return { t: "bin", op: "+", a: { t: "bin", op: "*", a: da, b: n.b }, b: { t: "bin", op: "*", a: n.a, b: db } };
            case "/": return { t: "bin", op: "/", a: { t: "bin", op: "-", a: { t: "bin", op: "*", a: da, b: n.b }, b: { t: "bin", op: "*", a: n.a, b: db } }, b: { t: "bin", op: "^", a: n.b, b: { t: "num", v: 2 } } };
            case "^": {
              // d(a^b)/dx = b*a^(b-1)*a' + a^b*ln(a)*b'
              // 但如果 b 係整數，就唔好行 ln(a) —— ln(負數) 會變 NaN，
              // 而 x1^2 呢類嘅底數完全冇問題。所以整數次方直接用冪律。
              // 另外：b' = 0 嗰陣，ln(a)*b' 應該直接拎走，唔好乘落去，
              // 因為 NaN * 0 依然係 NaN。
              const isInt = n.b.t === "num" && Number.isInteger(n.b.v);
              // 注意：呢個係「b 嘅導數」係咪 0，唔係「b 本身」係咪 0。
              const dbZero = db.t === "num" && db.v === 0;
              if (isInt) {
                const k = n.b.v;
                if (k === 0) return { t: "num", v: 0 };
                if (k === 1) return da;
                const t1 = { t: "bin", op: "*", a: { t: "num", v: k },
                             b: { t: "bin", op: "*", a: { t: "bin", op: "^", a: n.a, b: { t: "num", v: k - 1 } }, b: da } };
                if (dbZero) return t1;
                const t2 = { t: "bin", op: "*", a: { t: "bin", op: "^", a: n.a, b: n.b },
                             b: { t: "bin", op: "*", a: { t: "fn", name: "ln", a: n.a }, b: db } };
                return { t: "bin", op: "+", a: t1, b: t2 };
              }
              const t1 = { t: "bin", op: "*", a: n.b, b: { t: "bin", op: "*", a: { t: "bin", op: "^", a: n.a, b: { t: "bin", op: "-", a: n.b, b: { t: "num", v: 1 } } }, b: da } };
              if (dbZero) return t1;
              const lnA = { t: "fn", name: "ln", a: n.a };
              const t2 = { t: "bin", op: "*", a: { t: "bin", op: "^", a: n.a, b: n.b }, b: { t: "bin", op: "*", a: lnA, b: db } };
              return { t: "bin", op: "+", a: t1, b: t2 };
            }
          }
          break;
        }
      }
      return { t: "num", v: 0 };
    }

    // Hessian 二次型：直接用二階偏導數
    function hessian(n, x1, x2) {
      const H = [[0, 0], [0, 0]];
      const e = 1e-4;
      const F = (u, v) => evalNode(n, u, v);
      for (let j = 0; j < 2; j++) {
        for (let k = 0; k < 2; k++) {
          const pp = [x1, x2], pm = [x1, x2], mp = [x1, x2], mm = [x1, x2];
          pp[j] += e; pp[k] += e;
          pm[j] += e; pm[k] -= e;
          mp[j] -= e; mp[k] += e;
          mm[j] -= e; mm[k] -= e;
          H[j][k] = (F(pp[0], pp[1]) - F(pm[0], pm[1]) - F(mp[0], mp[1]) + F(mm[0], mm[1])) / (4 * e * e);
        }
      }
      return H;
    }

    function solve3(M, v) {
      const A = M.map((row, i) => row.slice().concat([v[i]]));
      for (let c = 0; c < 3; c++) {
        let p = c;
        for (let r = c + 1; r < 3; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
        if (Math.abs(A[p][c]) < 1e-14) return null;
        [A[c], A[p]] = [A[p], A[c]];
        for (let r = 0; r < 3; r++) {
          if (r === c) continue;
          const f = A[r][c] / A[c][c];
          for (let k = c; k < 4; k++) A[r][k] -= f * A[c][k];
        }
      }
      return [A[0][3] / A[0][0], A[1][3] / A[1][1], A[2][3] / A[2][2]];
    }

    // 用牛頓法解 [∂L/∂x1, ∂L/∂x2, h(x)] = 0（對 λ 用數值 Jacobian）
    function solveStationary(fTree, hTree, x0, y0, lam0) {
      const dL1 = derivNode(fTree, 0), dL2 = derivNode(fTree, 1);
      const dh1 = derivNode(hTree, 0), dh2 = derivNode(hTree, 1);
      const G = (u, v, l) => [
        evalNode(dL1, u, v) + l * evalNode(dh1, u, v),
        evalNode(dL2, u, v) + l * evalNode(dh2, u, v),
        evalNode(hTree, u, v)
      ];
      let u = x0, v = y0, l = lam0;
      let converged = false;
      for (let it = 0; it < 150; it++) {
        const b0 = G(u, v, l);
        if (Math.abs(b0[0]) < 1e-11 && Math.abs(b0[1]) < 1e-11 && Math.abs(b0[2]) < 1e-11) {
          converged = true; break;
        }
        const e = 1e-6;
        const A = [];
        for (let j = 0; j < 3; j++) {
          const p = [u, v, l]; p[j] += e;
          const Gp = G(p[0], p[1], p[2]);
          A.push([0, 1, 2].map(i => (Gp[i] - b0[i]) / e));
        }
        const M = [
          [A[0][0], A[1][0], A[2][0]],
          [A[0][1], A[1][1], A[2][1]],
          [A[0][2], A[1][2], A[2][2]]
        ];
        const sol = solve3(M, [-b0[0], -b0[1], -b0[2]]);
        if (!sol) return null;
        const step = Math.max(Math.abs(sol[0]), Math.abs(sol[1]), Math.abs(sol[2]));
        u += sol[0]; v += sol[1]; l += sol[2];
        if (!isFinite(u) || !isFinite(v) || !isFinite(l)) return null;
        if (step < 1e-13) { converged = true; break; }
      }
      if (!converged) return null;
      if (!isFinite(u) || !isFinite(v) || !isFinite(l)) return null;
      if (Math.abs(evalNode(hTree, u, v)) > 1e-6) return null;
      if (Math.abs(evalNode(dL1, u, v) + l * evalNode(dh1, u, v)) > 1e-6) return null;
      if (Math.abs(evalNode(dL2, u, v) + l * evalNode(dh2, u, v)) > 1e-6) return null;
      return { x1: u, x2: v, lam: l };
    }

    // 鎖定 x₂ = v0 嘅情況（2526 試題第 5 題 (b) 問嘅就係咁）：
    // 只需解 ∂L/∂x₁ = 0 同 h(x₁, v0) = 0 兩個方程（x₁ 同 λ 兩個未知數）
    function solveX2Locked(fTree, hTree, v0) {
      const dL1 = derivNode(fTree, 0), dh1 = derivNode(hTree, 0);
      // 用掃描 + 一維求根（對 λ），避開牛頓法喺呢度嘅退化 Jacobian
      const g1 = (u, l) => evalNode(dL1, u, v0) + l * evalNode(dh1, u, v0);
      const hc = (u) => evalNode(hTree, u, v0);

      // 先用 h(x₁, v₀) = 0 搵所有 x₁ 根（細步掃描 + 二分法）
      const roots = [];
      const LO = -8, HI = 8, STEP = 0.005;
      let prevU = LO, prevV = hc(LO);
      for (let u = LO + STEP; u <= HI + 1e-12; u += STEP) {
        const v = hc(u);
        if (prevV === 0) roots.push(prevU);
        else if (prevV * v < 0) {
          // 二分法收窄
          let a = prevU, b = u, fa = prevV;
          for (let k = 0; k < 80; k++) {
            const mid = (a + b) / 2, fm = hc(mid);
            if (fa * fm <= 0) { b = mid; } else { a = mid; fa = fm; }
          }
          const r = (a + b) / 2;
          if (!roots.some(x => Math.abs(x - r) < 1e-6)) roots.push(r);
        }
        prevU = u; prevV = v;
      }

      // 對每個 x₁ 根，解 ∂L/∂x₁ = 0 搵 λ（若 ∂L/∂x₁ 唔依賴 λ 就直接檢查）
      const sols = [];
      for (const u of roots) {
        const dhu = evalNode(dh1, u, v0);
        const base = evalNode(dL1, u, v0);
        let lam;
        if (Math.abs(dhu) > 1e-12) {
          lam = -base / dhu;
        } else {
          // ∂h/∂x₁ = 0：λ 由另一個式 ∂L/∂x₂ = 0 決定
          const dL2 = derivNode(fTree, 1), dh2 = derivNode(hTree, 1);
          const b2 = evalNode(dL2, u, v0), d2 = evalNode(dh2, u, v0);
          if (Math.abs(d2) > 1e-12) lam = -b2 / d2;
          else { if (Math.abs(base) > 1e-9) continue; lam = 0; }
        }
        if (!isFinite(lam)) continue;
        // 驗證一階條件
        if (Math.abs(g1(u, lam)) > 1e-6) continue;
        if (Math.abs(hc(u)) > 1e-7) continue;
        sols.push({ x1: u, x2: v0, lam });
      }
      sols.sort((a, b) => a.x1 - b.x1);
      return sols;
    }

    $(".kk__go", root).addEventListener("click", () => {
      const fs = $(".kk__f", root).value, hs = $(".kk__h", root).value;
      const x2raw = $(".kk__x2", root).value;
      const lockX2 = x2raw !== "" && !isNaN(parseFloat(x2raw));
      const x2val = lockX2 ? parseFloat(x2raw) : 0;
      try {
        const fTree = parse(fs), hTree = parse(hs);
        const f = (x1, x2) => evalNode(fTree, x1, x2);
        const h = (x1, x2) => evalNode(hTree, x1, x2);
        const dL1 = derivNode(fTree, 0), dL2 = derivNode(fTree, 1);
        const dh1 = derivNode(hTree, 0), dh2 = derivNode(hTree, 1);

        // 從多個起點搵所有解
        const sols = [];
        const starts = [];
        if (lockX2) {
          sols.push(...solveX2Locked(fTree, hTree, x2val));
        } else {
          for (let a = -3; a <= 3; a += 0.5) {
            for (let b = -3; b <= 3; b += 0.5) starts.push([a, b]);
          }
        }
        for (const st of starts) {
          const r = solveStationary(fTree, hTree, st[0], st[1], 0);
          if (!r) continue;
          if (!isFinite(r.x1) || !isFinite(r.x2) || !isFinite(r.lam)) continue;
          const dup = sols.some(s => Math.abs(s.x1 - r.x1) < 1e-3 && Math.abs(s.x2 - r.x2) < 1e-3);
          if (!dup) sols.push(r);
        }
        sols.sort((a, b) => a.x1 - b.x1);

        if (!sols.length) {
          out.innerHTML = "<p class='kk__err'>搵唔到駐點。檢查吓你嘅 f 同 h 係咪寫錯，"
            + "或者呢個問題本身冇等式約束解。</p>";
          return;
        }

        const rows = sols.map(s => {
          // ∇²L = ∇²f + λ∇²h
          const Hf = hessian(fTree, s.x1, s.x2);
          const Hh = hessian(hTree, s.x1, s.x2);
          const H = [[0, 0], [0, 0]];
          for (let j = 0; j < 2; j++) for (let k = 0; k < 2; k++)
            H[j][k] = Hf[j][k] + s.lam * Hh[j][k];

          // 臨界方向：∇hᵀy = 0 ⟹ y = [h2, −h1]
          const g1 = evalNode(dh1, s.x1, s.x2), g2 = evalNode(dh2, s.x1, s.x2);
          const y = [g2, -g1];
          const q = y[0] * H[0][0] * y[0] + 2 * y[0] * y[1] * H[0][1] + y[1] * H[1][1] * y[1];
          const detH = H[0][0] * H[1][1] - H[0][1] * H[1][0];
          let kind, cls;
          if (q > 1e-8) { kind = "嚴格局部極小（充分條件成立）"; cls = "ok"; }
          else if (q < -1e-8) { kind = "嚴格局部極大"; cls = "bad"; }
          else { kind = "無法由二階條件判定"; cls = "warn"; }
          return Object.assign({}, s, { H, q, detH, kind, cls, g1, g2, y });
        });

        const first = rows[0];
        out.innerHTML = `
          <div class="kk__steps">
            <h4>逐步</h4>
            <ol class="kk__ol">
              <li><strong>Lagrangian：</strong><span class="sym">L(x, λ) = f(x) + λ·h(x)</span>（呢門課用 + 號慣例）</li>
              ${lockX2
                ? `<li><strong>鎖定 <span class="sym">x₂ = ${fmt(x2val, 4)}</span>：</strong>
                   只需解兩個方程 ——
                   <span class="sym">∂L/∂x₁ = 0</span> 同 <span class="sym">h(x₁, ${fmt(x2val, 4)}) = 0</span>
                   （未知數得 x₁ 同 λ 兩個）</li>`
                : `<li><strong>一階條件：</strong><span class="sym">∂L/∂x₁ = 0，∂L/∂x₂ = 0，∂L/∂λ = h(x) = 0</span> —— 3 個方程 3 個未知數</li>`}
              <li><strong>解出候選點：</strong>${rows.map(r =>
                `<span class="sym">(x₁, x₂) = (${fmt(r.x1, 4)}, ${fmt(r.x2, 4)})，λ = ${fmt(r.lam, 4)}</span>`).join("；")}</li>
              <li><strong>臨界方向：</strong><span class="sym">∇h(x*)ᵀy = 0</span> ⟹ 取
                <span class="sym">y = [${fmt(first.g2, 4)}, ${fmt(-first.g1, 4)}]ᵀ</span>（垂直於約束面）</li>
              <li><strong>二階測試：</strong>對每個解計 <span class="sym">yᵀ∇²L y</span>，睇正負</li>
            </ol>
          </div>
          <div class="tbl-wrap">
          <table class="tbl">
            <thead><tr><th>x*</th><th>λ*</th><th>∇²L</th><th>yᵀ∇²Ly</th><th>結論</th></tr></thead>
            <tbody>
            ${rows.map(r => `<tr>
              <td class="num">(${fmt(r.x1, 4)}, ${fmt(r.x2, 4)})</td>
              <td class="num">${fmt(r.lam, 4)}</td>
              <td class="num">[${fmt(r.H[0][0], 3)}, ${fmt(r.H[0][1], 3)}; ${fmt(r.H[1][0], 3)}, ${fmt(r.H[1][1], 3)}]</td>
              <td class="num">${fmt(r.q, 4)}</td>
              <td class="kk__k kk__k--${r.cls}">${r.kind}</td>
            </tr>`).join("")}
            </tbody>
          </table>
          </div>
          <p class="kk__warn">提醒：二階測試只可以喺<strong>臨界（切）方向</strong>上做。
          如果將 Hessian <em>成體</em>去測就錯咗 —— Lagrangian 嘅 Hessian 喺解度點經常係不定，
          而嗰個完全冇問題，因為不可行方向根本無關重要。</p>
          ${lockX2
            ? `<p class="kk__note">呢個就係 2526 終期試第 5 題 (b)：<span class="sym">x₂ = 0</span> 之下
               約束變成 <span class="sym">−x₁² + 1 = 0</span> ⟹ <span class="sym">x₁ = ±1</span>，
               兩個都係候選點，<span class="sym">λ* = 1</span>。</p>`
            : ""}`;
      } catch (err) {
        out.innerHTML = `<p class="kk__err">解析失敗：${err.message}。請用 <code>x1</code>、<code>x2</code>
          （數字 1、2）、<code>^</code> 做次方，同埋 sin/cos/exp/ln/sqrt。</p>`;
      }
    });
  }

  /* ============================================================
     5. 公式速查搜尋 / 篩選
     ============================================================ */
  function initFilter(root) {
    const input = $(".ff__q", root);
    const counter = $(".ff__count", root);
    const scope = root.parentElement || root;
    const cards = $$("[data-ff]", scope);
    const groups = $$("[data-ffgroup]", scope);
    if (!cards.length) return;
    function apply() {
      const q = (input.value || "").trim().toLowerCase();
      let shown = 0;
      cards.forEach(c => {
        const hay = (c.dataset.ff + " " + c.textContent).toLowerCase();
        const hit = !q || hay.indexOf(q) !== -1;
        c.classList.toggle("is-hidden", !hit);
        if (hit) shown++;
      });
      groups.forEach(g => {
        const vis = Array.from(g.querySelectorAll("[data-ff]")).some(c => !c.classList.contains("is-hidden"));
        g.classList.toggle("is-hidden", !vis);
      });
      // 隱藏標題同提示，如果下面冇任何命中
      $$(".rule", scope).forEach(r => {
        let n = r.nextElementSibling;
        let has = false;
        while (n && !n.classList.contains("rule")) {
          if (n.classList.contains("is-hidden")) { n = n.nextElementSibling; continue; }
          if (n.matches("[data-ff]")) { has = true; break; }
          if (n.querySelector && n.querySelector("[data-ff]")) {
            const anyVis = Array.from(n.querySelectorAll("[data-ff]")).some(c => !c.classList.contains("is-hidden"));
            if (anyVis) { has = true; break; }
          }
          n = n.nextElementSibling;
        }
        r.classList.toggle("is-hidden", q && !has);
      });
      counter.textContent = q ? `${shown} / ${cards.length} 條命中` : `共 ${cards.length} 條`;
    }
    input.addEventListener("input", apply);
    const clear = $(".ff__clear", root);
    if (clear) clear.addEventListener("click", () => { input.value = ""; apply(); input.focus(); });
    apply();
  }

  /* ============================================================
     6. 自測測驗（選擇題 + 計分 + 解析）
     ============================================================ */
  function initQuiz(root) {
    const raw = root.dataset.quiz || "[]";
    let data;
    try {
      data = JSON.parse(raw);
    } catch (e) {
      console.error("quiz JSON parse failed:", e, raw.slice(0, 200));
      $(".qz__list", root).innerHTML = "<p>測驗資料載入失敗。</p>";
      return;
    }
    const qwrap = $(".qz__list", root);
    const scoreBox = $(".qz__score", root);
    let answered = 0;
    let correct = 0;
    let revealed = new Set();

    data.forEach((q, qi) => {
      const card = el("section", "qz__item");
      card.innerHTML = `
        <div class="qz__head">
          <span class="qz__no">Q${qi + 1}</span>
          <span class="qz__tag">${q.tag || ""}</span>
        </div>
        <p class="qz__q">${q.q}</p>
        <div class="qz__opts">
          ${q.opts.map((o, oi) => `
            <button class="qz__opt" data-qi="${qi}" data-oi="${oi}">
              <span class="qz__k">${"ABCD"[oi]}</span>
              <span class="qz__t">${o}</span>
              <span class="qz__mark"></span>
            </button>`).join("")}
        </div>
        <div class="qz__exp" hidden>
          <p class="qz__expt">解析</p>
          <div>${q.exp}</div>
        </div>`;
      qwrap.appendChild(card);
    });

    qwrap.addEventListener("click", (e) => {
      const btn = e.target.closest(".qz__opt");
      if (!btn) return;
      const qi = +btn.dataset.qi, oi = +btn.dataset.oi;
      const q = data[qi];
      if (revealed.has(qi)) return;
      revealed.add(qi);
      answered++;
      const right = q.a === oi;
      if (right) correct++;
      const card = btn.closest(".qz__item");
      card.querySelectorAll(".qz__opt").forEach((b, i) => {
        b.classList.add("is-locked");
        if (i === q.a) b.classList.add("is-right");
        else if (i === oi) b.classList.add("is-wrong");
      });
      const exp = card.querySelector(".qz__exp");
      exp.hidden = false;
      card.classList.add(right ? "is-ok" : "is-bad");
      update();
    });

    function update() {
      const pct = answered ? Math.round(correct / answered * 100) : 0;
      scoreBox.innerHTML = `
        <div class="qz__ring" style="--p:${pct}">
          <span class="qz__pct">${pct}%</span>
        </div>
        <div class="qz__meta">
          <p class="qz__sc">已答 <strong>${answered}</strong> / ${data.length}　·　答啱 <strong>${correct}</strong></p>
          <p class="qz__hv">${pct >= 80 ? "穩陣。可以直接衝去寫答題簿。" : pct >= 50 ? "仲有少少位要補 —— 睇返解析。" : "未夠火候。建議先重讀公式速查表。" }</p>
        </div>`;
    }
    update();
  }

  /* ============================================================
     7. 學習進度追蹤（localStorage）
     ============================================================ */
  const KEY = "seem3440.progress.v1";
  function loadProgress() {
    try { return JSON.parse(localStorage.getItem(KEY)) || { done: [], quizzed: {} }; }
    catch (e) { return { done: [], quizzed: {} }; }
  }
  function saveProgress(p) { try { localStorage.setItem(KEY, JSON.stringify(p)); } catch (e) {} }

  function initProgress(root) {
    const p = loadProgress();
    root.innerHTML = `
      <div class="pg">
        <div class="pg__bar"><div class="pg__fill" style="width:0%"></div></div>
        <p class="pg__txt">閱讀進度：<strong>0%</strong></p>
      </div>`;
    function upd() {
      const total = document.documentElement.scrollHeight - window.innerHeight;
      const pct = total > 0 ? Math.min(100, Math.round(window.scrollY / total * 100)) : 0;
      $(".pg__fill", root).style.width = pct + "%";
      $(".pg__txt", root).innerHTML = `閱讀進度：<strong>${pct}%</strong>`;
      p.read = pct;
      saveProgress(p);
    }
    window.addEventListener("scroll", upd, { passive: true });
    upd();
  }

  /* ============================================================
     8. 摺疊 / 展開 細節
     ============================================================ */
  function initFold(root) {
    root.addEventListener("click", (e) => {
      const t = e.target.closest("[data-fold]");
      if (!t) return;
      const target = t.getAttribute("data-fold");
      const panel = document.getElementById(target);
      if (!panel) return;
      const open = panel.classList.toggle("is-open");
      t.classList.toggle("is-open", open);
      t.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* ============================================================
     9. Tabs
     ============================================================ */
  function initTabs(root) {
    root.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-tab]");
      if (!btn) return;
      const name = btn.dataset.tab;
      root.querySelectorAll("[data-tab]").forEach(b => {
        const on = b.dataset.tab === name;
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
      root.querySelectorAll("[data-panel]").forEach(p => {
        p.hidden = p.dataset.panel !== name;
      });
    });
  }

  /* ============================================================
     10. 目錄 (TOC) 高亮 + 側邊
     ============================================================ */
  function initTOC(root) {
    const links = $$("a[href^='#']", root);
    const heads = links.map(a => document.getElementById(a.getAttribute("href").slice(1))).filter(Boolean);
    if (!heads.length) return;
    function onScroll() {
      let cur = heads[0];
      heads.forEach(h => { if (h.getBoundingClientRect().top < 140) cur = h; });
      links.forEach(a => {
        const h = document.getElementById(a.getAttribute("href").slice(1));
        a.classList.toggle("is-cur", h === cur);
      });
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ============================================================
     11. 複製公式
     ============================================================ */
  function initCopy(root) {
    root.addEventListener("click", async (e) => {
      const btn = e.target.closest("[data-copy]");
      if (!btn) return;
      const src = document.querySelector(btn.dataset.copy);
      if (!src) return;
      const txt = (src.dataset.copyText || src.textContent || "").trim();
      try {
        await navigator.clipboard.writeText(txt);
        const old = btn.textContent;
        btn.textContent = "已複製 ✓";
        setTimeout(() => { btn.textContent = old; }, 1400);
      } catch (err) {
        btn.textContent = "複製失敗";
        setTimeout(() => { btn.textContent = "複製"; }, 1400);
      }
    });
  }

  /* ============================================================
     12. 窮舉列舉表生成器（data-enum）
     輸入兩個變數嘅上下界同目標係數，自動砌出窮舉列舉表同最優解。
     用嚟練手：砌表之前先喺度跑一次，睇下自己砌嘅表啱唔啱。
     ============================================================ */
  function initEnum(root) {
    const cfg = {
      c1: 6.5, c2: 5, c3: 0,
      A: [[2, 2, 7], [2, 1, 5]],       // a1 x1 + a2 x2 <= b
      B: [[1, 1, 1]],                   // b1 x1 + b2 x2 >= b
      lo: [0, 0], hi: [3, 3],
      sense: "max"
    };
    try {
      const raw = root.dataset.enum;
      if (raw) {
        const o = JSON.parse(raw);
        if (o.c1 !== undefined) cfg.c1 = o.c1;
        if (o.c2 !== undefined) cfg.c2 = o.c2;
        if (o.c3 !== undefined) cfg.c3 = o.c3;
        if (o.A) cfg.A = o.A;
        if (o.B) cfg.B = o.B;
        if (o.lo) cfg.lo = o.lo;
        if (o.hi) cfg.hi = o.hi;
        if (o.sense) cfg.sense = o.sense;
      }
    } catch (e) { /* 用預設值 */ }

    root.innerHTML = `
      <div class="en">
        <div class="en__in">
          <label class="fld"><span>x₁ 由</span><input class="en__lo1" type="number" step="1" value="${cfg.lo[0]}"></label>
          <label class="fld"><span>到</span><input class="en__hi1" type="number" step="1" value="${cfg.hi[0]}"></label>
          <label class="fld"><span>x₂ 由</span><input class="en__lo2" type="number" step="1" value="${cfg.lo[1]}"></label>
          <label class="fld"><span>到</span><input class="en__hi2" type="number" step="1" value="${cfg.hi[1]}"></label>
          <label class="fld"><span>目標</span>
            <select class="en__sense">
              <option value="max"${cfg.sense === "max" ? " selected" : ""}>最大化 z</option>
              <option value="min"${cfg.sense === "min" ? " selected" : ""}>最小化 z</option>
            </select></label>
          <button class="btn btn--primary en__go">砌表</button>
        </div>
        <div class="en__out" aria-live="polite"></div>
      </div>`;

    const out = $(".en__out", root);

    function num(sel, dflt) {
      const v = parseFloat($(sel, root).value);
      return isFinite(v) ? v : dflt;
    }

    function build() {
      const lo1 = num(".en__lo1", 0), hi1 = num(".en__hi1", 3);
      const lo2 = num(".en__lo2", 0), hi2 = num(".en__hi2", 3);
      const sense = $(".en__sense", root).value;

      const rows = [];
      let best = null;
      for (let x1 = lo1; x1 <= hi1; x1++) {
        for (let x2 = lo2; x2 <= hi2; x2++) {
          const viol = [];
          cfg.A.forEach((r, i) => {
            const lhs = r[0] * x1 + r[1] * x2;
            if (lhs > r[2] + 1e-9) viol.push("(" + (i + 1) + ")");
          });
          cfg.B.forEach((r, i) => {
            const lhs = r[0] * x1 + r[1] * x2;
            if (lhs < r[2] - 1e-9) viol.push("(" + (i + cfg.A.length + 1) + ")");
          });
          const z = cfg.c1 * x1 + cfg.c2 * x2 + (cfg.c3 || 0);
          const feasible = viol.length === 0;
          rows.push({ x1, x2, z, feasible, viol });
          if (feasible && (best === null ||
              (sense === "max" ? z > best.z : z < best.z))) {
            best = { x1, x2, z };
          }
        }
      }

      const feasibleCount = rows.filter(r => r.feasible).length;
      let html = `<div class="en__sum">`;
      if (best) {
        const cmp = sense === "max" ? "最大" : "最小";
        html += `<p class="en__best">最優解：x₁ = <strong>${best.x1}</strong>、
          x₂ = <strong>${best.x2}</strong>，z = <strong>${fmt(best.z, 4)}</strong>
          <span class="en__cmp">（${cmp}值）</span></p>`;
      } else {
        html += `<p class="en__best en__best--none">冇可行解 —— 檢查下你砌嘅上界係咪太細。</p>`;
      }
      html += `<p class="en__meta">共 ${rows.length} 個候選點，其中 ${feasibleCount} 個可行。</p>`;
      html += `</div>`;

      html += `<div class="tbl-wrap"><table class="en__tbl"><thead><tr>
        <th>x₁</th><th>x₂</th><th>可行性</th><th class="num">z</th>
      </tr></thead><tbody>`;
      rows.forEach(r => {
        const isBest = best && r.x1 === best.x1 && r.x2 === best.x2;
        html += `<tr class="${isBest ? "is-best" : ""}${r.feasible ? "" : " is-bad"}">
          <td class="num">${r.x1}</td><td class="num">${r.x2}</td>
          <td>${r.feasible ? "可行" : "不可行 " + r.viol.join("")}</td>
          <td class="num">${fmt(r.z, 4)}${isBest ? " ★" : ""}</td></tr>`;
      });
      html += `</tbody></table></div>`;
      html += `<p class="en__hint">★ = 最優解。<strong>“不可行 (n)”</strong> 括號入面係違反嘅約束編號，
        寫答案時要逐條講明點解唔可行。</p>`;

      out.innerHTML = html;
    }

    $(".en__go", root).addEventListener("click", build);
    root.addEventListener("input", build);
    build();
  }

/* ============================================================
   13. 馬爾可夫鏈轉移矩陣計算器（data-mc）
   輸入一步轉移矩陣 P 同步數 n，顯示 P^n、穩態分佈同每行嘅極限。
   ============================================================ */
  function initMC(root) {
    const cfg = {
      states: ["0", "1"],
      P: [[0.8, 0.2], [0.6, 0.4]],
      n: 2
    };
    try {
      const raw = root.dataset.mc;
      if (raw) {
        const o = JSON.parse(raw);
        if (o.states) cfg.states = o.states;
        if (o.P) cfg.P = o.P;
        if (o.n !== undefined) cfg.n = o.n;
      }
    } catch (e) { /* 用預設值 */ }

    const nStates = cfg.states.length;

    root.innerHTML = `
      <div class="mc">
        <div class="mc__in">
          <label class="fld fld--wide"><span>一步轉移矩陣 P（每行用逗號分隔，行之間用分號）</span>
            <input class="mc__pmat" value="${cfg.P.map(r => r.join(",")).join(";")}"></label>
          <label class="fld"><span>步數 n</span><input class="mc__n" type="number" min="1" max="60" value="${cfg.n}"></label>
          <label class="fld"><span>狀態名（逗號分隔）</span><input class="mc__states" value="${cfg.states.join(",")}"></label>
          <button class="btn btn--primary mc__go">計 Pⁿ</button>
        </div>
        <div class="mc__out" aria-live="polite"></div>
      </div>`;

    const out = $(".mc__out", root);

    function parseP(txt) {
      const rows = txt.split(";").map(r => r.trim()).filter(r => r.length);
      return rows.map(r => r.split(",").map(x => parseFloat(x.trim())));
    }

    function matMul(A, B) {
      const n = A.length, m = B[0].length, k = B.length;
      const C = [];
      for (let i = 0; i < n; i++) {
        C.push(new Array(m).fill(0));
        for (let j = 0; j < m; j++) {
          let s = 0;
          for (let t = 0; t < k; t++) s += A[i][t] * B[t][j];
          C[i][j] = s;
        }
      }
      return C;
    }

    function matPow(A, n) {
      const m = A.length;
      let R = A.map((row, i) => row.map((v, j) => (i === j ? 1 : 0)));
      let base = A;
      let e = n;
      while (e > 0) {
        if (e & 1) R = matMul(R, base);
        base = matMul(base, base);
        e >>= 1;
      }
      return R;
    }

    // 穩態分佈：反覆乘 P 直到收斂（簡單可靠）
    function steady(P, iters) {
      let v = P.map(() => 1 / P.length);
      for (let t = 0; t < iters; t++) {
        const w = new Array(P.length).fill(0);
        for (let i = 0; i < P.length; i++)
          for (let j = 0; j < P.length; j++) w[j] += v[i] * P[i][j];
        v = w;
      }
      return v;
    }

    function render() {
      const P = parseP($(".mc__pmat", root).value);
      const n = Math.max(1, Math.min(60, parseInt($(".mc__n", root).value, 10) || 1));
      const names = ($(".mc__states", root).value || "")
        .split(",").map(s => s.trim()).filter(s => s.length);
      const st = names.length === P.length ? names : P.map((_, i) => String(i));

      if (!P.length || P.some(r => r.length !== P.length || r.some(v => !isFinite(v)))) {
        out.innerHTML = `<div class="mc__err">矩陣格式唔啱：每行要同樣數目嘅數字，而且全部要係有限嘅。</div>`;
        return;
      }
      const rowSums = P.map(r => r.reduce((a, b) => a + b, 0));
      const bad = rowSums.some(s => Math.abs(s - 1) > 1e-6);

      const Pn = matPow(P, n);
      const pi = steady(P, 4000);

      let html = "";
      if (bad) {
        html += `<div class="mc__err">注意：呢個矩陣每一行加埋唔等於 1（第 ${
          rowSums.map((s, i) => `第 ${i + 1} 行 = ${fmt(s, 4)}`).join("，")}），
          所以唔係一個合法嘅轉移機率矩陣。以下數字只係純代數結果。</div>`;
      }

      html += `<p class="mc__lbl">P<sup>${n}</sup>（n = ${n}）</p>`;
      html += `<div class="tbl-wrap"><table class="mc__tbl"><thead><tr><th></th>`;
      st.forEach(s => { html += `<th class="num">${s}</th>`; });
      html += `</tr></thead><tbody>`;
      Pn.forEach((row, i) => {
        html += `<tr><td class="mc__rn">${st[i]}</td>`;
        row.forEach(v => { html += `<td class="num">${fmt(v, 4)}</td>`; });
        html += `</tr>`;
      });
      html += `</tbody></table></div>`;

      html += `<p class="mc__lbl">穩態分佈 π（π = πP，Σπ = 1）</p>`;
      html += `<div class="tbl-wrap"><table class="mc__tbl mc__tbl--pi"><thead><tr><th></th>`;
      st.forEach(s => { html += `<th class="num">${s}</th>`; });
      html += `<th class="num">Σ</th></tr></thead><tbody><tr><td class="mc__rn">π</td>`;
      pi.forEach(v => { html += `<td class="num">${fmt(v, 4)}</td>`; });
      html += `<td class="num">${fmt(pi.reduce((a, b) => a + b, 0), 4)}</td></tr></tbody></table></div>`;

      // 逐行極限
      const Pbig = matPow(P, 300);
      html += `<p class="mc__lbl">各行嘅長期極限（300 步之後）</p>`;
      html += `<div class="tbl-wrap"><table class="mc__tbl"><thead><tr><th></th>`;
      st.forEach(s => { html += `<th class="num">${s}</th>`; });
      html += `</tr></thead><tbody>`;
      Pbig.forEach((row, i) => {
        html += `<tr><td class="mc__rn">${st[i]}</td>`;
        row.forEach(v => { html += `<td class="num">${fmt(v, 4)}</td>`; });
        html += `</tr>`;
      });
      html += `</tbody></table></div>`;

      html += `<p class="mc__hint">解讀：如果每一行最後都變成同一個向量
        （π），呢條鏈就係<strong>不可約</strong>（irreducible）而且<strong>非週期</strong>，
        長期極限就係穩態分佈。如果每一行最後變成唔同嘅向量，
        呢條鏈係<strong>可約</strong>（reducible），起點會影響長期分佈。
        順帶一提，狀態 i 嘅期望返回時間係 <span class="sym">μᵢᵢ = 1/πᵢ</span>。</p>`;

      out.innerHTML = html;
    }

    $(".mc__go", root).addEventListener("click", render);
    root.addEventListener("input", render);
    render();
  }

  function initDP(root) {
    const cfg = {
      Y: 5,
      // 每個用途：{ v: 單位收益, w: 單位消耗, name: 名稱 }
      items: [
        { v: 65, w: 2, name: "用途 1" },
        { v: 30, w: 1, name: "用途 2" },
        { v: 80, w: 3, name: "用途 3" }
      ],
      sense: "max"
    };
    try {
      const raw = root.dataset.dp;
      if (raw) {
        const o = JSON.parse(raw);
        if (o.Y !== undefined) cfg.Y = o.Y;
        if (o.items) cfg.items = o.items;
        if (o.sense) cfg.sense = o.sense;
      }
    } catch (e) { /* 用預設值 */ }

    root.innerHTML = `
      <div class="dp">
        <div class="dp__in">
          <label class="fld"><span>資源上限 Y</span><input class="dp__Y" type="number" min="1" max="40" value="${cfg.Y}"></label>
          <label class="fld fld--wide"><span>各用途（名稱:單位收益:單位消耗，用分號分隔）</span>
            <input class="dp__items" value="${cfg.items.map(i => `${i.name}:${i.v}:${i.w}`).join(";")}"></label>
          <label class="fld"><span>目標</span>
            <select class="dp__sense">
              <option value="max"${cfg.sense === "max" ? " selected" : ""}>最大化總收益</option>
              <option value="min"${cfg.sense === "min" ? " selected" : ""}>最小化總成本</option>
            </select></label>
          <button class="btn btn--primary dp__go">砌倒推表</button>
        </div>
        <div class="dp__out" aria-live="polite"></div>
      </div>`;

    const out = $(".dp__out", root);

    function parseItems(txt) {
      return txt.split(";").map(s => s.trim()).filter(s => s.length).map(s => {
        const parts = s.split(":").map(x => x.trim());
        return {
          name: parts[0] || "用途",
          v: parseFloat(parts[1]) || 0,
          w: Math.max(1, parseInt(parts[2], 10) || 1)
        };
      }).filter(i => isFinite(i.v));
    }

    // 倒推：f*_j(y) = max/min_{0<=x<=floor(y/w_j)} [ v_j*x + f*_{j+1}(y - w_j*x) ]
    function build(Y, items, sense) {
      const n = items.length;
      // f[j][y] = { val, x }
      const f = [];
      for (let j = n + 1; j >= 1; j--) f[j] = [];
      for (let y = 0; y <= Y; y++) f[n + 1][y] = { val: 0, x: 0 };
      for (let j = n; j >= 1; j--) {
        for (let y = 0; y <= Y; y++) {
          let best = null;
          const maxX = Math.floor(y / items[j - 1].w);
          for (let x = 0; x <= maxX; x++) {
            const val = items[j - 1].v * x + f[j + 1][y - items[j - 1].w * x].val;
            if (best === null ||
                (sense === "max" ? val > best.val : val < best.val)) {
              best = { val: val, x: x };
            }
          }
          f[j][y] = best;
        }
      }
      return f;
    }

    function render() {
      const Y = Math.max(1, Math.min(40, parseInt($(".dp__Y", root).value, 10) || 1));
      const items = parseItems($(".dp__items", root).value);
      const sense = $(".dp__sense", root).value;

      if (!items.length) {
        out.innerHTML = `<div class="mc__err">至少要輸入一個用途。</div>`;
        return;
      }
      const n = items.length;
      const f = build(Y, items, sense);
      const cmp = sense === "max" ? "最大" : "最小";

      let html = "";

      // 每一階段嘅表：行 = 狀態 y，列 = 決策 x
      for (let j = n; j >= 1; j--) {
        const it = items[j - 1];
        html += `<p class="dp__stage">階段 ${j} — ${it.name}
          （單位收益 ${fmt(it.v, 4)}，單位消耗 ${it.w}）</p>`;
        const maxX = Math.floor(Y / it.w);
        html += `<div class="tbl-wrap"><table class="dp__tbl"><thead><tr><th>y \\ x</th>`;
        for (let x = 0; x <= maxX; x++) html += `<th class="num">${x}</th>`;
        html += `<th class="num">${cmp}值</th><th class="num">x*</th></tr></thead><tbody>`;
        for (let y = 0; y <= Y; y++) {
          html += `<tr><td class="dp__rn">${y}</td>`;
          for (let x = 0; x <= maxX; x++) {
            if (it.w * x > y) { html += `<td class="num">–</td>`; continue; }
            const val = it.v * x + f[j + 1][y - it.w * x].val;
            const isBest = f[j][y].x === x && it.w * x <= y;
            html += `<td class="num${isBest ? " is-best" : ""}">${fmt(val, 4)}</td>`;
          }
          html += `<td class="num is-best">${fmt(f[j][y].val, 4)}</td>`;
          html += `<td class="num">${f[j][y].x}</td></tr>`;
        }
        html += `</tbody></table></div>`;
      }

      // 回溯
      const alloc = new Array(n).fill(0);
      let y = Y;
      for (let j = 1; j <= n; j++) {
        alloc[j - 1] = f[j][y].x;
        y -= items[j - 1].w * alloc[j - 1];
      }
      const total = f[1][Y].val;

      html += `<div class="dp__sum">
        <p class="dp__best">${cmp}總收益 = <strong>${fmt(total, 4)}</strong>
          <span class="mc__cmp">（f*₁(${Y})）</span></p>
        <p class="mc__meta">最優分配：${items.map((it, k) =>
          `${it.name} → ${alloc[k]} 單位`).join("，")}。
          用掉 ${items.reduce((s, it, k) => s + it.w * alloc[k], 0)} / ${Y} 單位資源。</p>
      </div>`;

      html += `<p class="mc__hint">表讀法：第 <span class="sym">j</span> 個表嘅橫行係
        <strong>狀態</strong> <span class="sym">y</span>（仲有幾多資源未派），
        直行係<strong>決策</strong> <span class="sym">x</span>（今次派幾多）。
        斜格 = 呢一步嘅收益 + 下一階段嘅${cmp}值；
        粗體格 = 該行嘅${cmp}值同最優決策。
        呢個表就係 DP 嘅全部工作 —— 考試答題時每一格都要寫出計數過程。</p>`;

      out.innerHTML = html;
    }

    $(".dp__go", root).addEventListener("click", render);
    root.addEventListener("input", render);
    render();
  }

  /* ============================================================
     啟動
     ============================================================ */
  document.addEventListener("DOMContentLoaded", () => {
    $$("[data-ls]").forEach(initLineSearch);
    $$("[data-definite]").forEach(initDefinite);
    $$("[data-bigm]").forEach(initBigM);
    $$("[data-kkt]").forEach(initKKT);
    $$("[data-filter]").forEach(initFilter);
    $$("[data-quiz]").forEach(initQuiz);
    $$("[data-progress]").forEach(initProgress);
    $$("[data-fold]").forEach(initFold);
    $$("[data-tabs]").forEach(initTabs);
    $$("[data-toc]").forEach(initTOC);
    $$("[data-copy]").forEach(initCopy);
    $$("[data-enum]").forEach(initEnum);
    $$("[data-mc]").forEach(initMC);
    $$("[data-dp]").forEach(initDP);
  });
})();
