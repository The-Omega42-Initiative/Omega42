#!/usr/bin/env python3
"""CB-842: recompute ChatGPT OmegaVORTEX II (P0108 v1.3 §11.4b, f611587a)."""
import numpy as np, itertools, sys, math, sympy as sp
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
m = 9
A = np.array([[0, 1], [1, 1]]); D = 2 * np.eye(2, dtype=int)
def mp(Mx, n):
    R = np.eye(2, dtype=int)
    for _ in range(n % 24): R = (R @ Mx) % m
    return R
Ainv4 = mp(A, 24 - 4)
C = (D @ Ainv4) % m
C3 = (C @ C @ C) % m
inA = any((mp(A, j) == C).all() for j in range(24))
x0 = np.array([1, 0]); states = {}
for j in range(24):
    for r in range(3):
        v = tuple((mp(A, j) @ np.linalg.matrix_power(C, r) @ x0) % m); states.setdefault(v, []).append((j, r))
prim = [(a, b) for a in range(m) for b in range(m) if a % 3 or b % 3]
uniq = len(states) == 72 and all(len(v) == 1 for v in states.values()) and set(states) == set(prim)
act = all(states[tuple((D @ np.array(v)) % m)][0] == (((states[v][0][0] + 4) % 24), (states[v][0][1] + 1) % 3) for v in states)
check('II-1 C = D A^-4 has C^3 = I, C not in <A>; primitive states are uniquely A^j C^r x0; D acts as (j, r) -> (j + 4, r + 1)', (C3 == np.eye(2, dtype=int)).all() and not inA and uniq and act)
q = 24; out = {'zero': 0, 'tie': 0, 'neg': 0, 'pos': 0}; npos = 0
def wind(ph):
    s_ = 0
    for i in range(4):
        dd = (ph[(i + 1) % 4] - ph[i]) % q
        if 2 * dd == q: return None
        if dd > q // 2: dd -= q
        s_ += dd
    return s_ // q
for a, b, c in itertools.product(range(q), repeat=3):
    ph = [0, a, b, c]
    if wind(ph) != 1: continue
    npos += 1; w2 = wind([2 * v % q for v in ph])
    out['tie' if w2 is None else {0: 'zero', -1: 'neg', 1: 'pos'}.get(w2, 'other')] += 1
check('II-2 literal doubling control, q = 24: of 1771 positive windings, 790 become zero, 521 ties, 420 negative, 40 positive', npos == 1771 and out == {'zero': 790, 'tie': 521, 'neg': 420, 'pos': 40}, out)
t = sp.Symbol('t'); mpol = sp.minimal_polynomial(2 * sp.cos(2 * sp.pi / 9), t)
roots = [2 * math.cos(2 * math.pi * a / 9) for a in (1, 2, 4)]
check('II-3 t = 2cos(2 pi/9) has minimal polynomial t^3 - 3t + 1; conjugates a = 1, 2, 4: sum 0, pairwise sum -3, product -1', sp.expand(mpol - (t ** 3 - 3 * t + 1)) == 0 and abs(sum(roots)) < 1e-12 and abs(roots[0] * roots[1] + roots[0] * roots[2] + roots[1] * roots[2] + 3) < 1e-12 and abs(roots[0] * roots[1] * roots[2] + 1) < 1e-12)
Lt = np.array([[2, -1, -1], [-1, 2, -1], [-1, -1, 2]])
check('II-4 triangle Laplacian eigenvalues 0, 3, 3 (collective rotor modes gap sqrt(3K/I))', np.allclose(sorted(np.linalg.eigvalsh(Lt)), [0, 3, 3]))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
