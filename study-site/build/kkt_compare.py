#!/usr/bin/env python3
"""比較 tools.js 嘅 KKT 助手同 Python 參考實作（kkt_reference.py）嘅結果。

用法：python3 build/kkt_compare.py
"""
import json, os, subprocess, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import smoke_test as S
import kkt_reference as K

CASES = [
    # (名, f, h, 鎖定 x₂ or None)
    ("2526 第 5 題 (b) 鎖定 x₂=0", "(x1^2 + e^x2)/(x2 + 1)", "-x1^2 + x2 + 1", 0.0),
    ("2526 第 5 題 完整系統", "(x1^2 + e^x2)/(x2 + 1)", "-x1^2 + x2 + 1", None),
    ("橢圓上找最近點", "x1^2 + x2^2", "x1^2 + 4*x2^2 - 4", None),
    ("拋物線", "x1^2 + 2*x2^2", "x1 + x2 - 1", None),
    ("平移二次函數", "(x1 - 1)^2 + (x2 - 2)^2", "x1 + x2 - 3", None),
    ("指數", "exp(x1) + x2^2", "x1 + x2 - 1", None),
    ("負號測試", "-x1^2 - x2^2", "x1 + x2 - 1", None),
]


def py_solve(fs, hs, lock):
    fT, hT = K.parse(fs), K.parse(hs)
    if lock is not None:
        sols = K.solve_x2_locked(fT, hT, lock)
    else:
        sols = []
        for a in [i / 2 for i in range(-6, 7)]:
            for b in [i / 2 for i in range(-6, 7)]:
                r = K.solve_stationary(fT, hT, a, b, 0.0)
                if not r: continue
                if not all(map(lambda v: isinstance(v, float) and v == v and abs(v) != float("inf"), r.values())):
                    continue
                if any(abs(r["x1"] - s["x1"]) < 1e-3 and abs(r["x2"] - s["x2"]) < 1e-3 for s in sols):
                    continue
                sols.append(r)
        sols.sort(key=lambda s: s["x1"])
    rows = K.analyse(sols, fT, hT)
    return [{"x1": r["x1"], "x2": r["x2"], "lam": r["lam"], "q": r["q"], "kind": r["kind"]} for r in rows]


def js_solve(ws, fs, hs, lock):
    """喺瀏覽器入面用頁面本身個 KKT 助手求解，再讀佢輸出嘅表格。"""
    js = """
    (() => {
      const root = document.querySelector('.kk');
      const fIn = root.querySelector('.kk__f');
      const hIn = root.querySelector('.kk__h');
      const x2In = root.querySelector('.kk__x2');
      fIn.value = %s; hIn.value = %s;
      x2In.value = %s === null ? '' : String(%s);
      root.querySelector('.kk__go').click();
      const out = root.querySelector('.kk__out');
      const num = (s) => {
        const v = parseFloat(String(s).replace(/[^0-9eE+\\-.]/g, ''));
        return Number.isFinite(v) ? v : null;
      };
      const rows = Array.from(out.querySelectorAll('table tbody tr')).map(tr => {
        const td = tr.querySelectorAll('td');
        const m = String(td[0].textContent).match(/\\(([^,]+),\\s*([^)]+)\\)/);
        return {
          x1: m ? num(m[1]) : null,
          x2: m ? num(m[2]) : null,
          lam: num(td[1].textContent),
          q: num(td[3].textContent),
          kind: td[4].textContent.trim(),
        };
      });
      const err = out.querySelector('.kk__err');
      return { rows, err: err ? err.textContent.trim() : null };
    })()
    """ % (json.dumps(fs), json.dumps(hs),
           "null" if lock is None else json.dumps(lock),
           "null" if lock is None else json.dumps(lock))
    return S.evaluate(ws, js)


def close(a, b, tol=1e-3):
    if a is None or b is None: return False
    try: return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError): return False


def main():
    proc = S.start_chrome()
    if not S.wait_port():
        print("chrome 啟動失敗"); return 1
    fails = []
    try:
        ws, _ = S.open_tab("about:blank")
        S.goto(ws, f"file://{S.SITE}/ch6-constrained.html")
        for name, fs, hs, lock in CASES:
            print(f"\n=== {name} ===")
            print(f"    f = {fs}")
            print(f"    h = {hs}" + (f"   鎖定 x₂ = {lock}" if lock is not None else ""))
            py = py_solve(fs, hs, lock)
            js = js_solve(ws, fs, hs, lock)
            print(f"    Python: {len(py)} 個解")
            for r in py:
                print(f"       x=({r['x1']:.6f},{r['x2']:.6f}) lam={r['lam']:.6f} q={r['q']:.6f} {r['kind']}")
            if js.get("err"):
                print(f"    JS 錯誤: {js['err'][:120]}")
                fails.append(f"{name}: JS 報錯")
                continue
            print(f"    JS:     {len(js['rows'])} 個解")
            for r in js["rows"]:
                def f(v): return "None" if v is None else f"{v:.6f}"
                print(f"       x=({f(r['x1'])},{f(r['x2'])}) lam={f(r['lam'])} q={f(r['q'])} {r['kind']}")
            if len(py) != len(js["rows"]):
                fails.append(f"{name}: 解數目唔同 (py={len(py)} js={len(js['rows'])})")
                continue
            # 逐個配對（x1 排序）
            for p, j in zip(py, js["rows"]):
                if not (close(p["x1"], j["x1"]) and close(p["x2"], j["x2"])
                        and close(p["lam"], j["lam"]) and close(p["q"], j["q"], 1e-2)):
                    fails.append(f"{name}: 數值唔同 py={p} js={j}")
                    print("    !! MISMATCH")
                if p["kind"].split("（")[0] not in j["kind"]:
                    fails.append(f"{name}: 結論唔同 py={p['kind']} js={j['kind']}")
    finally:
        proc.terminate()

    print("\n" + "=" * 62)
    if fails:
        print(f"FAILED ({len(fails)}):")
        for f in fails: print("  -", f)
        return 1
    print("全部一致：JS 同 Python 參考實作結果相同 ✓")
    return 0


if __name__ == "__main__":
    sys.exit(main())
