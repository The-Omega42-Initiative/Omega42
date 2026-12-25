"""CB-881: recompute ChatGPT ΩENERGY I (5cd4399b) and extend D2 (what can be matter).
Chain of worlds j with state (a_j, b_j); step a_j' = b_j, b_j' = a_j + b_j + h_j, with oriented third-law edges
(j, j+1): site j gets +e_j (b_j - b_(j+1))^r, site j+1 gets -e_j (b_j - b_(j+1))^r, every e_j != 0, even r.
M1 (D1) the origin is hyperbolic and has a stable manifold: illustrated by backward orbits of points on the
   stable line, which F carries back toward 0 (r = 4); so no continuous invariant has a strict local minimum there.
M2 (D2) exterior lemma: if site R+1 is zero at t and t+1 and site R+2 is zero at t, then e_R b_R(t)^r = 0.
M3 (D, extension, erosion lemma) if sites j-1 and j are zero at all times from t0 on, then site j+1 is zero
   from t0 + 1 on (b_(j+1)(t) = 0 for t >= t0 by M2 mirrored, a_(j+1)(t) = b_(j+1)(t-1)). In an integral domain
   (real or Z_3), a permanently empty half-line therefore invades at one site per step.
   Consequence: a compactly supported excitation whose left edge never retreats has its left edge advance at
   least one site per step, while locality lets the right edge advance at most one: it can only travel at the
   maximal speed with non-increasing width. Compact matter at rest is impossible (ChatGPT D2 is the case of a
   fixed edge), and a compact excitation that never moves backward is light-like.
M4 (X) generic compact initial data (width 3, exact integers) spread by exactly one site on each side per step.
M5 (X) the width-2 data that satisfy the one-step light-like conditions (r = 4, e = 1: b = -1) move one site and
   then spread: no rigid light-like pulse of width 2 there.
M6 (D, ChatGPT negative control) mod 3^k, states divisible by 3^ceil(k/r) have every kick zero, so each world runs
   the native law alone and the support stays put (k = 2..5, r = 4, 6): finite-depth localized states exist but do
   not interact.
"""
import math, random
import numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
phi = (1 + 5 ** .5) / 2
def F(u, v, r=4): return v, u + v - v ** r
def Finv(u, v, r=4): return v - u + u ** r, u
vs = np.array([1.0, -1 / phi]); ok = True
for d in (1e-3, 1e-5):
    x = d * vs; pts = [tuple(x)]
    for _ in range(8): x = np.array(Finv(*x)); pts.append(tuple(x))
    u, v = pts[-1]; start = math.hypot(u, v)
    for _ in range(8): u, v = F(u, v)
    ok &= abs(u - pts[0][0]) < 1e-9 * start and abs(v - pts[0][1]) < 1e-9 * start and start > 10 * d
check('M1 backward orbits along the stable line are carried back toward 0 by F (r = 4)', ok)
a0, b0, aR, bR, e, r = sp.symbols('a0 b0 aR bR e r')
# site R+1 zero at t and t+1, site R+2 zero at t: b_(R+1)(t+1) = 0 + 0 - e (bR - 0)^r + e (0 - 0)^r
rhs = -e * bR ** 4
ok = sp.solve(sp.Eq(rhs, 0), bR) == [0]
check('M2 exterior lemma: b_(R+1)(t+1) = -e b_R(t)^r, so b_R(t) = 0 (r = 4, e != 0)', ok)
# erosion: sites j-1, j zero for t >= t0; b_j(t+1) = a_j + b_j - e_(j-1) (b_(j-1) - b_j)^r + e_j (b_j - b_(j+1))^r = e_j b_(j+1)^r
bj1, ej = sp.symbols('bj1 ej')
ok = sp.solve(sp.Eq(ej * bj1 ** 4, 0), bj1) == [0] and sp.solve(sp.Eq(ej * bj1 ** 6, 0), bj1) == [0]
check('M3 erosion lemma: b_j(t+1) = e_j b_(j+1)(t)^r forces b_(j+1)(t) = 0 (r = 4, 6)', ok)
def step(a, b, e=1, r=4):
    n = len(b); h = [0] * n
    for j in range(n - 1):
        f = e * (b[j] - b[j + 1]) ** r; h[j] += f; h[j + 1] -= f
    return list(b), [a[j] + b[j] + h[j] for j in range(n)]
def support(a, b): return [j for j in range(len(b)) if a[j] != 0 or b[j] != 0]
rng = np.random.default_rng(879); ok = True
for trial in range(10):
    N = 41; a = [0] * N; b = [0] * N
    for j in (19, 20, 21): a[j] = int(rng.integers(-3, 4)) or 1; b[j] = int(rng.integers(-3, 4)) or 1
    for t in range(4):
        s = support(a, b); ok &= s[0] == 19 - t and s[-1] == 21 + t; a, b = step(a, b)
check('M4 generic compact integer data spread one site per side per step (10 trials, 4 steps, exact)', ok)
N = 30; a = [0] * N; b = [0] * N; a[5] = -1; a[6] = -1; b[6] = -1; sups = []
for t in range(3): sups.append(support(a, b)); a, b = step(a, b)
ok = sups[0] == [5, 6] and sups[1] == [6, 7] and len(sups[2]) > 2
check('M5 the width-2 light-like candidate moves once and then spreads', ok, str(sups))
ok = True
for k in (2, 3, 4, 5):
    m = 3 ** k
    for r in (4, 6):
        g = 3 ** math.ceil(k / r); R = random.Random(k * 10 + r)
        for _ in range(200):
            n = 6; A_ = [g * R.randrange(m) % m for _ in range(n)]; B_ = [g * R.randrange(m) % m for _ in range(n)]
            h = [0] * n
            for j in range(n - 1):
                f = pow((B_[j] - B_[j + 1]) % m, r, m); h[j] += f; h[j + 1] -= f
            ok &= all(x % m == 0 for x in h)
check('M6 mod 3^k, states divisible by 3^ceil(k/r) feel no kick (k = 2..5, r = 4, 6)', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
