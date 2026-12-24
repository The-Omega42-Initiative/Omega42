#!/usr/bin/env python3
"""CB-832: many coupled worlds (P0108 programme item 4). n Fibonacci worlds X_i = (a_i, b_i);
b_i' = a_i + b_i + sum_j e_ij b_i b_j, a_i' = b_i. For n = 2 this is T_e. Census modulo 3 and 9 for coupling graphs on three worlds:
none, one edge, path, triangle; unit couplings 1, and every coupling multiplied by 3 (weak). Reports the primes that appear in the periods."""
import numpy as np, itertools, sys
from collections import Counter
def census(n, E, m):
    D = m ** (2 * n)
    idx = np.arange(D, dtype=np.int64); digs = []
    t = idx.copy()
    for _ in range(2 * n): digs.append(t % m); t //= m
    digs = digs[::-1]                      # a_1, b_1, a_2, b_2, ...
    a = [digs[2 * i] for i in range(n)]; b = [digs[2 * i + 1] for i in range(n)]
    nb = []
    for i in range(n):
        h = np.zeros(D, dtype=np.int64)
        for (u, v, e) in E:
            if i in (u, v):
                j = v if i == u else u; h += e * b[i] * b[j]
        nb.append((a[i] + b[i] + h) % m)
    img = np.zeros(D, dtype=np.int64)
    for i in range(n): img = img * m + b[i]; img = img * m + nb[i]
    assert len(np.unique(img)) == D, 'not a bijection'
    seen = np.zeros(D, bool); c = Counter()
    for s in range(D):
        if seen[s]: continue
        x, l = s, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        c[l] += 1
    return dict(sorted(c.items()))
def primes(c):
    ps = set()
    for L in c:
        x = L; q = 2
        while x > 1:
            while x % q == 0: ps.add(q); x //= q
            q += 1
    return sorted(ps)
graphs = {'none': [], 'edge': [(0, 1, 1)], 'path': [(0, 1, 1), (1, 2, 1)], 'triangle': [(0, 1, 1), (1, 2, 1), (0, 2, 1)]}
for m in (3, 9):
    for name, E in graphs.items():
        c = census(3, E, m); cw = census(3, [(u, v, 3 * e) for u, v, e in E], m)
        print('m', m, name, 'orbits', sum(c.values()), 'periods', c if m == 3 else list(c.keys()), 'primes', primes(c), '| weak (3e) same census as none:', cw == census(3, [], m), flush=True)
