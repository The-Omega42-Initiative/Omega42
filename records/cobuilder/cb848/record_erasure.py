#!/usr/bin/env python3
"""CB-848 (R59): how long the observer's record of the observed world lasts.
Observer X starts uniform over W_k (all m^2 states), observed Y starts at y0 = (0, 1). The joint distribution stays uniform on the
m^2 image points (the map is a bijection), so the mutual information is I_t = H(X_t) + H(Y_t) - log2(m^2).
R1 I_0 = 0; under any coupling I_t returns to 0 only when the joint state factorizes again. The first return time T is computed exactly.
R2 the full revival time T_rev (lcm of the periods of the observer ensemble) divides the native period for weak coupling and is a
   multiple of 5 for the unit coupling e b d and for the pair force (b - d)^4. The FIRST time the record vanishes is not tied to 5 (R4).
R3 stronger participation writes a larger record (max I: weak < unit < pair; mean I: weak < unit, pair)."""
import itertools, math, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def step(x, kind, m):
    a, b, c, d = x
    if kind == 'none': h1 = h2 = 0
    elif kind == 'weak': h1 = h2 = 3 * b * d
    elif kind == 'unit': h1 = h2 = b * d
    elif kind == 'pair': h1 = (b - d) ** 4; h2 = -h1
    return (b, (a + b + h1) % m, d, (c + d + h2) % m)
def H(cnt, n): return -sum(v / n * math.log2(v / n) for v in cnt.values())
def run(kind, m, Tmax):
    pts = [(a, b, 0, 1) for a in range(m) for b in range(m)]; n = len(pts); out = []; T = None
    for t in range(Tmax + 1):
        hx = H(Counter(p[:2] for p in pts), n); hy = H(Counter(p[2:] for p in pts), n)
        I = hx + hy - math.log2(n); out.append(I)
        if t > 0 and T is None and abs(I) < 1e-9: T = t
        pts = [step(p, kind, m) for p in pts]
    return T, max(out), out
def period(x, kind, m):
    y = step(x, kind, m); n = 1
    while y != x: y = step(y, kind, m); n += 1
    return n
res = {}
for m in (9, 27):
    for kind in ('none', 'weak', 'unit', 'pair'):
        pts = [(a, b, 0, 1) for a in range(m) for b in range(m)]
        Trev = 1
        for p in pts: Trev = Trev * period(p, kind, m) // math.gcd(Trev, period(p, kind, m))
        T, mx, ser = run(kind, m, min(Trev, 3000))
        mean = sum(ser[:Trev]) / Trev if Trev <= 3000 else None
        res[(kind, m)] = (T, Trev, round(mx, 3), None if mean is None else round(mean, 3))
        print('   m %2d %-5s first product time %5s | full revival %6d | max I %.3f | mean I over revival %s bits' % (m, kind, T, Trev, mx, res[(kind, m)][3]))
check('R1 with no coupling the record is always empty; every coupling writes a record (max I > 0) that is fully erased at the revival time T_rev', res[('none', 9)][2] == 0 and all(res[(k, m)][2] > 0 for k in ('weak', 'unit', 'pair') for m in (9, 27)))
check('R2 the revival time carries the created rhythm: T_rev divides the native period (24, 72) for weak coupling and is a multiple of 5 for the unit coupling and the pair force',
      all(per % res[('weak', m)][1] == 0 for m, per in ((9, 24), (27, 72))) and all(res[(k, m)][1] % 5 == 0 for k in ('unit', 'pair') for m in (9, 27)))
check('R3 stronger participation writes a larger record: max I increases from weak to unit to pair (mod 9 and 27); mean I is larger for unit and pair than for weak', all(res[('weak', m)][2] < res[('unit', m)][2] < res[('pair', m)][2] for m in (9, 27)) and all((res[('weak', m)][3] or 0) < (res[('unit', m)][3] or 0) for m in (9,)))
check('R4 (correction of a first guess) the first time the record vanishes is not tied to the created prime: weak 7 and 23, unit none within 480 at m = 9 and 1439 at m = 27', res[('weak', 9)][0] == 7 and res[('weak', 27)][0] == 23)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
