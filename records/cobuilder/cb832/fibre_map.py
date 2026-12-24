#!/usr/bin/env python3
"""CB-832: the fibre (return) map of two coupled worlds over their relative state.
T_e(a,b,c,d) = (b, a+b+e*b*d, d, c+d+e*b*d). The difference delta = (a-c, b-d) evolves by A exactly. Fix delta on an A-orbit of
length L; the world X = (a,b) then evolves by X -> (b, a + b + e*b*(b - delta_b)), and after L steps returns to the same delta: this is the
fibre map F_delta on the 9^k points X. Every coupled period over delta is L times a cycle length of F_delta (the multiplier).
Computed vectorized over all fibre points, depths k = 1..6, e = 1, one delta per A-orbit."""
import numpy as np, sys, json
from collections import Counter
def A_orbits(m):
    seen, reps = set(), []
    for a in range(m):
        for b in range(m):
            if (a, b) in seen: continue
            x, orb = (a, b), []
            while x not in seen: seen.add(x); orb.append(x); x = (x[1], (x[0] + x[1]) % m)
            reps.append(((a, b), len(orb)))
    return reps
def fibre_cycles(k, delta, L, e=1):
    m = 3 ** k
    a = np.repeat(np.arange(m, dtype=np.int64), m); b = np.tile(np.arange(m, dtype=np.int64), m)
    a0, b0 = a.copy(), b.copy(); da, db = delta
    for _ in range(L):
        h = (e * b * ((b - db) % m)) % m
        a, b = b, (a + b + h) % m
        da, db = db, (da + db) % m
    assert (da, db) == tuple(delta)
    perm = (a * m + b).astype(np.int64)
    seen = np.zeros(m * m, bool); cyc = Counter()
    for s in range(m * m):
        if seen[s]: continue
        n = 0; x = s
        while not seen[x]: seen[x] = True; x = perm[x]; n += 1
        cyc[n] += 1
    return dict(sorted(cyc.items()))
out = {}
for k in range(1, 7):
    m = 3 ** k; rows = []
    for rep, L in A_orbits(m):
        if L == 1: continue
        if k >= 5 and L < 8 * 3 ** (k - 1): continue   # deep levels: primitive relative states only
        rows.append((rep, L, fibre_cycles(k, rep, L)))
    out[k] = rows
    for rep, L, c in rows: print('k', k, 'delta', rep, 'L', L, 'multipliers (cycle length: count)', c, flush=True)
json.dump({k: [[list(r), L, {str(a): b for a, b in c.items()}] for r, L, c in v] for k, v in out.items()}, open('fibre_map.json', 'w'))
