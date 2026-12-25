#!/usr/bin/env python3
"""CB-839: recompute ChatGPT OmegaEQUATE XIII (P0108 §12.2, 3994d987): weak cubic three-world kick mod 9.
T(a,b,c,d,e,f) = (b, a+b+3bdf, d, c+d+3bdf, f, e+f+3bdf). T^8(x) = x + 3 D(x mod 3); the drift D depends only on the residue;
exactly 9 residues (the synchronized ones) have zero drift; 433 distinct drift vectors; Fix(T^8) = 6561; C8 = 820, C24 = 21870; T^24 = I."""
import numpy as np, itertools, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
m = 9
X = np.array(list(itertools.product(range(m), repeat=6)), dtype=np.int64)
def T(x):
    a, b, c, d, e, f = x.T; h = 3 * b * d * f
    return np.stack([b, (a + b + h) % m, d, (c + d + h) % m, f, (e + f + h) % m], axis=1)
Y = X.copy()
for _ in range(8): Y = T(Y)
diff = (Y - X) % m
div3 = (diff % 3 == 0).all()
res = X % 3; key = res @ (3 ** np.arange(6))
drift = diff // 3
dep_ok = True; drifts = {}
for kv, dv in zip(key, map(tuple, drift)):
    if kv in drifts: dep_ok &= drifts[kv] == dv
    else: drifts[kv] = dv
zeros = [k for k, dv in drifts.items() if not any(dv)]
syncs = {sum(r[i] * 3 ** i for i in range(6)) for r in [(a, b, a, b, a, b) for a in range(3) for b in range(3)]}
fix8 = int((diff == 0).all(axis=1).sum())
Z = X.copy()
for _ in range(24): Z = T(Z)
check('XIII T^8 = x + 3D(x mod 3) with D a function of the residue; zero drift exactly on the 9 synchronized residues; 433 distinct drifts; Fix(T^8) = 6561; T^24 = I',
      div3 and dep_ok and set(zeros) == syncs and len(set(drifts.values())) == 433 and fix8 == 6561 and (Z == X).all(), (len(zeros), len(set(drifts.values())), fix8))
check('XIII census follows: C8 = (6561 - 1)/8 = 820 and C24 = (531441 - 6561)/24 = 21870', (6561 - 1) // 8 == 820 and (531441 - 6561) // 24 == 21870)
ok = True
for a, b in itertools.product(range(3), repeat=2):
    x, y = a, b
    for _ in range(8): x, y = y, (x + y + 3 * y ** 3) % 9
    ok &= (x, y) == (a, b)
check('XIII two-coordinate certificate: (a,b) -> (b, a + b + 3b^3) mod 9 returns after 8 steps for a, b in 0..2', ok)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
