#!/usr/bin/env python3
"""CB-836 addendum: recompute ChatGPT OmegaEQUATE VII (095d5969: Jordan witness) and VIII (c049ecc0: three-cycle seed and BFS),
on the 64 both-nonzero states of F3^4 in lexicographic order. Words are applied left to right (left factor first)."""
import itertools, sys
from collections import Counter, deque
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
m = 3
st = list(itertools.product(range(m), repeat=4)); ix = {s: i for i, s in enumerate(st)}
A1 = lambda s: (s[1], (s[0] + s[1]) % m, s[2], s[3])
A2 = lambda s: (s[0], s[1], s[3], (s[2] + s[3]) % m)
T1 = lambda s: (s[1], (s[0] + s[1] + s[1] * s[3]) % m, s[3], (s[2] + s[3] + s[1] * s[3]) % m)
gens = [[ix[f(s)] for s in st] for f in (A1, A2, T1)]
inv = lambda p: [p.index(i) for i in range(len(p))]
gens += [inv(g) for g in gens]
def word(w):
    p = list(range(81))
    for g in w: p = [gens[g][x] for x in p]      # apply g after the current word
    return p
def cycles(p, pts):
    seen, out = set(), []
    for s in pts:
        if s in seen: continue
        c = [s]; seen.add(s); x = p[s]
        while x != s: c.append(x); seen.add(x); x = p[x]
        out.append(c)
    return out
both = [ix[s] for s in st if (s[0], s[1]) != (0, 0) and (s[2], s[3]) != (0, 0)]
w7 = word([2, 0, 0, 2, 1, 0, 0, 0, 2, 0, 2, 2, 2, 0, 2, 1, 0, 0, 0, 0])
cl = sorted(len(c) for c in cycles(w7, both))
def power(p, n):
    r = list(range(len(p))); b = p[:]
    while n:
        if n & 1: r = [b[x] for x in r]
        b = [b[x] for x in b]; n >>= 1
    return r
p21 = power(w7, 21); cl21 = sorted(len(c) for c in cycles(p21, both))
check('VII Jordan witness: cycle lengths 21 and 41 on the 64 both-nonzero states (two fixed); its 21st power is a single 41-cycle', cl == [1, 1, 21, 41] and cl21 == [1] * 23 + [41], (cl, cl21[-1]))
w8 = word([5, 5, 4, 5, 0])
cl8 = sorted(len(c) for c in cycles(w8, both))
p380 = power(w8, 380); moved = [x for x in range(81) if p380[x] != x]
check('VIII seed: w = [5,5,4,5,0] has cycles 19, 20, 20, 3 and two fixed points on the sector; w^380 is a pure 3-cycle on all 81 states', cl8 == [1, 1, 3, 19, 20, 20] and len(moved) == 3, (cl8, [st[x] for x in moved]))
seed = tuple(moved)
c3 = cycles(p380, moved)[0]
def canon(t):
    i = t.index(min(t)); return t[i:] + t[:i]
start = canon(tuple(c3)); dist = {start: 0}; dq = deque([start])
while dq:
    t = dq.popleft()
    for g in gens:
        u = canon(tuple(g[x] for x in t))
        if u not in dist: dist[u] = dist[t] + 1; dq.append(u)
hist = Counter(dist.values()); H = [hist[i] for i in range(max(hist) + 1)]
check('VIII BFS: conjugates of the seed reach all 83328 = 2 C(64,3) oriented triples of the sector, histogram [1,6,26,103,424,1717,6573,21299,39030,14038,111]', len(dist) == 83328 and H == [1, 6, 26, 103, 424, 1717, 6573, 21299, 39030, 14038, 111], H)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
