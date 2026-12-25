#!/usr/bin/env python3
"""CB-840: recompute ChatGPT OmegaEQUATE XIV (P0108 v0.10 §12.5, c6dce9bd), R43: the weak cubic three-world kick at depth 3.
T(a,b,c,d,e,f) = (b, a+b+3bdf, d, c+d+3bdf, f, e+f+3bdf). Because DT = L mod 3 and L^8 = I mod 3, T^8 and T^24 commute with
translation by 9u modulo 27; so fixed points of T^8 and T^24 mod 27 are counted from residues mod 9 (each has 3^6 lifts).
Claimed: Fix(T^8) = 6561, Fix(T^24) = 4782969 mod 27; census {1:1, 8:820, 24:199017, 72:5314410}, total 3^18."""
import numpy as np, itertools, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
m = 27
X = np.array(list(itertools.product(range(9), repeat=6)), dtype=np.int64)
def T(x):
    a, b, c, d, e, f = x.T; h = 3 * b * d * f
    return np.stack([b, (a + b + h) % m, d, (c + d + h) % m, f, (e + f + h) % m], axis=1)
# translation compatibility check on samples
rng = np.random.default_rng(1); S = X[rng.choice(len(X), 2000, replace=False)]; U = rng.integers(0, 3, S.shape)
def It(x, n):
    for _ in range(n): x = T(x)
    return x
ok_tr = ((It((S + 9 * U) % m, 8) - (It(S, 8) + 9 * U)) % m == 0).all() and ((It((S + 9 * U) % m, 24) - (It(S, 24) + 9 * U)) % m == 0).all()
Y8 = X.copy(); Y24 = None
for n in range(1, 25):
    Y8 = T(Y8)
    if n == 8: f8 = int((Y8 == X).all(axis=1).sum())
    if n == 24: f24 = int((Y8 == X).all(axis=1).sum())
fix8, fix24 = f8 * 729, f24 * 729
fix1 = 1
c8 = (fix8 - fix1) // 8; c24 = (fix24 - fix8) // 24; c72 = (27 ** 6 - fix24) // 72
check('XIV translation compatibility of T^8 and T^24 by 9u mod 27 (2000 samples); Fix(T^8) = 6561 and Fix(T^24) = 4782969 mod 27; census 1:1, 8:820, 24:199017, 72:5314410',
      ok_tr and fix8 == 6561 and fix24 == 4782969 and (c8, c24, c72) == (820, 199017, 5314410) and 1 + 8 * c8 + 24 * c24 + 72 * c72 == 3 ** 18, (fix8, fix24, c8, c24, c72))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
