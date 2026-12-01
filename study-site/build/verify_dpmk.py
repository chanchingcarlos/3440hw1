# -*- coding: utf-8 -*-
"""Verify every number that appears on dpmk.html.

Run:  python3 build/verify_dpmk.py
"""
import numpy as np
from fractions import Fraction as F

OK = []
BAD = []


def chk(label, got, want, tol=1e-6):
    if isinstance(want, (list, tuple)) and want and isinstance(want[0], (list, tuple)):
        good = (len(got) == len(want)
                and all(abs(float(a) - float(b)) <= tol
                        for ra, rb in zip(got, want) for a, b in zip(ra, rb)))
    elif isinstance(want, (list, tuple)):
        good = len(got) == len(want) and all(
            abs(float(a) - float(b)) <= tol for a, b in zip(got, want))
    elif isinstance(want, (int, float)) and isinstance(got, (int, float)):
        good = abs(float(got) - float(want)) <= tol
    else:
        good = got == want
    (OK if good else BAD).append(label)
    print(("  ok  " if good else "  BAD ") + label + f"  got={got!r} want={want!r}")


def matpow(A, n):
    """真正嘅矩陣冪（numpy 嘅 ** 係逐元素乘積，唔係矩陣乘積）。"""
    return np.linalg.matrix_power(A, n)


def steady(P):
    """解 π = πP 加 Σπ = 1：將 P^T − I 最後一行換成正規化條件。"""
    m = P.shape[0]
    A = P.T - np.eye(m)
    A[-1, :] = np.ones(m)
    b = np.zeros(m)
    b[-1] = 1.0
    return np.linalg.solve(A, b)


print("=" * 68)
print("1. DP Example 4.3 — cargo / knapsack")
print("=" * 68)
v = [65, 30, 80]
w = [2, 1, 3]
Y = 5
n = 3
# stage 3 (last item) is index 2
f = {}
for j in range(n + 1, 0, -1):
    f[j] = {}
    for y in range(0, Y + 1):
        if j == n + 1:
            f[j][y] = (0, 0)
            continue
        best = None
        for x in range(0, y // w[j - 1] + 1):
            val = v[j - 1] * x + f[j + 1][y - w[j - 1] * x][0]
            if best is None or val > best[0]:
                best = (val, x)
        f[j][y] = best

chk("stage3 f*(0)", f[3][0][0], 0)
chk("stage3 f*(1)", f[3][1][0], 0)
chk("stage3 f*(2)", f[3][2][0], 0)
chk("stage3 f*(3)", f[3][3][0], 80)
chk("stage3 f*(4)", f[3][4][0], 80)
chk("stage3 f*(5)", f[3][5][0], 80)
chk("stage3 x*(3)", f[3][3][1], 1)
chk("stage3 x*(5)", f[3][5][1], 1)

chk("stage2 f*(1)", f[2][1][0], 30)
chk("stage2 x*(1)", f[2][1][1], 1)
chk("stage2 f*(3)", f[2][3][0], 90)
chk("stage2 x*(3)", f[2][3][1], 3)
chk("stage2 f*(5)", f[2][5][0], 150)
chk("stage2 x*(5)", f[2][5][1], 5)
# individual cells of stage 2
chk("stage2 y=5 x=0", v[1] * 0 + f[3][5][0], 80)
chk("stage2 y=5 x=1", v[1] * 1 + f[3][4][0], 110)
chk("stage2 y=5 x=2", v[1] * 2 + f[3][3][0], 140)
chk("stage2 y=5 x=3", v[1] * 3 + f[3][2][0], 90)
chk("stage2 y=5 x=4", v[1] * 4 + f[3][1][0], 120)
chk("stage2 y=5 x=5", v[1] * 5 + f[3][0][0], 150)

chk("stage1 x=0", v[0] * 0 + f[2][5][0], 150)
chk("stage1 x=1", v[0] * 1 + f[2][3][0], 155)
chk("stage1 x=2", v[0] * 2 + f[2][1][0], 160)
chk("stage1 f*(5)", f[1][5][0], 160)
chk("stage1 x*(5)", f[1][5][1], 2)

# backtrack
alloc = [0] * 3
y = 5
for j in range(1, 4):
    alloc[j - 1] = f[j][y][1]
    y -= w[j - 1] * alloc[j - 1]
chk("backtrack alloc", alloc, [2, 1, 0])
chk("resource used", sum(w[j] * alloc[j] for j in range(3)), 5)

print()
print("=" * 68)
print("2. DP Example 4.4 — stochastic milk allocation")
print("=" * 68)
g, sv = 2.0, 0.5
pd = {1: [0.6, 0.0, 0.4], 2: [0.5, 0.1, 0.4], 3: [0.4, 0.3, 0.3]}


def rev(x, d):
    """revenue from allocating x litres to a store with demand d"""
    sold = min(x, d)
    surplus = max(x - d, 0)
    return g * sold + sv * surplus


r = {}
for j in (1, 2, 3):
    r[j] = []
    for x in range(0, 4):
        tot = sum(pd[j][k] * rev(x, k + 1) for k in range(3))
        r[j].append(tot)
chk("r1", [round(z, 6) for z in r[1]], [0.0, 2.0, 3.1, 4.2])
chk("r2", [round(z, 6) for z in r[2]], [0.0, 2.0, 3.25, 4.35])
chk("r3", [round(z, 6) for z in r[3]], [0.0, 2.0, 3.4, 4.35])

fm = {}
MAXY = {1: 6, 2: 6, 3: 3, 4: 3}
fm[4] = {y: (0.0, 0) for y in range(0, 7)}
for j in range(3, 0, -1):
    fm[j] = {}
    for y in range(0, MAXY[j] + 1):
        best = None
        lo = max(0, y - MAXY[j + 1])
        hi = min(3, y)
        for x in range(lo, hi + 1):
            val = r[j][x] + fm[j + 1][y - x][0]
            if best is None or val > best[0] + 1e-12:
                best = (val, x)
        fm[j][y] = best

chk("milk stage3 f*(0)", round(fm[3][0][0], 6), 0.0)
chk("milk stage3 f*(1)", round(fm[3][1][0], 6), 2.0)
chk("milk stage3 f*(2)", round(fm[3][2][0], 6), 3.4)
chk("milk stage3 f*(3)", round(fm[3][3][0], 6), 4.35)

s2 = {
    (0, 0): 0.00, (1, 0): 2.00, (1, 1): 2.00, (2, 0): 3.40, (2, 1): 4.00,
    (2, 2): 3.25, (3, 0): 4.35, (3, 1): 5.40, (3, 2): 5.25, (3, 3): 4.35,
    (4, 1): 6.35, (4, 2): 6.65, (4, 3): 6.35, (5, 2): 7.60, (5, 3): 7.75,
    (6, 3): 8.70,
}
for (y, x), want in s2.items():
    chk(f"milk stage2 y={y} x={x}", round(r[2][x] + fm[3][y - x][0], 6), want)
chk("milk stage2 f*(2)", round(fm[2][2][0], 6), 4.0)
chk("milk stage2 x*(2)", fm[2][2][1], 1)
chk("milk stage2 f*(3)", round(fm[2][3][0], 6), 5.4)
chk("milk stage2 x*(3)", fm[2][3][1], 1)
chk("milk stage2 f*(4)", round(fm[2][4][0], 6), 6.65)
chk("milk stage2 x*(4)", fm[2][4][1], 2)
chk("milk stage2 f*(5)", round(fm[2][5][0], 6), 7.75)
chk("milk stage2 x*(5)", fm[2][5][1], 3)
chk("milk stage2 f*(6)", round(fm[2][6][0], 6), 8.7)
chk("milk stage2 x*(6)", fm[2][6][1], 3)

chk("milk stage1 x=0", round(r[1][0] + fm[2][6][0], 6), 8.7)
chk("milk stage1 x=1", round(r[1][1] + fm[2][5][0], 6), 9.75)
chk("milk stage1 x=2", round(r[1][2] + fm[2][4][0], 6), 9.75)
chk("milk stage1 x=3", round(r[1][3] + fm[2][3][0], 6), 9.6)
chk("milk stage1 f*(6)", round(fm[1][6][0], 6), 9.75)

print()
print("=" * 68)
print("3. Markov — weather chain")
print("=" * 68)
P = np.array([[0.8, 0.2], [0.6, 0.4]])
chk("P2", np.round(P @ P, 10).tolist(), [[0.76, 0.24], [0.72, 0.28]])
chk("P3", np.round(matpow(P, 3), 3).tolist(), [[0.752, 0.248], [0.744, 0.256]])
chk("P4", np.round(matpow(P, 4), 3).tolist(), [[0.750, 0.250], [0.749, 0.251]])
chk("P5", np.round(matpow(P, 5), 3).tolist(), [[0.750, 0.250], [0.750, 0.250]])
# steady state
pi = steady(P)
chk("pi", np.round(pi, 10).tolist(), [0.75, 0.25])
chk("pi@P", np.round(pi @ P, 10).tolist(), [0.75, 0.25])
# recurrence
chk("mu_00", round(1 / pi[0], 6), 4 / 3)
chk("mu_11", round(1 / pi[1], 6), 4.0)
# mu_01 = 1 + 0.8*mu_01  (land on 0 again -> restart)
mu01 = 1 / (1 - 0.8)
# mu_10 = 1 + 0.4*mu_10
mu10 = 1 / (1 - 0.4)
# mu_11 = 1 + 0.6*mu_01  (0.6 -> state 0, 0.4 -> back to state 1 = arrived)
mu11 = 1 + 0.6 * mu01
chk("mu_01", round(mu01, 6), 5.0)
chk("mu_10", round(mu10, 6), 5 / 3)
chk("mu_11", round(mu11, 6), 4.0)
chk("mu_00 = 1 + 0.2*mu_10", round(1 + 0.2 * mu10, 6), 4 / 3)

print()
print("=" * 68)
print("4. Markov — absorbing credit evaluation chain (Ex 5.29)")
print("=" * 68)
N = np.array([[0.2, 0.1], [0.1, 0.2]])
A = np.array([[0.7, 0.0], [0.5, 0.2]])
Ninv = np.linalg.inv(np.eye(2) - N)
chk("(I-N)^-1", np.round(Ninv, 10).tolist(),
    [[80 / 63, 10 / 63], [10 / 63, 80 / 63]])
chk("time to absorption", np.round(Ninv @ np.ones(2), 10).tolist(),
    [10 / 7, 10 / 7])
chk("absorption probs", np.round(Ninv @ A, 10).tolist(),
    [[61 / 63, 2 / 63], [47 / 63, 16 / 63]])

print()
print("=" * 68)
print("5. MDP Example 5.31 — gardener, n = 3")
print("=" * 68)
P1 = np.array([[0.2, 0.5, 0.3], [0, 0.5, 0.5], [0, 0, 1.0]])
P2 = np.array([[0.30, 0.60, 0.10], [0.10, 0.60, 0.30], [0.05, 0.40, 0.55]])
R1 = np.array([[7, 6, 3], [0, 5, 1], [0, 0, -1]], dtype=float)
R2 = np.array([[6, 5, -1], [7, 4, 0], [6, 3, -2]], dtype=float)


def one_step_rev(P, R):
    return np.array([sum(P[i, j] * R[i, j] for j in range(3)) for i in range(3)])


v1 = one_step_rev(P1, R1)
v2 = one_step_rev(P2, R2)
chk("v1", np.round(v1, 6).tolist(), [5.3, 3.0, -1.0])
chk("v2", np.round(v2, 6).tolist(), [4.7, 3.1, 0.4])

fstar = {4: np.zeros(3)}
kstar = {}
for t in (3, 2, 1):
    fs = []
    ks = []
    for i in range(3):
        f1 = v1[i] + P1[i] @ fstar[t + 1]
        f2 = v2[i] + P2[i] @ fstar[t + 1]
        if f1 >= f2:
            fs.append(f1)
            ks.append(1)
        else:
            fs.append(f2)
            ks.append(2)
    fstar[t] = np.array(fs)
    kstar[t] = ks
chk("stage3 f*", np.round(fstar[3], 6).tolist(), [5.3, 3.1, 0.4])
chk("stage3 k*", kstar[3], [1, 2, 2])
chk("stage2 f*", np.round(fstar[2], 6).tolist(), [8.19, 5.61, 2.125])
chk("stage2 k*", kstar[2], [2, 2, 2])
chk("stage1 f*", np.round(fstar[1], 6).tolist(), [10.7355, 7.9225, 4.22225])
chk("stage1 k*", kstar[1], [2, 2, 2])
# individual cells
chk("stage2 f(0,1)", round(v1[0] + P1[0] @ fstar[3], 6), 8.03)
chk("stage2 f(0,2)", round(v2[0] + P2[0] @ fstar[3], 6), 8.19)
chk("stage2 f(1,1)", round(v1[1] + P1[1] @ fstar[3], 6), 4.75)
chk("stage2 f(1,2)", round(v2[1] + P2[1] @ fstar[3], 6), 5.61)
chk("stage2 f(2,1)", round(v1[2] + P1[2] @ fstar[3], 6), -0.6)
chk("stage2 f(2,2)", round(v2[2] + P2[2] @ fstar[3], 6), 2.125)
chk("stage1 f(0,1)", round(v1[0] + P1[0] @ fstar[2], 6), 10.3805)
chk("stage1 f(0,2)", round(v2[0] + P2[0] @ fstar[2], 6), 10.7355)
chk("stage1 f(1,1)", round(v1[1] + P1[1] @ fstar[2], 6), 6.8675)
chk("stage1 f(1,2)", round(v2[1] + P2[1] @ fstar[2], 6), 7.9225)
chk("stage1 f(2,1)", round(v1[2] + P1[2] @ fstar[2], 6), 1.125)
chk("stage1 f(2,2)", round(v2[2] + P2[2] @ fstar[2], 6), 4.22225)

print()
print("=" * 68)
print("6. MDP Example 5.32 — 8 stationary policies")
print("=" * 68)
pol = {
    1: (P1, R1),
    2: (P2, R2),
    3: (np.array([[0.30, 0.60, 0.10], [0, 0.5, 0.5], [0, 0, 1.0]]),
        np.array([[6, 5, -1], [0, 5, 1], [0, 0, -1]], dtype=float)),
    4: (np.array([[0.20, 0.50, 0.30], [0.10, 0.60, 0.30], [0, 0, 1.0]]),
        np.array([[7, 6, 3], [7, 4, 0], [0, 0, -1]], dtype=float)),
    5: (np.array([[0.20, 0.50, 0.30], [0, 0.5, 0.5], [0.05, 0.40, 0.55]]),
        np.array([[7, 6, 3], [0, 5, 1], [6, 3, -2]], dtype=float)),
    6: (np.array([[0.30, 0.60, 0.10], [0.10, 0.60, 0.30], [0, 0, 1.0]]),
        np.array([[6, 5, -1], [7, 4, 0], [0, 0, -1]], dtype=float)),
    7: (np.array([[0.30, 0.60, 0.10], [0, 0.5, 0.5], [0.05, 0.40, 0.55]]),
        np.array([[6, 5, -1], [0, 5, 1], [6, 3, -2]], dtype=float)),
    8: (np.array([[0.20, 0.50, 0.30], [0.10, 0.60, 0.30], [0.05, 0.40, 0.55]]),
        np.array([[7, 6, 3], [7, 4, 0], [6, 3, -2]], dtype=float)),
}
want_v = {
    1: [5.3, 3.0, -1.0], 2: [4.7, 3.1, 0.4], 3: [4.7, 3.0, -1.0],
    4: [5.3, 3.1, -1.0], 5: [5.3, 3.0, 0.4], 6: [4.7, 3.1, -1.0],
    7: [4.7, 3.0, 0.4], 8: [5.3, 3.1, 0.4],
}
want_E = {1: -1, 2: 1331 / 590, 3: -1, 4: -1, 5: 531 / 308,
          6: -1, 7: 475 / 274, 8: 997 / 450}
want_pi = {2: [6 / 59, 31 / 59, 22 / 59], 5: [5 / 154, 69 / 154, 80 / 154],
           7: [5 / 137, 62 / 137, 70 / 137], 8: [12 / 135, 69 / 135, 54 / 135]}
for s, (Ps, Rs) in pol.items():
    vs = one_step_rev(Ps, Rs)
    chk(f"policy {s} v", np.round(vs, 6).tolist(), want_v[s])
    # stationary distribution
    try:
        pis = steady(Ps)
    except np.linalg.LinAlgError:
        pis = None
    if s in want_pi:
        chk(f"policy {s} pi", np.round(pis, 8).tolist(), want_pi[s])
    if pis is not None:
        E = float(pis @ vs)
        chk(f"policy {s} E", round(E, 6), round(want_E[s], 6))
    else:
        # reducible: use limiting power
        Mp = np.linalg.matrix_power(Ps, 300)
        pis = Mp[0]
        E = float(pis @ vs)
        chk(f"policy {s} E (limit)", round(E, 6), round(want_E[s], 6))

print()
print("=" * 68)
print(f"RESULT: {len(OK)} ok, {len(BAD)} bad")
if BAD:
    for b in BAD:
        print("  FAILED:", b)
    raise SystemExit(1)
print("ALL NUMBERS VERIFIED")
