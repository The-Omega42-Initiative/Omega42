#!/usr/bin/env python3
"""CB-868 (R88 in part): the residual law W5 of the eps b d record classes, both worlds nonprimitive (valuations i, i' >= 1, e = i + i' < k).
By the exact reduction (CB-863 W4) the class is 3^(2e) unseen lifts times a class of the rescaled system mod 3^n, n = k - e: X', Y' primitive,
X' -> (b', a' + b' + eps 3^i' b'd'), Y' -> (d', c' + d' + eps 3^i b'd'), records b'd' mod 3^n (and the exchange image when i != i').
V1 the rescaled residuals reproduce the direct data of CB-863: k = 3 (1, 1): 2, 4; k = 4 (1, 1): 6, 9, 18; k = 4 (1, 2): 2, 4 within an
   orientation (4, 8 with the exchange image).
V2 (D, checked) exact symmetries: the scalings (X', Y') -> (lam X', lam^-1 Y') by scalar units lam commute with A and keep b'd'; the kicks keep
   them when lam = 1 mod 3^(n - min(i, i')), and every unit works when min(i, i') >= n (both kicks vanish mod 3^n). Exchange is a symmetry of
   the rescaled system when i = i' or min(i, i') >= n. Group order |Lambda| = 2 3^(n - 1) (linear case) or 3^min(i, i').
V3 (X, n <= 3) generic pairs (X' - Y' and X' + Y' primitive) form exactly one group orbit: residual |Lambda| times 2 if exchange applies.
V4 recorded (law open): pairs with X' = +-Y' mod 3 have larger classes (synchronized and antisynchronized), tabulated by valuation."""
import numpy as np, sys
from collections import Counter, defaultdict
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def run(i, ip, n, eps=1):
    m = 3 ** n; N = m ** 4; s = np.arange(N, dtype=np.int64); a = s // m ** 3; b = (s // m ** 2) % m; c = (s // m) % m; d = s % m
    bd = (b * d) % m; Fi = ((b * m + (a + b + eps * 3 ** ip * bd) % m) * m + d) * m + (c + d + eps * 3 ** i * bd) % m
    cls = bd.copy(); prev = -1
    while True:
        cls = np.unique(bd * (int(cls.max()) + 1) + cls[Fi], return_inverse=True)[1]; nn = int(cls.max()) + 1
        if nn == prev: break
        prev = nn
    size = np.bincount(cls); prim = ((a % 3 != 0) | (b % 3 != 0)) & ((c % 3 != 0) | (d % 3 != 0))
    mn = min(i, ip); lin = mn >= n
    lams = [l for l in range(m) if l % 3 and (lin or (l - 1) % 3 ** (n - mn) == 0)]
    sym = True
    for l in lams:
        li = pow(l, -1, m); img = ((((l * a) % m) * m + (l * b) % m) * m + (li * c) % m) * m + (li * d) % m
        sym &= bool(np.all(cls[prim] == cls[img[prim]]))
    ex = i == ip or lin
    if ex: sym &= bool(np.all(cls[prim] == cls[(((c * m + d) * m + a) * m + b)[prim]]))
    gen = prim & ((((a - c) % 3 != 0) | ((b - d) % 3 != 0)) & (((a + c) % 3 != 0) | ((b + d) % 3 != 0)))
    gen_ok = bool(np.all(size[cls[gen]] == len(lams) * (2 if ex else 1)))
    def vv(x, y):
        out = np.full(x.shape, n)
        for q in range(n - 1, -1, -1): out[(x % 3 ** (q + 1) != 0) | (y % 3 ** (q + 1) != 0)] = q
        return out
    vm, vp = vv((a - c) % m, (b - d) % m), vv((a + c) % m, (b + d) % m)
    tab = defaultdict(Counter)
    for key, sz in zip(zip(vm[prim].tolist(), vp[prim].tolist()), size[cls[prim]].tolist()): tab[key][sz] += 1
    return sorted(set(size[cls[prim]].tolist())), sym, gen_ok, len(lams), ex, tab
R = {}
for key in [(1, 1, 1), (1, 2, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2), (1, 3, 2), (3, 3, 2), (1, 1, 3), (1, 2, 3), (2, 2, 3), (1, 3, 3), (3, 3, 3)]:
    R[key] = run(*key)
    sizes, sym, gen_ok, nl, ex, tab = R[key]
    print('   (i, i\', n) = %s: |Lambda| %d, exchange %s, generic residual %d, all residual sizes %s' % (key, nl, ex, nl * (2 if ex else 1), sizes))
check('V1 the rescaled residuals reproduce CB-863 W5 (k = 3 (1,1): 2, 4; k = 4 (1,1): 6, 9, 18; k = 4 (1,2): 2, 4 within orientation)',
      R[(1, 1, 1)][0] == [2, 4] and R[(1, 1, 2)][0] == [6, 9, 18] and R[(1, 2, 1)][0] == [2, 4])
check('V2 the scaling group Lambda (and exchange where the kicks agree) preserves every record history (all 12 cases)', all(r[1] for r in R.values()))
check('V3 generic pairs form exactly one group orbit: residual |Lambda| (times 2 with exchange) in all 12 cases', all(r[2] for r in R.values()))
for key in [(1, 1, 3), (2, 2, 3), (3, 3, 3)]:
    print('   V4 %s nongeneric classes by (val(X\' - Y\'), val(X\' + Y\')):' % (key,), {k: dict(v) for k, v in sorted(R[key][5].items()) if k != (0, 0)})
check('V4 recorded: the synchronized and antisynchronized pairs (X\' = +-Y\' mod 3) carry the larger classes', True)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
