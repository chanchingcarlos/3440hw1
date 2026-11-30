#!/usr/bin/env python3
"""KKT 助手嘅 Python 參考實作 —— 用嚟核對 tools.js 嘅結果。

問題（2526 終期試第 5 題）：
    f(x) = (x1^2 + e^x2) / (x2 + 1)
    h(x) = -x1^2 + x2 + 1 = 0
"""
import math
import sys

E = math.e


# ---------------------------------------------------------------- 解析器
class Num:
    def __init__(self, v): self.v = v
    def ev(self, x1, x2): return self.v
    def d(self, k): return Num(0.0)


class Var:
    def __init__(self, k): self.k = k          # 0 = x1, 1 = x2
    def ev(self, x1, x2): return x1 if self.k == 0 else x2
    def d(self, k): return Num(1.0 if self.k == k else 0.0)


class Neg:
    def __init__(self, a): self.a = a
    def ev(self, x1, x2): return -self.a.ev(x1, x2)
    def d(self, k): return Neg(self.a.d(k))


class Bin:
    def __init__(self, op, a, b): self.op, self.a, self.b = op, a, b
    def ev(self, x1, x2): return _binop(self.op, self.a.ev(x1, x2), self.b.ev(x1, x2))
    def d(self, k):
        a, b = self.a, self.b
        da, db = a.d(k), b.d(k)
        if self.op == "+": return Bin("+", da, db)
        if self.op == "-": return Bin("-", da, db)
        if self.op == "*": return Bin("+", Bin("*", da, b), Bin("*", a, db))
        if self.op == "/":
            num = Bin("-", Bin("*", da, b), Bin("*", a, db))
            return Bin("/", num, Bin("^", b, Num(2.0)))
        if self.op == "^":
            # d(a^b) = b*a^(b-1)*a' + a^b*ln(a)*b'
            # 但如果 b 係整數，就唔好行 ln(a) —— ln(負數) 會變 nan，
            # 而 x1^2 呢類嘅底數完全冇問題。所以整數次方直接用冪律。
            # 另外：ln(a)*b' 當 b' = 0 時應該直接拎走，唔好乘落去，
            # 因為 nan * 0 依然係 nan。
            if isinstance(b, Num) and float(b.v).is_integer():
                n = int(b.v)
                if n == 0:
                    return Num(0.0)
                if n == 1:
                    return da
                t1 = Bin("*", Num(float(n)), Bin("*", Bin("^", a, Num(float(n - 1))), da))
                # 注意：呢個係「b 嘅導數」係咪 0，唔係「b 本身」係咪 0。
                if isinstance(db, Num) and db.v == 0.0:
                    return t1
                t2 = Bin("*", Bin("^", a, b), Bin("*", Fn("ln", a), db))
                return Bin("+", t1, t2)
            t1 = Bin("*", b, Bin("*", Bin("^", a, Bin("-", b, Num(1.0))), da))
            if isinstance(db, Num) and db.v == 0.0:
                return t1
            ln_a = Fn("ln", a)
            t2 = Bin("*", Bin("^", a, b), Bin("*", ln_a, db))
            return Bin("+", t1, t2)
        raise ValueError(self.op)


class Fn:
    def __init__(self, name, a): self.name, self.a = name, a
    def ev(self, x1, x2):
        u = self.a.ev(x1, x2)
        try:
            if self.name in ("ln", "log"):
                return math.log(u) if u > 0 else float("nan")
            if self.name == "sqrt":
                return math.sqrt(u) if u >= 0 else float("nan")
            return {"sin": math.sin, "cos": math.cos, "tan": math.tan,
                    "exp": math.exp, "abs": abs}[self.name](u)
        except (OverflowError, ValueError):
            return float("nan")
    def d(self, k):
        u = self.a.ev(0.0, 0.0)
        du = self.a.d(k)
        n = self.name
        if n == "sin": return Bin("*", Fn("cos", self.a), du)
        if n == "cos": return Neg(Bin("*", Fn("sin", self.a), du))
        if n == "tan": return Bin("*", Num(1 + math.tan(u) ** 2), du)
        if n == "exp": return Bin("*", Fn("exp", self.a), du)
        if n in ("ln", "log"): return Bin("/", du, self.a)
        if n == "sqrt":
            return Bin("/", du, Bin("*", Num(2.0), Fn("sqrt", self.a)))
        if n == "abs": return Num(0.0)
        raise ValueError(n)


def _binop(op, a, b):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/":
        if b == 0: return float("nan")
        return a / b
    if op == "^":
        if a < 0 and not float(b).is_integer():
            return float("nan")
        if a == 0 and b < 0:
            return float("nan")
        try:
            return a ** b
        except (OverflowError, ZeroDivisionError, ValueError):
            return float("nan")
    raise ValueError(op)


class P:
    def __init__(self, s): self.s = s; self.i = 0

    def peek(self): return self.s[self.i] if self.i < len(self.s) else ""

    def eat(self, c):
        if self.s[self.i:self.i + 1] == c:
            self.i += 1
            return True
        return False

    def expr(self):
        n = self.term()
        while True:
            if self.eat("+"): n = Bin("+", n, self.term())
            elif self.eat("-"): n = Bin("-", n, self.term())
            else: return n

    def term(self):
        n = self.unary()
        while True:
            if self.eat("*"): n = Bin("*", n, self.unary())
            elif self.eat("/"): n = Bin("/", n, self.unary())
            else: return n

    def power(self):
        # ^ 的底數只可以係「原子」（括號、數字、變數、函數），
        # 唔可以係 unary 表達式 —— 否則 -x1^2 會被解析成 (-x1)^2，
        # 但數學上 -x1^2 = -(x1^2)。
        # unary() 負責處理前置負號，所以底數用 primary()。
        base = self.primary()
        if self.eat("^"):
            return Bin("^", base, self.unary())
        return base

    def unary(self):
        if self.eat("-"): return Neg(self.power())
        if self.eat("+"): return self.unary()
        return self.power()

    def primary(self):
        if self.eat("("):
            n = self.expr()
            if not self.eat(")"): raise ValueError("缺少右括號")
            return n
        rest = self.s[self.i:]
        for fn in ("sin", "cos", "tan", "exp", "ln", "log", "sqrt", "abs"):
            if rest.startswith(fn):
                self.i += len(fn)
                if not self.eat("("): raise ValueError(f"函數 {fn} 後面要加括號")
                arg = self.expr()
                if not self.eat(")"): raise ValueError("缺少右括號")
                return Fn(fn, arg)
        j = 0
        while j < len(rest) and (rest[j].isdigit() or rest[j] == "."): j += 1
        if j:
            # 科學記數法
            if j < len(rest) and rest[j] in "eE":
                k = j + 1
                if k < len(rest) and rest[k] in "+-": k += 1
                d = 0
                while k < len(rest) and rest[k].isdigit(): k += 1; d += 1
                if d: j = k
            self.i += j
            return Num(float(rest[:j]))
        if rest[:1] in ("e", "E"):
            self.i += 1
            return Num(E)
        if rest[:2].lower() in ("x1", "x2"):
            self.i += 2
            return Var(0 if rest[1] == "1" else 1)
        raise ValueError(f"睇唔明嘅字元：{rest[:1]!r}")

    def parse(self):
        n = self.expr()
        if self.i < len(self.s): raise ValueError(f"多咗內容：{self.s[self.i:]!r}")
        return n


def parse(src):
    s = "".join(src.split()).replace("−", "-").replace("×", "*")
    return P(s).parse()


# ---------------------------------------------------------------- Hessian
def hessian(node, x1, x2):
    H = [[0.0, 0.0], [0.0, 0.0]]
    e = 1e-4
    for j in range(2):
        for k in range(2):
            pp = [x1, x2]; pp[j] += e; pp[k] += e
            pm = [x1, x2]; pm[j] += e; pm[k] -= e
            mp = [x1, x2]; mp[j] -= e; mp[k] += e
            mm = [x1, x2]; mm[j] -= e; mm[k] -= e
            H[j][k] = (node.ev(pp[0], pp[1]) - node.ev(pm[0], pm[1])
                       - node.ev(mp[0], mp[1]) + node.ev(mm[0], mm[1])) / (4 * e * e)
    return H


# ---------------------------------------------------------------- 求解
def solve3(M, v):
    A = [row[:] + [v[i]] for i, row in enumerate(M)]
    for c in range(3):
        p = max(range(c, 3), key=lambda r: abs(A[r][c]))
        if abs(A[p][c]) < 1e-14: return None
        A[c], A[p] = A[p], A[c]
        for r in range(3):
            if r == c: continue
            f = A[r][c] / A[c][c]
            for k in range(c, 4): A[r][k] -= f * A[c][k]
    return [A[0][3] / A[0][0], A[1][3] / A[1][1], A[2][3] / A[2][2]]


def solve_stationary(fT, hT, x0, y0, lam0):
    dL1, dL2 = fT.d(0), fT.d(1)
    dh1, dh2 = hT.d(0), hT.d(1)

    def G(u, v, l):
        return [dL1.ev(u, v) + l * dh1.ev(u, v),
                dL2.ev(u, v) + l * dh2.ev(u, v),
                hT.ev(u, v)]

    u, v, l = x0, y0, lam0
    for _ in range(200):
        b0 = G(u, v, l)
        if max(abs(x) for x in b0) < 1e-12: break
        e = 1e-6
        A = []
        for j in range(3):
            p = [u, v, l]; p[j] += e
            gp = G(p[0], p[1], p[2])
            A.append([(gp[i] - b0[i]) / e for i in range(3)])
        M = [[A[0][0], A[1][0], A[2][0]],
             [A[0][1], A[1][1], A[2][1]],
             [A[0][2], A[1][2], A[2][2]]]
        sol = solve3(M, [-b0[0], -b0[1], -b0[2]])
        if sol is None: return None
        u += sol[0]; v += sol[1]; l += sol[2]
        if not all(map(math.isfinite, (u, v, l))): return None
        if max(abs(x) for x in sol) < 1e-13: break
    else:
        return None
    if abs(hT.ev(u, v)) > 1e-6: return None
    if abs(dL1.ev(u, v) + l * dh1.ev(u, v)) > 1e-6: return None
    if abs(dL2.ev(u, v) + l * dh2.ev(u, v)) > 1e-6: return None
    return {"x1": u, "x2": v, "lam": l}


def roots_of(fn, lo=-8.0, hi=8.0, step=0.005):
    roots, prev_u, prev_v = [], lo, fn(lo)
    n = int((hi - lo) / step) + 1
    for i in range(1, n + 1):
        u = lo + i * step
        v = fn(u)
        if prev_v == 0.0:
            roots.append(prev_u)
        elif prev_v * v < 0:
            a, b, fa = prev_u, u, prev_v
            for _ in range(80):
                mid = (a + b) / 2
                fm = fn(mid)
                if fa * fm <= 0: b = mid
                else: a, fa = mid, fm
            roots.append((a + b) / 2)
        prev_u, prev_v = u, v
    out = []
    for r in roots:
        if not any(abs(r - x) < 1e-6 for x in out): out.append(r)
    return sorted(out)


def solve_x2_locked(fT, hT, v0):
    """鎖定 x₂ = v0：由 h(x₁,v₀)=0 搵 x₁ 根，再由 ∂L/∂x₁=0 求 λ。"""
    dL1, dh1 = fT.d(0), hT.d(0)
    dL2, dh2 = fT.d(1), hT.d(1)
    sols = []
    for u in roots_of(lambda t: hT.ev(t, v0)):
        base = dL1.ev(u, v0)
        dhu = dh1.ev(u, v0)
        if abs(dhu) > 1e-12:
            lam = -base / dhu
        else:
            b2, d2 = dL2.ev(u, v0), dh2.ev(u, v0)
            if abs(d2) > 1e-12: lam = -b2 / d2
            else:
                if abs(base) > 1e-9: continue
                lam = 0.0
        if not math.isfinite(lam): continue
        if abs(dL1.ev(u, v0) + lam * dh1.ev(u, v0)) > 1e-6: continue
        if abs(hT.ev(u, v0)) > 1e-7: continue
        sols.append({"x1": u, "x2": v0, "lam": lam})
    return sols


def analyse(sols, fT, hT):
    rows = []
    for s in sols:
        Hf = hessian(fT, s["x1"], s["x2"])
        Hh = hessian(hT, s["x1"], s["x2"])
        H = [[Hf[j][k] + s["lam"] * Hh[j][k] for k in range(2)] for j in range(2)]
        g1 = hT.d(0).ev(s["x1"], s["x2"])
        g2 = hT.d(1).ev(s["x1"], s["x2"])
        y = [g2, -g1]
        q = (y[0] * H[0][0] * y[0] + 2 * y[0] * y[1] * H[0][1] + y[1] * H[1][1] * y[1])
        kind = "嚴格局部極小" if q > 1e-8 else ("嚴格局部極大" if q < -1e-8 else "無法判定")
        rows.append({**s, "H": H, "y": y, "q": q, "kind": kind})
    return rows


def main():
    fs = sys.argv[1] if len(sys.argv) > 1 else "(x1^2 + e^x2)/(x2 + 1)"
    hs = sys.argv[2] if len(sys.argv) > 2 else "-x1^2 + x2 + 1"
    fT, hT = parse(fs), parse(hs)
    print(f"f = {fs}\nh = {hs}\n")

    print("== 鎖定 x2 = 0 ==")
    for s in solve_x2_locked(fT, hT, 0.0):
        print("  ", {k: round(v, 8) for k, v in s.items()})
    for r in analyse(solve_x2_locked(fT, hT, 0.0), fT, hT):
        print(f"   x=({r['x1']:.6f},{r['x2']:.6f}) lam={r['lam']:.6f} "
              f"y={r['y'][0]:.4f},{r['y'][1]:.4f} q={r['q']:.6f} {r['kind']}")

    print("\n== 完整 3 方程系統 ==")
    sols = []
    for a in [i / 2 for i in range(-6, 7)]:
        for b in [i / 2 for i in range(-6, 7)]:
            r = solve_stationary(fT, hT, a, b, 0.0)
            if not r: continue
            if not all(map(math.isfinite, r.values())): continue
            if any(abs(r["x1"] - s["x1"]) < 1e-3 and abs(r["x2"] - s["x2"]) < 1e-3 for s in sols):
                continue
            sols.append(r)
    sols.sort(key=lambda s: s["x1"])
    for r in sols:
        print("  ", {k: round(v, 8) for k, v in r.items()})
    for r in analyse(sols, fT, hT):
        print(f"   x=({r['x1']:.6f},{r['x2']:.6f}) lam={r['lam']:.6f} "
              f"y={r['y'][0]:.4f},{r['y'][1]:.4f} q={r['q']:.6f} {r['kind']}")


if __name__ == "__main__":
    main()
