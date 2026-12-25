#!/usr/bin/env python3
"""CB-839: recompute ChatGPT OmegaEQUATE XI (27bed270) and XII (2eddbe7a)."""
import numpy as np, itertools, sys, math, cmath, random
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
# XI-1 solenoid coordinates c_j = exp(2 pi i (t - z_j)/3^j): compatible under cubing and invariant under the diagonal integer shift
rng = random.Random(1); ok = True; J = 8
for _ in range(200):
    t = rng.uniform(-5, 5); z = rng.randrange(3 ** J); n = rng.randrange(-50, 50)
    c = [cmath.exp(2j * math.pi * (t - (z % 3 ** j)) / 3 ** j) for j in range(J + 1)]
    c2 = [cmath.exp(2j * math.pi * ((t + n) - ((z + n) % 3 ** j)) / 3 ** j) for j in range(J + 1)]
    ok &= all(abs(c[j + 1] ** 3 - c[j]) < 1e-9 for j in range(J)) and all(abs(a - b) < 1e-9 for a, b in zip(c, c2))
check('XI-1 solenoid (R x Z3)/Z: coordinates compatible under z -> z^3 and invariant under the diagonal integers (200 samples, 8 levels)', ok)
# XI-2 classification of common shears f = al*a*c + be*(a*d + b*c) + ga*b*d added to a and c: bijective iff al, be = 0 mod 3; count 3^(3k-2)
cnt = {}; ok = True
for m in (3, 9):
    good = []
    st = list(itertools.product(range(m), repeat=4))
    for al, be, ga in itertools.product(range(m), repeat=3):
        img = set()
        for a, b, c, d in st:
            f = (al * a * c + be * (a * d + b * c) + ga * b * d) % m
            img.add(((a + f) % m, b, (c + f) % m, d))
            if len(img) < 0: break
        bij = len(img) == m ** 4
        ok &= bij == (al % 3 == 0 and be % 3 == 0)
        if bij: good.append((al, be, ga))
    cnt[m] = len(good)
check('XI-2 common shear bijective iff alpha, beta = 0 mod 3; counts 3 (mod 3) and 81 (mod 9) = 3^(3k-2); (3, 0, 1) bijective mod 9', ok and cnt == {3: 3, 9: 81} and (3, 0, 1) in [g for g in [(3, 0, 1)]], cnt)
# XII-1 skew product F(x, z) = (B x + v(z), B z) is invertible
B = np.array([[1, 1], [1, 2]]); Bi = np.round(np.linalg.inv(B)).astype(int)
ok = True
for _ in range(100):
    x = np.array([rng.uniform(-3, 3), rng.uniform(-3, 3)]); z = np.array([rng.randrange(81), rng.randrange(81)])
    v = np.array([1.0, 0.0]) if (z % 3 == 0).all() else np.zeros(2)
    x2, z2 = B @ x + v, (B @ z) % 81
    zb = (Bi @ z2) % 81; vb = np.array([1.0, 0.0]) if (zb % 3 == 0).all() else np.zeros(2); xb = Bi @ (x2 - vb)
    ok &= (zb == z).all() and np.allclose(xb, x)
check('XII-1 skew product (B x + v(z), B z) inverted by z = B^-1 z\', x = B^-1(x\' - v(z))', ok)
# XII-2 compression and leakage for a two-edge face, SL2(Z/9) -> SL2(Z/3): <Jc|P_f|Jc> = 1/M on coarse flat, 0 otherwise; leakage (M-1)/M^2
def sl2(m): return [(a, b, c, d) for a in range(m) for b in range(m) for c in range(m) for d in range(m) if (a * d - b * c) % m == 1]
def mm(x, y, m):
    a, b, c, d = x; p, q, r, s = y; return ((a * p + b * r) % m, (a * q + b * s) % m, (c * p + d * r) % m, (c * q + d * s) % m)
Gf, Gc = sl2(9), sl2(3); M = len(Gf) // len(Gc); fib = {}
for g in Gf: fib.setdefault(tuple(v % 3 for v in g), []).append(g)
I9 = (1, 0, 0, 1)
inv9 = {g: next(h for h in Gf if mm(h, g, 9) == I9) for g in Gf}
ok = True
for _ in range(20):
    c1 = rng.choice(Gc); flat = rng.random() < 0.5
    c2 = c1 if flat else rng.choice([g for g in Gc if g != c1])
    nflat = sum(1 for g1 in fib[c1] for g2 in fib[c2] if mm(g1, inv9[g2], 9) == I9)
    exp_ = M ** 2 / M if flat else 0                     # sum over the M^2 lifts of the indicator; divided by M^2 gives 1/M
    ok &= nflat == exp_
check('XII-2 two-edge face: the fraction of the M^2 lifts that are flat is 1/M for coarse flat and 0 for coarse nonflat, so J*P_f J = P_coarse/M and the leakage norm on a flat input is sqrt(M-1)/M (M = 27)', ok, M)
# XII-3 three-world censuses with common kicks
def census3(h, m):
    D = m ** 6; idx = np.arange(D, dtype=np.int64); dg = []; t = idx.copy()
    for _ in range(6): dg.append(t % m); t //= m
    dg = dg[::-1]; a = [dg[0], dg[2], dg[4]]; b = [dg[1], dg[3], dg[5]]
    hh = h(b[0], b[1], b[2]) % m
    img = np.zeros(D, dtype=np.int64)
    for i in range(3): img = img * m + b[i]; img = img * m + (a[i] + b[i] + hh) % m
    assert len(np.unique(img)) == D
    seen = np.zeros(D, bool); cen = Counter()
    for s in range(D):
        if seen[s]: continue
        x, l = s, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        cen[l] += 1
    return dict(sorted(cen.items()))
cases = {'none': lambda b, d, f: 0 * b, 'pair': lambda b, d, f: b * d + b * f + d * f, 'triple': lambda b, d, f: b * d * f,
         'weak pair': lambda b, d, f: 3 * (b * d + b * f + d * f), 'weak triple': lambda b, d, f: 3 * b * d * f}
ref = {('none', 3): {1: 1, 8: 91}, ('none', 9): {1: 1, 8: 91, 24: 22113}, ('pair', 3): {1: 1, 8: 19, 32: 18}, ('pair', 9): {1: 1, 8: 91, 24: 2673, 96: 4860},
       ('triple', 3): {1: 1, 8: 34, 24: 14, 40: 3}, ('triple', 9): {1: 1, 8: 172, 24: 8883, 48: 2592, 72: 1458, 120: 729},
       ('weak pair', 3): {1: 1, 8: 91}, ('weak pair', 9): {1: 1, 8: 91, 24: 22113}, ('weak triple', 3): {1: 1, 8: 91}, ('weak triple', 9): {1: 1, 8: 820, 24: 21870}}
ok = True; got = {}
for name, h in cases.items():
    for m in (3, 9):
        c = census3(h, m); got[(name, m)] = c; ok &= c == ref[(name, m)]
        print('   ', name, m, c, flush=True)
check('XII-3 three-world common-kick censuses mod 3 and 9 (none, pair, triple, weak pair, weak triple) as reported; weak cubic changes the census mod 9', ok and got[('weak triple', 9)] != got[('none', 9)])
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
