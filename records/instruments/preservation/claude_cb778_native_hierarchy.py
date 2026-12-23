#!/usr/bin/env python3
"""CB-778: OmegaNATIVE XII, hierarchical routing instead of a global serial reconstruction (Originator, 23 December 2026).

Model of CB-777: f on (Z/n)^2, n = 27 (depth k = 3), values in Z/n; Newton coefficients and binomial reconstruction.
Questions: (A) can point queries be answered exactly by routing to a local model, with no global table, under three
partitions -- contiguous blocks, fibres of the depth tower (residue classes mod 3, and a two-level tower mod 3 -> mod 9),
and the orbits of the native map T(a, b) = (b, a + b)? (B) can a global Newton coefficient be obtained without the
serial pass, by a tree reduction of per-worker partial sums (it is a linear functional of the values), and at what
arithmetic cost? Exact, standard library only. Run: python3 claude_cb778_native_hierarchy.py"""
import sys, random
from math import comb
res = []
def check(name, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ((' :: ' + str(d)) if d else ''))
n = 27; P = [(a, b) for a in range(n) for b in range(n)]
def T(p): return (p[1], (p[0] + p[1]) % n)
def newton1(seq):
    t = list(seq)
    for s in range(1, len(t)):
        for i in range(len(t) - 1, s - 1, -1): t[i] = (t[i] - t[i - 1]) % n
    return t
def eval1(c, x): return sum(comb(x, i) * c[i] for i in range(x + 1)) % n
def newton2(G):
    h, v = len(G), len(G[0]); t = [newton1(row) for row in G]
    cols = [newton1([t[i][j] for i in range(h)]) for j in range(v)]
    return [[cols[j][i] for j in range(v)] for i in range(h)]
def eval2(c, a, b): return sum(comb(a, i) * comb(b, j) * c[i][j] for i in range(a + 1) for j in range(b + 1)) % n
rnd = random.Random(778)
FIX = [lambda a, b, q=q: (a + b + q * a * (a - 1) * b) % n for q in range(3)]
for _ in range(3):
    Tb = {p: rnd.randrange(n) for p in P}; FIX.append(lambda a, b, Tb=Tb: Tb[(a, b)])

# (A1) contiguous 9 x 9 blocks: route by high digits
def blocks_model(f):
    return {(r, s): newton2([[f(9 * r + i, 9 * s + j) for j in range(9)] for i in range(9)]) for r in range(3) for s in range(3)}
def blocks_query(M, a, b): return eval2(M[(a // 9, b // 9)], a % 9, b % 9)
# (A2) tower fibres mod 3: route by low digits; the fibre {(r1 + 3s, r2 + 3t)} is a grid of step 3
def fibre_model(f, m):
    w = n // m
    return {(r1, r2): newton2([[f(r1 + m * s, r2 + m * t) for t in range(w)] for s in range(w)]) for r1 in range(m) for r2 in range(m)}
def fibre_query(M, m, a, b): return eval2(M[(a % m, b % m)], a // m, b // m)
# (A3) two-level tower: level 1 fibres mod 3, each split into its fibres mod 9 (leaves of 3 x 3 points)
def tower_model(f):
    return {(a1, b1): {(a2, b2): newton2([[f(a1 + 3 * a2 + 9 * s, b1 + 3 * b2 + 9 * t) for t in range(3)] for s in range(3)])
                       for a2 in range(3) for b2 in range(3)} for a1 in range(3) for b1 in range(3)}
def tower_query(M, a, b): return eval2(M[(a % 3, b % 3)][((a // 3) % 3, (b // 3) % 3)], a // 9, b // 9)
# (A4) orbits of T: local model in the phase along each orbit
orbits, where, seen = [], {}, set()
for p in P:
    if p in seen: continue
    o = [p]; q = T(p)
    while q != p: o.append(q); q = T(q)
    for t, x in enumerate(o): where[x] = (len(orbits), t); seen.add(x)
    orbits.append(o)
def orbit_model(f): return [newton1([f(*x) for x in o]) for o in orbits]
def orbit_query(M, a, b):
    i, t = where[(a, b)]; return eval1(M[i], t)
ok = {'blocks': True, 'fibres mod 3': True, 'tower mod 3 -> mod 9': True, 'T-orbits': True}
for f in FIX:
    MB, MF, MT, MO = blocks_model(f), fibre_model(f, 3), tower_model(f), orbit_model(f)
    for a, b in P:
        v = f(a, b)
        ok['blocks'] &= blocks_query(MB, a, b) == v; ok['fibres mod 3'] &= fibre_query(MF, 3, a, b) == v
        ok['tower mod 3 -> mod 9'] &= tower_query(MT, a, b) == v; ok['T-orbits'] &= orbit_query(MO, a, b) == v
check('(A) routed point queries are exact at all 729 points, 6 fixtures, under every partition; no global table is built', all(ok.values()), ok)
evals = 6 * 4 * 729
MB = blocks_model(FIX[0]); MB[(1, 2)][3][4] = (MB[(1, 2)][3][4] + 1) % n
bad = [(a, b) for a, b in P if blocks_query(MB, a, b) != FIX[0](a, b)]
check('negative control: one corrupted coefficient in block (1, 2) makes exactly the routed queries of that block that depend on it wrong (%d of 729), and no others' % len(bad),
      bad and all(a // 9 == 1 and b // 9 == 2 and a % 9 >= 3 and b % 9 >= 4 for a, b in bad), (len(bad), evals))
sizes = sorted((len(o) for o in orbits), reverse=True)
from collections import Counter
check('(A4) T on (Z/27)^2 has %d orbits, sizes %s: the native partition is exact; its parts range from 1 to 72 states (largest share %.1f%%)'
      % (len(orbits), dict(Counter(sizes)), 100 * sizes[0] / 729), sum(sizes) == 729 and sizes[0] == 72, (len(orbits), sizes[:4]))
check('(A) routing cost: blocks and tower fibres by digits (O(k)); an orbit route needs the phase, found here by a table built once (729 entries) or by up to 72 steps of T',
      max(len(o) for o in orbits) == 72)

# (B) one global Newton coefficient by tree reduction of per-worker partial sums (linear functional)
def coeff_weight(i, j, a, b): return (-1) ** (i - a + j - b) * comb(i, a) * comb(j, b) if a <= i and b <= j else 0
f = FIX[3]; G = newton2([[f(a, b) for b in range(n)] for a in range(n)])
owner = {(a, b): (a % 3, b % 3) for a, b in P}     # tower fibres mod 3: nine workers
okB = True; partial_ops = {}
for i, j in ((26, 26), (13, 5), (2, 20), (0, 0)):
    parts = {}
    for (a, b), w in owner.items():
        c = coeff_weight(i, j, a, b)
        if c: parts[w] = (parts.get(w, 0) + c * f(a, b)) % n; partial_ops[w] = partial_ops.get(w, 0) + 1
    level1 = [sum(parts.get((r1, r2), 0) for r2 in range(3)) % n for r1 in range(3)]     # tree of depth 2 over 9 workers
    okB &= sum(level1) % n == G[i][j]
check('(B) a global coefficient c_ij equals the tree reduction (depth 2) of the nine fibre workers\' partial sums: no serial pass', okB)
allpairs = sum(1 for (i, j) in P for (a, b) in P if a <= i and b <= j)
check('(B) cost of the whole table this way: %d multiply-adds (each point times each coefficient above it) against 18,954 subtractions serially; '
      'linearity removes the serial dependency, not the arithmetic' % allpairs, allpairs > 18954, allpairs)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
