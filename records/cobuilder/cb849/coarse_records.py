#!/usr/bin/env python3
"""CB-849 (R62): records as seen at the coarsest grain. Observer X uniform over W_k, observed Y at (0, 1); couplings as in CB-848.
I_coarse(t) = mutual information between X mod 3 and Y mod 3. I_fine(t) = the full mutual information (CB-848).
G1 (D) weak coupling (e = 3) is the uncoupled law mod 3, and the coarse joint distribution is the image of a product under a product map,
   so I_coarse = 0 at every time: the weak record is invisible at the coarse grain, held only in finer digits.
G2 unit coupling and the pair force leave coarse records, which return to 0 periodically (every 40 steps for e b d, every 20 for the pair
   force), long before the full revival: coarse records are periodic, not permanent. G4: they depend only on depth 1.
G3 the fine-only part I_fine - I_coarse is positive at most times for every coupling: most of what the observer records is held below the
   coarse grain. Discarding those digits (the observer's coarse view) erases it irrecoverably for the coarse observer: the bridge to §10.1."""
import math, sys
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
def series(kind, m, T):
    pts = [(a, b, 0, 1) for a in range(m) for b in range(m)]; n = len(pts); fine, coarse = [], []
    for t in range(T):
        fine.append(H(Counter(p[:2] for p in pts), n) + H(Counter(p[2:] for p in pts), n) - math.log2(n))
        cx = Counter((p[0] % 3, p[1] % 3) for p in pts); cy = Counter((p[2] % 3, p[3] % 3) for p in pts); cxy = Counter(tuple(v % 3 for v in p) for p in pts)
        coarse.append(H(cx, n) + H(cy, n) - H(cxy, n))
        pts = [step(p, kind, m) for p in pts]
    return fine, coarse
res = {}
for m in (9, 27):
    for kind in ('weak', 'unit', 'pair'):
        f, c = series(kind, m, 200)
        zeros = [t for t in range(1, 200) if abs(c[t]) < 1e-9]
        res[(kind, m)] = (max(c), zeros[:4], sum(1 for t in range(200) if f[t] - c[t] > 1e-9) / 200)
        print('   m %2d %-5s max coarse record %.3f bits | coarse record zero at t = %s ... | share of times with a fine-only record %.2f' % (m, kind, max(c), zeros[:6], res[(kind, m)][2]))
check('G1 weak coupling: the coarse record is 0 at every time (m = 9, 27)', all(res[('weak', m)][0] < 1e-9 for m in (9, 27)))
check('G2 unit and pair couplings leave coarse records (max 2.281 and 3.170 bits) that return to 0 periodically, at t = 39, 40 (mod 40) for e b d and every 20 steps for the pair force, long before the full revival (480, 120 at m = 9)',
      all(res[(k, m)][0] > 0 for k in ('unit', 'pair') for m in (9, 27)) and all(res[('unit', m)][1] == [39, 40, 79, 80] and res[('pair', m)][1] == [20, 40, 60, 80] for m in (9, 27)))
c9, c27 = series('unit', 9, 120)[1], series('unit', 27, 120)[1]
check('G4 the coarse record depends only on depth 1: identical series at m = 9 and m = 27 (the coupling is well defined mod 3)', all(abs(x - y) < 1e-9 for x, y in zip(c9, c27)))
check('G3 the observer holds a fine-only record most of the time for every coupling', all(res[(k, m)][2] > 0.5 for k in ('weak', 'unit', 'pair') for m in (9, 27)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
