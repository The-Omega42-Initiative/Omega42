#!/usr/bin/env python3
"""CB-832: is the fibre-map structure {1, 4, 5} special to the prime 3? Multipliers of F_delta over primitive relative states
for the inert primes 7, 13, 17 (depth 1 and, for 7, depth 2) and the split prime 11, e = 1."""
import numpy as np
from collections import Counter
def cycles(perm):
    n = len(perm); seen = np.zeros(n, bool); c = Counter()
    for s in range(n):
        if seen[s]: continue
        x, l = s, 0
        while not seen[x]: seen[x] = True; x = perm[x]; l += 1
        c[l] += 1
    return dict(sorted(c.items()))
def run(p, k):
    m = p ** k; seen = set(); res = Counter()
    for x0 in [(i, j) for i in range(m) for j in range(m)]:
        if x0 in seen or x0 == (0, 0): continue
        orb = []; x = x0
        while x not in seen: seen.add(x); orb.append(x); x = (x[1], (x[0] + x[1]) % m)
        if any(v % p for v in x0) is False: continue
        if all(v % p == 0 for v in x0): continue          # primitive relative states only
        L = len(orb); a = np.repeat(np.arange(m, dtype=np.int64), m); b = np.tile(np.arange(m, dtype=np.int64), m); da, db = x0
        for _ in range(L):
            h = (b * ((b - db) % m)) % m; a, b = b, (a + b + h) % m; da, db = db, (da + db) % m
        res[(L, tuple(sorted(cycles(a * m + b).items())))] += 1
    return res
for p, k in ((3, 1), (3, 2), (7, 1), (7, 2), (13, 1), (17, 1), (11, 1), (2, 3)):
    r = run(p, k)
    print('p', p, 'k', k, 'classes', len(r), [(L, dict(c), n) for (L, c), n in r.items()], flush=True)
