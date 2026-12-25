"""CB-903: recompute ChatGPT ΩUNIFICATION — selection and confinement (17a666a7).
V1 (D1) integer 2x2 matrices with entries in -3..3 preserving a^2 + b^2 are the 8 signed permutations; those of order exactly 4
   are J and -J.
V2 (D2) Cayley parameter: t = q / (1 + p) recovers t for 200 random rationals; t in 3 Z_(3) gives p = 1, q = 0 mod 3.
V3 (D3) the flip-flop walk with t = 3s on a long chain: from 50 random two-site states, the occupied interval keeps growing
   (no compact orbit), and with the tuned t = 3s(s - 1) a unit pulse stays on two sites.
"""
import itertools, random
from fractions import Fraction as Fr
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
E = lambda a, b: a * a + b * b
pres = [M for M in itertools.product(range(-3, 4), repeat=4) if all(E(M[0] * x + M[1] * y, M[2] * x + M[3] * y) == E(x, y) for x, y in ((1, 0), (0, 1), (1, 1)))]
def order(M):
    X = np.eye(2, dtype=int); Mm = np.array(M).reshape(2, 2)
    for n in range(1, 9):
        X = X @ Mm
        if (X == np.eye(2, dtype=int)).all(): return n
o4 = sorted(M for M in pres if order(M) == 4)
check('V1 E-preserving integer matrices: %d; order 4: %s' % (len(pres), o4), len(pres) == 8 and o4 == [(0, -1, 1, 0), (0, 1, -1, 0)])
rr = random.Random(17); ok = True
for _ in range(200):
    t = Fr(rr.randint(-50, 50), rr.randint(1, 50)); p = (1 - t * t) / (1 + t * t); q = 2 * t / (1 + t * t)
    if 1 + p != 0: ok &= q / (1 + p) == t
for _ in range(200):
    t = 3 * Fr(rr.randint(-20, 20), rr.choice([1, 2, 4, 5, 7, 8])); p = (1 - t * t) / (1 + t * t); q = 2 * t / (1 + t * t)
    ok &= (p.numerator - p.denominator) % 3 == 0 and q.numerator % 3 == 0 and p.denominator % 3 != 0
check('V2 Cayley parameter t = q/(1 + p); t in 3Z_(3) gives p = 1, q = 0 mod 3', ok)
J = lambda v: (-v[1], v[0])
def coin(x, y, tf):
    s = E(*x) + E(*y); t = tf(s); p = (1 - t * t) / (1 + t * t); q = 2 * t / (1 + t * t)
    return (p * x[0] + q * y[0], p * x[1] + q * y[1]), (-q * x[0] + p * y[0], -q * x[1] + p * y[1])
def step(st, tf):
    L = len(st); new = [[(0.0, 0.0), (0.0, 0.0)] for _ in range(L)]
    for j, (x, y) in enumerate(st):
        X, Y = coin(x, y, tf); X, Y = J(X), J(Y)
        if j + 1 < L: new[j + 1][1] = X       # flip-flop: right output arrives at j + 1 as its left-going channel
        if j - 1 >= 0: new[j - 1][0] = Y
    return [tuple(c) for c in new]
rng = np.random.default_rng(17); grow = 0
for _ in range(50):
    L = 120; st = [((0.0, 0.0), (0.0, 0.0)) for _ in range(L)]
    for j in (59, 60): st[j] = (tuple(rng.normal(size=2)), tuple(rng.normal(size=2)))
    for n in range(40): st = step(st, lambda s: 3 * s)
    occ = [j for j, (x, y) in enumerate(st) if max(map(abs, x + y)) > 0]
    grow += (max(occ) - min(occ)) >= 20
L = 20; st = [((0.0, 0.0), (0.0, 0.0)) for _ in range(L)]; st[10] = ((1.0, 0.0), (0.0, 0.0))
for n in range(40): st = step(st, lambda s: 3 * s * (s - 1))
occ = [j for j, (x, y) in enumerate(st) if max(map(abs, x + y)) > 1e-15]
check('V3 t = 3s: %d/50 random states spread over at least 20 sites in 40 steps; tuned t = 3s(s - 1): unit pulse occupies sites %s after 40 steps' % (grow, occ), grow == 50 and max(occ) - min(occ) <= 1)
print('ALL PASS' if all(res) else 'SOME FAIL')
