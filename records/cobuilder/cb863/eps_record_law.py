#!/usr/bin/env python3
"""CB-863 (R86): the law of eps b d record classes for an external observer, by the valuations i, i' of the worlds and j of X - Y,
e = i + i'. Partition refinement of all m^4 joint states at k = 2, 3, 4 (43 046 721 states at k = 4).
W1 (X, k = 2 to 4) both worlds primitive: class size 2 3^(2j) if 2j < k (exchange and sign of D, and the lifts of D by 3^(k - j) W);
   3^(2(k - ceil(k/2))) if 2j >= k: the relation is not seen at all (quadratic silence: v^2 = 0 mod 3^k once 3^ceil(k/2) divides D), so
   all D in 3^ceil(k/2) W share one class with fixed S.
W2 (X, k = 2 to 4) one world primitive, the other of valuation i' = e with 1 <= e < k: class size 2 3^(2e) (exchange, and the 3^(2e) lifts
   the records never see).
W3 (D, X) blind iff e >= k (CB-862 E2); one class.
W4 (D) reduction: for e < k, X = 3^i X', Y = 3^i' Y' rescales the stratum exactly onto the system X' -> (b', a' + b' + eps 3^i' b' d'),
   Y' -> (d', c' + d' + eps 3^i b' d') with records b' d' mod 3^(k - e); checked for i = i' = 1 at k = 4 (class sizes 486, 1458, 729 with the
   same state counts). Every class size with e < k is divisible by 3^(2e).
W5 recorded (law open): the both-non-primitive residual classes, sizes / 3^(2e): k = 3: 2, 4; k = 4: (1, 1): 6, 18, 9; (1, 2): 4, 8."""
import numpy as np, sys, math, time
from collections import Counter, defaultdict
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def classes(k):
    m = 3 ** k; N = m ** 4; s = np.arange(N, dtype=np.int64)
    a = s // m ** 3; b = (s // m ** 2) % m; c = (s // m) % m; d = s % m; del s
    h = (b * d) % m; Fi = (((b * m + (a + b + h) % m) * m + d) * m + (c + d + h) % m).astype(np.int64)
    cls = h.copy(); prev = -1
    while True:
        cls = np.unique(h * (int(cls.max()) + 1) + cls[Fi], return_inverse=True)[1]; n = int(cls.max()) + 1
        if n == prev: break
        prev = n
    del Fi
    def vals(x, y):
        out = np.full(x.shape, k, dtype=np.int8)
        for i in range(k - 1, -1, -1): out[(x % 3 ** (i + 1) != 0) | (y % 3 ** (i + 1) != 0)] = i
        return out
    vx, vy, vd = vals(a, b), vals(c, d), vals((a - c) % m, (b - d) % m)
    return np.bincount(cls)[cls], vx, vy, vd
ok1 = ok2 = ok3 = ok4 = True; resid = {}
for k in (2, 3, 4):
    t0 = time.time(); sz, vx, vy, vd = classes(k)
    lo, hi = np.minimum(vx, vy), np.maximum(vx, vy); e = vx.astype(np.int16) + vy
    both = (lo == 0) & (hi == 0)
    for j in range(k + 1):
        sel = both & (vd == j)
        if sel.any():
            want = 2 * 3 ** (2 * j) if 2 * j < k else 3 ** (2 * (k - math.ceil(k / 2)))
            ok1 &= bool(np.all(sz[sel] == want))
    for ee in range(1, k):
        sel = (lo == 0) & (hi == ee); ok2 &= bool(np.all(sz[sel] == 2 * 3 ** (2 * ee)))
    blind = e >= k; ok3 &= bool(np.all(sz[blind] == blind.sum()))
    nonp = (lo >= 1) & (e < k)
    ok4 &= bool(np.all(sz[nonp] % (3 ** (2 * e[nonp].astype(np.int64))) == 0))
    for (i, ii) in sorted(set(zip(lo[nonp].tolist(), hi[nonp].tolist()))):
        sel = nonp & (lo == i) & (hi == ii)
        resid[(k, i, ii)] = sorted(set((sz[sel] // 3 ** (2 * (i + ii))).tolist()))
    print('   k = %d done in %.0fs; blind class %d states' % (k, time.time() - t0, int(blind.sum())), flush=True)
    del sz, vx, vy, vd, lo, hi, e
check('W1 both primitive: 2 3^(2j) for 2j < k, 3^(2(k - ceil(k/2))) for 2j >= k (k = 2, 3, 4)', ok1)
check('W2 one primitive, the other of valuation e: 2 3^(2e) (k = 2, 3, 4)', ok2)
check('W3 blind iff val X + val Y >= k: one class (k = 2, 3, 4)', ok3)
m = 27; s = np.arange(m ** 4, dtype=np.int64); a = s // m ** 3; b = (s // m ** 2) % m; c = (s // m) % m; d = s % m
kick = (3 * b * d) % m; Fi = ((b * m + (a + b + kick) % m) * m + d) * m + (c + d + kick) % m; r = (b * d) % 9
cls = r.copy(); prev = -1
while True:
    cls = np.unique(r * (int(cls.max()) + 1) + cls[Fi], return_inverse=True)[1]; n = int(cls.max()) + 1
    if n == prev: break
    prev = n
sel = ((a % 3 != 0) | (b % 3 != 0)) & ((c % 3 != 0) | (d % 3 != 0))
resc = dict(sorted(Counter(np.bincount(cls)[cls[sel]].tolist()).items()))
check('W4 the rescaled system reproduces the (1, 1) stratum at k = 4 (486: 314928, 729: 52488, 1458: 52488), and every class with e < k has size divisible by 3^(2e)',
      ok4 and resc == {486: 314928, 729: 52488, 1458: 52488}, resc)
print('   W5 residual class sizes (size / 3^(2e)) of the both-non-primitive strata:', resid)
check('W5 recorded residuals: k = 3 (1, 1): 2, 4; k = 4 (1, 1): 6, 9, 18; (1, 2): 4, 8', resid.get((3, 1, 1)) == [2, 4] and resid.get((4, 1, 1)) == [6, 9, 18] and resid.get((4, 1, 2)) == [4, 8])
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
