#!/usr/bin/env python3
"""CB-832: the fibre map F_delta over a primitive relative state (period L = 8*3^(k-1)) has 4 fixed points, 9^(k-1) - 1 four-cycles and
9^(k-1) five-cycles, k = 1..6 (all primitive delta for k <= 4; three per depth for k = 5; one for k = 6). Equivalently F^4 = id on
the lifts of the four mod-3 fixed points and F^5 = id on the lifts of the mod-3 five-cycle, so F^20 = id and T_1^(20L) = id on every
state whose relative part is primitive."""
import numpy as np, sys
def F(k, delta, L, a, b, e=1):
    m = 3 ** k; da, db = delta
    for _ in range(L):
        h = (e * b * ((b - db) % m)) % m
        a, b = b, (a + b + h) % m
        da, db = db, (da + db) % m
    return a, b
def primitive_reps(k):
    m = 3 ** k; seen = set(); reps = []
    for x0 in [(0, j) for j in range(m)] + [(i, j) for i in range(m) for j in range(m)]:
        if x0 in seen: continue
        x, n = x0, 0
        while x not in seen: seen.add(x); x = (x[1], (x[0] + x[1]) % m); n += 1
        if n == 8 * 3 ** (k - 1): reps.append(x0)
    return reps
bad = []
for k in range(1, 7):
    m = 3 ** k; L = 8 * 3 ** (k - 1); reps = primitive_reps(k)
    reps = reps if k <= 4 else reps[:3] if k == 5 else reps[:1]
    for d in reps:
        a0 = np.repeat(np.arange(m, dtype=np.int64), m); b0 = np.tile(np.arange(m, dtype=np.int64), m)
        it = [(a0, b0)]
        for j in range(5): it.append(F(k, d, L, *it[-1]))
        fix1 = (it[1][0] == a0) & (it[1][1] == b0)
        id4 = (it[4][0] == a0) & (it[4][1] == b0); id5 = (it[5][0] == a0) & (it[5][1] == b0)
        n_fix = int(fix1.sum()); n4 = int((id4 & ~fix1).sum()) // 4; n5 = int((id5 & ~fix1).sum()) // 5
        ok = n_fix == 4 and n4 == 9 ** (k - 1) - 1 and n5 == 9 ** (k - 1) and bool((id4 | id5).all())
        if not ok: bad.append((k, d))
    print('k', k, 'L', L, 'primitive deltas tested', len(reps), 'last: fixed', n_fix, 'four-cycles', n4, 'five-cycles', n5, 'F^4 or F^5 = id everywhere', bool((id4 | id5).all()), flush=True)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
