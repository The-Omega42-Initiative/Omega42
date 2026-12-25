#!/usr/bin/env python3
"""CB-847: recompute ChatGPT OmegaVORTEX VIII (P0108 v1.13 §6.12, e54ae631): three worlds with the symmetric pair potentials
V = sum_{i<j} (q_i - q_j)^4/4 and sum (q_i - q_j)^8/8. Kick p_i += -dV/dq_i applied after the native step (positions q_i = b_i).
Reported censuses: quartic m3 {1:1, 8:10, 24:27}, m9 {1:1, 8:91, 24:2430, 72:6561}; octic m9 {1:1, 8:820, 24:2187, 72:6561}; uncoupled m3 {1:1, 8:91}.
Convention: p_i += +dV/dq_i (ChatGPT's sign); with p_i += -dV/dq_i the octic census changes (attraction and repulsion differ), the quartic does not.
Also the base-depth theorem: at m = 3 every period divides 24 for symmetric translation-invariant pair forces (checked for these two)."""
import itertools, sys, numpy as np, sympy as sp
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
q = sp.symbols('q1 q2 q3')
def forces(deg, sign=1):
    V = sum((q[i] - q[j]) ** deg / deg for i in range(3) for j in range(i + 1, 3))
    return [sp.lambdify(q, sp.expand(sign * sp.diff(V, qi)), 'numpy') for qi in q]
def census(fs, m):
    st = np.array(list(itertools.product(range(m), repeat=6)), dtype=np.int64)
    a = [st[:, 0], st[:, 2], st[:, 4]]; b = [st[:, 1], st[:, 3], st[:, 5]]
    if fs is None: f = [0 * b[0]] * 3
    else: f = [np.asarray(fi(b[0], b[1], b[2]), dtype=np.int64) % m if np.ndim(fi(b[0], b[1], b[2])) else np.full(len(st), int(fi(0, 0, 0)) % m) for fi in fs]
    img = np.zeros(len(st), dtype=np.int64)
    for i in range(3): img = img * m + b[i]; img = img * m + (a[i] + b[i] + f[i]) % m
    assert len(np.unique(img)) == len(st)
    seen = np.zeros(len(st), bool); cen = Counter()
    for s0 in range(len(st)):
        if seen[s0]: continue
        x, l = s0, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        cen[l] += 1
    return dict(sorted(cen.items()))
f4, f8 = forces(4), forces(8)
c = {('4', 3): census(f4, 3), ('4', 9): census(f4, 9), ('8', 9): census(f8, 9), ('0', 3): census(None, 3)}
ok = c[('4', 3)] == {1: 1, 8: 10, 24: 27} and c[('4', 9)] == {1: 1, 8: 91, 24: 2430, 72: 6561} and c[('8', 9)] == {1: 1, 8: 820, 24: 2187, 72: 6561} and c[('0', 3)] == {1: 1, 8: 91}
check('VIII-1 three-world symmetric quartic and octic pair-potential censuses as reported', ok, c)
c_neg8 = census(forces(8, -1), 9); c_neg4 = census(forces(4, -1), 9)
check('VIII-1b sign of the potential: quartic census unchanged under V -> -V; octic census changes to %s' % c_neg8, c_neg4 == c[('4', 9)] and c_neg8 != c[('8', 9)])
check('VIII-2 at m = 3 every period of the symmetric quartic and octic forces divides 24; no prime other than 2, 3 at m = 9', all(24 % L == 0 for L in c[('4', 3)]) and all(all(p in (2, 3) for p in sp.factorint(L)) for k in (('4', 9), ('8', 9)) for L in c[k]))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
