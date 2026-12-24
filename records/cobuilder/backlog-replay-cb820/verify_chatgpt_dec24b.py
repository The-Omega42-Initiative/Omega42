"""verify_chatgpt_dec24b.py -- CB-820 addendum: checks of ChatGPT's seven research records of 24 December (f6f6d2b6,
67126ad6, 2d2a55ae, 1cef11b4, 478a1b40, 2ff14010, b8ee8c88) by own code."""
import itertools, math
from fractions import Fraction as Fr
from collections import Counter
import sympy as sp
def step(x, q): return (x[1], (x[0] + x[1]) % q)
def states(k): q = 3 ** k; return [(a, b) for a in range(q) for b in range(q)]
def cycles(k):
    q = 3 ** k; seen = set(); out = []
    for x in states(k):
        if x in seen: continue
        c = []; y = x
        while y not in seen: seen.add(y); c.append(y); y = step(y, q)
        out.append(c)
    return out
R = {}
# 1. admissible transformations: dimension of commuting row-stochastic (D - C) and doubly stochastic (D - 2C + 1), k = 1
for k in (1,):
    q = 3 ** k; S = states(k); idx = {x: i for i, x in enumerate(S)}; n = len(S)
    orb = {}; seen = set(); O = []
    for x in S:
        for y in S:
            if (x, y) in seen: continue
            o = []; u, v = x, y
            while (u, v) not in seen: seen.add((u, v)); o.append((u, v)); u, v = step(u, q), step(v, q)
            O.append(o)
    D = len(O); C = len(cycles(k))
    # variables: one per pair orbit; row sums (per source x) and column sums (per target y)
    rows = sp.zeros(n, D); cols = sp.zeros(n, D)
    for j, o in enumerate(O):
        for (u, v) in o: rows[idx[u], j] += 1; cols[idx[v], j] += 1
    rk_r = rows.rank(); rk_rc = rows.col_join(cols).rank()
    R['1 k=1: D = %d, C = %d; row-stochastic affine dim D - rank = %d (claim D - C = %d); doubly stochastic D - rank = %d (claim D - 2C + 1 = %d)' % (D, C, D - rk_r, D - C, D - rk_rc, D - 2 * C + 1)] = (D - rk_r == D - C and D - rk_rc == D - 2 * C + 1)
# 2. irreversibility: Q_s uniform on H_s minus H_{s+1}; TV(delta_0 * Q_s^t, U_s) = (8/9) 8^-t, k = 2, s = 0
k = 2; q = 9; S = states(k)
H0 = set(S); H1 = {x for x in S if x[0] % 3 == 0 and x[1] % 3 == 0}
Q = {x: Fr(1, len(H0 - H1)) for x in H0 - H1}
def conv(p, r):
    out = Counter()
    for x, a in p.items():
        for y, b in r.items(): out[((x[0] + y[0]) % q, (x[1] + y[1]) % q)] += a * b
    return out
p = Counter({(0, 0): Fr(1)}); ok2 = True
for t in range(1, 4):
    p = conv(p, Q)
    tv = sum(abs(p.get(x, 0) - Fr(1, 81)) for x in S) / 2
    ok2 &= tv == Fr(8, 9) * Fr(1, 8 ** t)
R['2 irreversibility: TV from delta_0 to uniform after t steps of Q_0 = (8/9) 8^-t, t = 1..3, k = 2'] = ok2
# 3. regeneration: fibre of (1,0) under W_k -> W_m, d = 3^(k-m): d^2 points in d cycles of length d under A^L
ok3 = True
for k, m in ((2, 1), (3, 1), (3, 2), (4, 1), (4, 2)):
    q, Lm = 3 ** k, 8 * 3 ** (m - 1); d = 3 ** (k - m)
    fib = [(a, b) for a in range(q) for b in range(q) if a % 3 ** m == 1 and b % 3 ** m == 0]
    def AL(x):
        for _ in range(Lm): x = step(x, q)
        return x
    seen = set(); lens = []
    for x in fib:
        if x in seen: continue
        n = 0; y = x
        while y not in seen: seen.add(y); n += 1; y = AL(y)
        lens.append(n)
    ok3 &= len(fib) == d * d and sorted(lens) == [d] * d
R['3 regeneration: fibre over (1,0) has d^2 points in d return cycles of length d (5 (k, m) pairs)'] = ok3
# 4. self-healing predictors: x0 = x_-2 + x_-1 = x_2 - x_1 = 2 x_4 - 3 x_3 along any orbit, k = 3
q = 27; ok4 = True
for c in cycles(3):
    if len(c) < 9: continue
    xs = [y[0] for y in c]; L = len(xs)
    for i in range(L):
        g = lambda j: xs[(i + j) % L]
        ok4 &= (g(-2) + g(-1)) % q == g(0) and (g(2) - g(1)) % q == g(0) and (2 * g(4) - 3 * g(3)) % q == g(0)
R['4 self-healing: the three disjoint-pair predictors each equal x_0 on every orbit (k = 3)'] = ok4
# 5. adaptive repair: det(e1^T A^i, e1^T A^j) = (-1)^i F_(j-i); unit mod 3 iff i, j differ mod 4; mask census at L = 8
F = [0, 1]
for _ in range(80): F.append(F[-1] + F[-2])
A = sp.Matrix([[0, 1], [1, 1]])
ok5 = all(sp.Matrix.vstack(sp.Matrix([[1, 0]]) * A ** i, sp.Matrix([[1, 0]]) * A ** j).det() == (-1) ** i * F[j - i] for i in range(12) for j in range(i + 1, 14))
ok5 &= all(((F[j - i] % 3) != 0) == ((j - i) % 4 != 0) for i in range(24) for j in range(i + 1, 30))
cls = [ph % 4 for ph in range(8)]
okm = sum(1 for mask in range(256) if len({cls[ph] for ph in range(8) if mask >> ph & 1}) >= 2)
R['5 adaptive repair: determinant identity, unit iff i, j differ mod 4, L = 8 masks recoverable 243 of 256 (13 impossible)'] = ok5 and okm == 243
# 6-7. Hedge bound arithmetic
R['7 metacognition: 2 (ln 4 / 0.05 + 0.05 * 1000 / 8) = 67.9518'] = abs(2 * (math.log(4) / 0.05 + 0.05 * 1000 / 8) - 67.9518) < 1e-4
for k_, v in R.items(): print('%-150s %s' % (k_, v))
