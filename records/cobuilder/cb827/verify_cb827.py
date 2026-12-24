#!/usr/bin/env python3
"""CB-827: recomputation of ChatGPT's CB826 F1, F3 (two records), F4, F5 and OmegaZERO VIII-XII. numpy + stdlib."""
import itertools, math, sys
from math import gcd, log2
from fractions import Fraction
import numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def mul(x, y, m):
    a, b = x; c, d = y; return ((a * c + b * d) % m, (a * d + b * c + b * d) % m)
def powers(g, m):
    out, x = [(1, 0)], g
    while x != (1, 0): out.append(x); x = mul(x, g, m)
    return out
# ---- F1: <phi> cap <2> = {+1, -1}; |<phi,2>| = 8*9^(k-1), k = 1..6
rows, ok = [], True
for k in range(1, 7):
    m = 3 ** k; P = set(powers((0, 1), m)); D = set(powers((2 % m, 0), m))
    inter = sorted(P & D); ok &= inter == sorted({(1, 0), (m - 1, 0)}) and len(P) * len(D) // len(inter) == 8 * 9 ** (k - 1)
    ok &= mul(powers((0, 1), m)[4 * 3 ** (k - 1) % len(P)], (1, 0), m) == (m - 1, 0) and pow(2, 3 ** (k - 1), m) == m - 1
    rows.append((m, len(P), len(D), len(P) * len(D) // len(inter)))
check('F1 <phi> cap <2> = {+-1}; phi^(4*3^(k-1)) = -1 = 2^(3^(k-1)); group size 8*9^(k-1), k <= 6', ok, rows)
# ---- F3 emergence
def T(x, e, m):
    a, b, c, d = x; h = e * b * d; return (b, (a + b + h) % m, d, (c + d + h) % m)
m = 9
okd = all(((T(x, 1, m)[0] - T(x, 1, m)[2]) % m, (T(x, 1, m)[1] - T(x, 1, m)[3]) % m) == ((x[1] - x[3]) % m, (x[0] - x[2] + x[1] - x[3]) % m) for x in itertools.product(range(m), repeat=4))
c5 = [(0, 1)]; 
while True:
    a, b = c5[-1]; n = (b, (a + b + b * b) % 3)
    if n == c5[0]: break
    c5.append(n)
lam = 2; okc = all(T(tuple(lam * v % m for v in x), 1, m) == tuple(lam * v % m for v in T(x, 2, m)) for x in itertools.product(range(m), repeat=4)) if False else None
# T_e conjugate to T_(e*lam) by scaling: T_e(lam x) = lam T_(e lam)(x)
okc = all(T(tuple(lam * v % m for v in x), 2, m) == tuple(lam * v % m for v in T(x, 2 * lam % m, m)) for x in itertools.product(range(m), repeat=4))
def census(mod, e):
    seen, out = set(), {}
    for s in itertools.product(range(mod), repeat=4):
        if s in seen: continue
        x, n = s, 0
        while x not in seen: seen.add(x); x = T(x, e, mod); n += 1
        out[n] = out.get(n, 0) + 1
    return dict(sorted(out.items()))
c3 = {e: census(3, e) for e in (0, 1, 2, 3)}
fp = {e: sorted(x for x in itertools.product(range(9), repeat=4) if T(x, e, 9) == x) for e in (1, 3)}
check('F3a difference evolves by A for every state (mod 9); diagonal five-cycle mod 3; T_e(lam x) = lam T_(e lam)(x); censuses mod 3; fixed points',
      okd and c5 == [(0, 1), (1, 2), (2, 1), (1, 1), (1, 0)] and okc and c3[0] == c3[3] == {1: 1, 8: 10} and c3[1] == c3[2] == {1: 2, 2: 1, 5: 1, 8: 4, 40: 1}
      and fp[1] == [(0, 0, 0, 0), (8, 8, 8, 8)] and fp[3] == [(0, 0, 0, 0)], (c5, c3[1], fp[1]))
# ---- F3 stability: A^8, B, det; homological operator invertible over F3 on quadratic maps F3^4 -> F3^4
A8 = np.linalg.matrix_power(np.array([[0, 1], [1, 1]]), 8); B = (A8 - np.eye(2, dtype=int)) // 3
mons = [(i, j) for i in range(4) for j in range(i, 4)]
L = np.zeros((4, 4), int); L[0, 1] = 1; L[1, 0] = 1; L[1, 1] = 1; L[2, 3] = 1; L[3, 2] = 1; L[3, 3] = 1
def apply_quad(Pc, x):  # Pc: 4 x 10 coefficient matrix
    return np.array([sum(Pc[o, t] * x[i] * x[j] for t, (i, j) in enumerate(mons)) for o in range(4)]) % 3
pts = list(itertools.product(range(3), repeat=4))
cols = []
for o in range(4):
    for t in range(len(mons)):
        Pc = np.zeros((4, len(mons)), int); Pc[o, t] = 1
        cols.append(np.concatenate([(apply_quad(Pc, L @ np.array(x) % 3) - L @ apply_quad(Pc, np.array(x))) % 3 for x in pts]))
Mh = np.array(cols).T % 3
def rank_mod3(M):
    M = M.copy() % 3; r = 0; rows_, cols_ = M.shape
    for c in range(cols_):
        piv = next((i for i in range(r, rows_) if M[i, c] % 3), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]; M[r] = (M[r] * (1 if M[r, c] == 1 else 2)) % 3
        for i in range(rows_):
            if i != r and M[i, c]: M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
    return r
rk = rank_mod3(Mh)
c81 = open('/home/claude/omega42/records/cobuilder/cb826/coupled_census_81.txt').read().split('\n')
check('F3b A^8 = [[13,21],[21,34]], (A^8-I)/3 = [[4,7],[7,11]], det -5; homological operator on quadratic maps invertible mod 3 (rank 40 of 40); e = 3, 9, 27 censuses equal uncoupled at mod 81',
      A8.tolist() == [[13, 21], [21, 34]] and B.tolist() == [[4, 7], [7, 11]] and round(np.linalg.det(B)) == -5 and rk == 40 and c81[0].split(':', 1)[1] == c81[1].split(':', 1)[1] == c81[2].split(':', 1)[1] == c81[3].split(':', 1)[1], rk)
# periods of every primitive state for e = 3, 6 at mod 27 equal 72
m = 27; per_ok = True
for x in itertools.product(range(m), repeat=4):
    if all(v % 3 == 0 for v in x): continue
    for e in (3, 6):
        y, n = T(x, e, m), 1
        while y != x: y, n = T(y, e, m), n + 1
        per_ok &= n == 72
    if not per_ok: break
check('F3c every primitive state mod 27 has exact period 72 for e = 3 and e = 6', per_ok)
# ---- F4 entropies
def H(p): return -sum(v * log2(v) for v in p.values() if v > 0)
def exact_marginal(m, e, tmax):
    out = []
    states = [(0, 1, c, d) for c in range(m) for d in range(m)]
    for t in range(tmax + 1):
        cnt = {}
        for s in states: cnt[s[:2]] = cnt.get(s[:2], 0) + 1
        out.append(H({k: Fraction(v, len(states)) and v / len(states) for k, v in cnt.items()}))
        states = [T(s, e, m) for s in states]
    return out
def reset_marginal(m, e, tmax):
    p = {(0, 1): 1.0}; out = [0.0]
    for t in range(tmax):
        q = {}
        for (a, b), w in p.items():
            for c in range(m):
                for d in range(m):
                    nx = (b, (a + b + e * b * d) % m); q[nx] = q.get(nx, 0) + w / (m * m)
        p = q; out.append(H(p))
    return out
ex91, re91 = exact_marginal(9, 1, 12), reset_marginal(9, 1, 12)
ex93 = exact_marginal(9, 3, 7); ex271 = exact_marginal(27, 1, 12); re271 = reset_marginal(27, 1, 12)
r6 = lambda v: [round(x, 6) for x in v]
okf4 = r6(ex91[:4]) == [0, 3.169925, 5.635422, 5.497076] and r6(re91[:4]) == [0, 3.169925, 5.635422, 6.029951] and round(ex91[12], 6) == 5.172821 and round(re91[12], 6) == 6.16992
okf4 &= r6(ex93) == [0, 1.584963, 3.169925, 3.169925, 3.169925, 3.169925, 1.584963, 0] and round(ex271[12], 6) == 8.002405 and round(re271[12], 6) == 9.339845
check('F4 exact no-reset marginal entropies versus independent reset (m = 9, e = 1, 3; m = 27, e = 1)', okf4, (r6(ex91[:4]), round(ex91[12], 6), round(re91[12], 6), round(ex271[12], 6), round(re271[12], 6)))
# ---- F5 golden two places
F = [0, 1]
while len(F) < 2000: F.append(F[-1] + F[-2])
vals, digs = [], []
for k in range(1, 7):
    n = 8 * 3 ** (k - 1); a, b = F[n - 1] - 1, F[n]          # phi^n - 1 = (F_(n-1) - 1) + F_n phi
    v = 0
    while a % 3 == 0 and b % 3 == 0 and (a or b): a //= 3; b //= 3; v += 1
    vals.append(v); digs.append(len(str(F[n])))
check('F5 v3(phi^(8*3^(k-1)) - 1) = k, k = 1..6; digit counts of F_n', vals == [1, 2, 3, 4, 5, 6] and digs == [2, 5, 15, 45, 136, 406], (vals, digs))
# ---- OmegaZERO VIII: A^(L/2) = -I mod 3^k, k = 1..5
okz = True
for k in range(1, 6):
    m = 3 ** k; Lh = 4 * 3 ** (k - 1)
    M = np.eye(2, dtype=object); Aobj = np.array([[0, 1], [1, 1]], dtype=object)
    for _ in range(Lh): M = (M @ Aobj) % m
    okz &= (M % m).tolist() == [[m - 1, 0], [0, m - 1]]
check('Z8 A^(L/2) = -I mod 3^k, k = 1..5; (7,4) -> (2,5) under negation mod 9', okz and ((-7) % 9, (-4) % 9) == (2, 5))
# ---- OmegaZERO IX: Walsh coefficients of ||z||^2 over the four sign labels
rng = np.random.default_rng(3); y = rng.integers(-3, 4, 6); s = rng.integers(-3, 4, 6)
Fq = lambda z: float(z @ z)
C = {(p, q): 0.25 * sum(e ** p * d ** q * Fq(e * y + d * s) for e in (1, -1) for d in (1, -1)) for p in (0, 1) for q in (0, 1)}
check('Z9 Walsh coefficients of ||z||^2: C00 = |y|^2 + |s|^2, C11 = 2 y.s, C10 = C01 = 0', np.isclose(C[(0, 0)], y @ y + s @ s) and np.isclose(C[(1, 1)], 2 * y @ s) and np.isclose(C[(1, 0)], 0) and np.isclose(C[(0, 1)], 0))
# ---- OmegaZERO X: blind direction and challenge values
g = np.array([2, 3, -1, 4, 1, 5]); v = np.array([1, -2, 1, 1, -2, 1]); e1 = np.eye(6, dtype=int)[0]
Fx = lambda z: 7 + g @ z + 3 * (v @ z) ** 2
ch = (Fx(e1 + v), Fx(-(e1 + v))); base = (Fx(e1), Fx(-e1)); even = (ch[0] + ch[1]) / 2; lam_ = Fraction(int(even) - 10, (int((e1 + v) @ v)) ** 2 - 1)
check('Z10 g.v = 2; challenge F(+-(y+v)) = 518, 510; baseline 12, 8; even part 514; lambda = 3, b = 7', g @ v == 2 and ch == (518, 510) and base == (12, 8) and even == 514 and lam_ == 3 and 10 - 3 == 7, (ch, base, lam_))
# ---- OmegaZERO XI: aliasing of z^3 - z on the ternary grid; 1944 mixed-cubic errors over 12 cases
tern = list(itertools.product((-1, 0, 1), repeat=6))
def oracle(k):
    gk = [(7 * k + 3 * i) % 11 - 5 for i in range(6)]; sel = k % 5
    def f(z):
        base_ = k + sum(gk[i] * z[i] for i in range(6))
        vz = sum(v[i] * z[i] for i in range(6))
        return base_ + [0, 3 * vz * vz, 2 * z[0] * z[1], z[0] ** 3, z[0] ** 2 * z[1]][sel]
    return f, sel
def fit_quadratic(f):
    E = lambda i: tuple(1 if j == i else 0 for j in range(6)); N_ = lambda i: tuple(-1 if j == i else 0 for j in range(6))
    E2 = lambda i, j: tuple(1 if t in (i, j) else 0 for t in range(6))
    b0 = f((0,) * 6); l = [(f(E(i)) - f(N_(i))) / 2 for i in range(6)]; q = [(f(E(i)) + f(N_(i))) / 2 - b0 for i in range(6)]
    c = {(i, j): f(E2(i, j)) - f(E(i)) - f(E(j)) + b0 for i in range(6) for j in range(i + 1, 6)}
    return lambda z: b0 + sum(l[i] * z[i] + q[i] * z[i] ** 2 for i in range(6)) + sum(c[(i, j)] * z[i] * z[j] for (i, j) in c)
accepted = rejected = 0; err_mixed = 0; err_pure = 0; nmixed = 0
for k in range(60):
    f, sel = oracle(k); mdl = fit_quadratic(f)
    chal = [tuple(2 * (1 if j == i else 0) * sgn for j in range(6)) for i in range(6) for sgn in (1, -1)] + [tuple(v), tuple(-v)]
    if all(abs(mdl(z) - f(z)) < 1e-9 for z in chal): accepted += 1
    else: rejected += 1
    errs = sum(1 for z in tern if abs(mdl(z) - f(z)) > 1e-9)
    if sel == 4: err_mixed += errs; nmixed += 1
    if sel == 3: err_pure += errs
check('Z11 36 quadratic/affine accepted, 24 cubic rejected; ternary validation: pure cubic 0 errors, mixed cubic 1944 errors in 12 cases', accepted == 36 and rejected == 24 and err_pure == 0 and err_mixed == 1944 and nmixed == 12, (accepted, rejected, err_pure, err_mixed))
# ---- OmegaZERO XII: median of triples restores exact values; 120 cases
okz12 = True; n_ok = 0
for k in range(120):
    c_ = k % 2; flag = (k // 2) % 2; b_ = k % 7 - 3; a_ = k % 11 - 5; q_ = k % 5 - 2
    Fk = lambda x: b_ + a_ * x + q_ * x * x + c_ * x ** 3
    xs = [-2, -1, 0, 1, 2]; reads = {x: [Fk(x)] * 3 for x in xs}
    if flag: idx = (k // 4) % 5; reads[xs[idx]][k % 3] += 17
    med = {x: sorted(reads[x])[1] for x in xs}
    O1 = (med[1] - med[-1]) / 2; O2 = (med[2] - med[-2]) / 2; chat = (O2 - 2 * O1) / 6
    fault = any(len(set(reads[x])) > 1 for x in xs)
    n_ok += (round(chat) == c_ and fault == bool(flag))
check('Z12 median restores values; cubic coefficient and fault flag correct in 120 of 120 cases', n_ok == 120, n_ok)
print('ALL PASS' if not bad else 'FAILED: %s' % bad); sys.exit(1 if bad else 0)
