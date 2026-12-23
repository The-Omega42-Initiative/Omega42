#!/usr/bin/env python3
"""CB-776: independent qualification of ChatGPT's OmegaUNIVERSAL XLII-XLIII (PR #88, head 88738d50).

Different method from the author's script: the local matrices are counted from closed forms of the Pareto sets, and the
repair problem on an n x m periodic grid is solved exactly by a periodic transfer matrix over rows (state = one row of
the vertex lift h in F3^n), not by enumerating all 3^(nm-1) lifts. Optimal lifts are counted with the global shift
quotiented out (anchored count = total / 3). Standard library only.
Run: python3 claude_cb776_universal_xlii_xliii_check.py"""
import sys
from itertools import product
res = []
def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))

# 1. the local Pareto sets and the two compatibility matrices (XL-XLI, regression)
def pareto(w, z):
    s = 3 * z - w
    return [a for a in product((-1, 0, 1), repeat=4) if sum(a) == s and sum(t * t for t in a) == abs(s)]
sets = {(w, z): pareto(w, z) for w in (-1, 1) for z in (-1, 0, 1)}
check('11 local realizations split N=4, P=6, R=1', [len(sets[1, z]) for z in (0, 1, -1)] == [4, 6, 1])
mats = {}
for w in (1, -1):
    mats[w] = [[sum(a[0] == -b[0] for a in sets[1, z] for b in sets[w, y]) for y in (0, w, -w)] for z in (0, 1, -1)]
check('equal-winding matrix [[9,12,0],[12,9,3],[0,3,0]], total 48', mats[1] == [[9, 12, 0], [12, 9, 3], [0, 3, 0]] and sum(map(sum, mats[1])) == 48)
check('opposite-winding matrix [[10,9,1],[9,18,0],[1,0,1]] as stated', mats[-1] == [[10, 9, 1], [9, 18, 0], [1, 0, 1]])
check('CORRECTION: the opposite-winding total is 49, not 48; compatible pairs are 97/242, not 96/242',
      sum(map(sum, mats[-1])) == 49 and sum(map(sum, mats[1])) + sum(map(sum, mats[-1])) == 97 and 2 * 11 * 11 == 242)
check('same-sign R/R has no compatible pair', mats[1][2][2] == 0)

# 2. exact repair on periodic grids by a transfer matrix over rows
def grid_repair(n, m, hval, wh=None, wv=None):
    """b = hval on the seam edges (n-1, y) -> (0, y), 0 elsewhere; weights wh(x, y), wv(x, y) for horizontal and
    vertical edges. Returns (minimum cost, number of minimizing lifts modulo the global shift)."""
    wh = wh or (lambda x, y: 1); wv = wv or (lambda x, y: 1)
    rows = list(product(range(3), repeat=n))
    def hcost(r, y):
        return sum(wh(x, y) for x in range(n) if (r[(x + 1) % n] - r[x] - (hval if x == n - 1 else 0)) % 3)
    def vcost(r, s, y):
        return sum(wv(x, y) for x in range(n) if (s[x] - r[x]) % 3)
    best, count = None, 0
    for first in rows:
        dp = {first: (hcost(first, 0), 1)}
        for y in range(1, m):
            nd = {}
            for s in rows:
                c0 = hcost(s, y)
                for r, (c, k) in dp.items():
                    c1 = c + vcost(r, s, y - 1) + c0
                    if s not in nd or c1 < nd[s][0]: nd[s] = (c1, k)
                    elif c1 == nd[s][0]: nd[s] = (c1, nd[s][1] + k)
            dp = nd
        for r, (c, k) in dp.items():
            c1 = c + vcost(r, first, m - 1)
            if best is None or c1 < best: best, count = c1, k
            elif c1 == best: count += k
    return best, count // 3

def brute(n, m, hval):
    V = [(x, y) for y in range(m) for x in range(n)]
    E = [((x, y), ((x + 1) % n, y), hval if x == n - 1 else 0) for y in range(m) for x in range(n)]
    E += [((x, y), (x, (y + 1) % m), 0) for y in range(m) for x in range(n)]
    best, cnt = None, 0
    for c in product(range(3), repeat=len(V) - 1):
        h = dict(zip(V, (0,) + c))
        k = sum((h[v] - h[u] - b) % 3 != 0 for u, v, b in E)
        if best is None or k < best: best, cnt = k, 1
        elif k == best: cnt += 1
    return best, cnt

check('3x3 torus: repair 3 with 3 anchored optima, by transfer matrix and by exhaustion', grid_repair(3, 3, 1) == (3, 3) == brute(3, 3, 1))
check('holonomy 2 instead of 1 gives the same certificate on 3x3', grid_repair(3, 3, 2) == (3, 3))
table = {(n, m): grid_repair(n, m, 1) for n in (2, 3, 4, 5) for m in (2, 3, 4)}
check('EXTENSION: on the n x m torus the seam field needs exactly m repairs with exactly n anchored optima (n = 2..5, m = 2..4)',
      all(table[n, m] == (m, n) for n, m in table), table)
check('exhaustion agrees on 2x3 and 3x2', brute(2, 3, 1) == grid_repair(2, 3, 1) and brute(3, 2, 1) == grid_repair(3, 2, 1))
prot = grid_repair(4, 3, 1, wh=lambda x, y: 100 if x == 3 else 1)
check('EXTENSION: protecting the seam edges (weight 100) keeps the cost m and leaves n - 1 optima (4x3)', prot == (3, 3), prot)
one_col = grid_repair(4, 3, 1, wh=lambda x, y: 100 if x != 1 else 1)
check('EXTENSION: protecting all but one column forces a unique optimal cut (4x3)', one_col == (3, 1), one_col)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
