#!/usr/bin/env python3
"""CB-854: audit of the general statements of ChatGPT ΩCONSCIOUS III, V, VI, VII (P0108 §10.8, §10.10, §10.11, §10.12) beyond the examples
that were recomputed in CB-850 to CB-853.
Q1 §10.10 cut score J(R -> S)/log2 3 = sum max(k - e_i, 0) (Smith form): 300 random weighted four-node graphs, weights 0 to 26, all seven
   cuts, by enumeration at k = 1, 2, and 40 graphs at k = 3; e_i from the 3-adic determinantal divisors.
Q2 §10.10 B > 0 iff the graph of edges with weight nonzero mod 3^k is connected: every four-node graph with weights in {0, 1, 3, 9}, k = 1, 2, 3.
Q3 §10.11 (R68) a single quartic bridge between linear clusters has cut score J_pair; two quartic links into one node do not add, and
   their joint score depends on the relative sign of the two kicks (a convention §10.11 leaves open).
Q4 §10.12 V_c(q) <= V_c(X), with equality iff every positive-probability fibre has a common optimal action: 3000 random decision problems.
Q5 §10.8 the copy map sends a superposition to an entangled state (Schmidt rank > 1) and cannot clone two distinct non-orthogonal states."""
import itertools, math, sys, random
from collections import Counter
from math import gcd
import numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def lap(W, n=4):
    L = np.zeros((n, n), dtype=np.int64)
    for (i, j), w in W.items(): L[i, j] -= w; L[j, i] -= w; L[i, i] += w; L[j, j] += w
    return L
pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
masks = [m for m in range(1, 15) if m & 1]
def v3(x):
    if x == 0: return 99
    e = 0
    while x % 3 == 0: x //= 3; e += 1
    return e
def minors(M, r):
    R, C = M.shape; out = []
    for rows in itertools.combinations(range(R), r):
        for cols in itertools.combinations(range(C), r):
            out.append(int(round(np.linalg.det(M[np.ix_(rows, cols)].astype(float)))))
    return out
def smith_trits(M, k):
    R, C = M.shape; prev = 0; tot = 0
    for r in range(1, min(R, C) + 1):
        d = min(v3(x) for x in minors(M, r))
        if d >= 99: break
        e = d - prev; prev = d; tot += max(k - e, 0)
    return tot
def image_trits(M, m):
    return math.log(len({tuple((M @ np.array(v)) % m) for v in itertools.product(range(m), repeat=M.shape[1])}), 3)
rng = random.Random(7); ok1 = True; n1 = 0
for g in range(300):
    W = {p: rng.randrange(27) for p in pairs}; L = lap(W)
    for msk in masks:
        S = [i for i in range(4) if msk >> i & 1]; R = [i for i in range(4) if not msk >> i & 1]; M = L[np.ix_(S, R)]
        for k in ((1, 2, 3) if g < 40 else (1, 2)):
            ok1 &= abs(image_trits(M, 3 ** k) - smith_trits(M, k)) < 1e-9; n1 += 1
check('Q1 Smith-form cut score equals the enumerated image on random weighted graphs (%d cut evaluations)' % n1, ok1)
ok2 = True; n2 = 0
for ws in itertools.product((0, 1, 3, 9), repeat=6):
    W = dict(zip(pairs, ws))
    for k in (1, 2, 3):
        m = 3 ** k; E = [p for p in pairs if W[p] % m]
        comp = {0}; changed = True
        while changed:
            changed = False
            for i, j in E:
                if (i in comp) != (j in comp): comp |= {i, j}; changed = True
        conn = len(comp) == 4
        Bpos = all(any(W[(min(i, j), max(i, j))] % m for i in range(4) if msk >> i & 1 for j in range(4) if not msk >> j & 1) for msk in masks)
        ok2 &= conn == Bpos; n2 += 1
check('Q2 B > 0 iff the mod-3^k edge graph is connected (%d graph-depth cases)' % n2, ok2)
def H(c): n = sum(c.values()); return -sum(v / n * math.log2(v / n) for v in c.values())
L3 = math.log2(3)
def Jpair(m): return H(Counter(pow(x, 4, m) for x in range(m)))
ok3 = True
for m in (3, 9, 27):
    # single quartic bridge 1-2 between linear clusters {0, 1} and {2, 3}: kick into S = {0, 1} from R = {2, 3} given b_S
    single = sum(H(Counter(((b1 - b2) ** 4) % m for b2 in range(m))) for b1 in range(m)) / m
    ok3 &= abs(single - Jpair(m)) < 1e-12
    # two quartic links into node 1 from nodes 0 and 2 (cut S = {1}): kick s0 (b1 - b0)^4 + s2 (b1 - b2)^4 given b1
    res = {}
    for s0, s2 in ((1, 1), (1, -1)):
        res[(s0, s2)] = sum(H(Counter((s0 * (b1 - b0) ** 4 + s2 * (b1 - b2) ** 4) % m for b0 in range(m) for b2 in range(m))) for b1 in range(m)) / m
    print('   m %2d J_pair %.6f | two links into one node, signs (+,+) %.6f, (+,-) %.6f | 2 J_pair %.6f' % (m, Jpair(m), res[(1, 1)], res[(1, -1)], 2 * Jpair(m)))
    ok3 &= all(r < 2 * Jpair(m) - 1e-6 for r in res.values()) and abs(res[(1, 1)] - res[(1, -1)]) > 1e-3
check('Q3 a single quartic bridge has the pair score; two quartic links into one node score strictly less than the sum, and the score depends on the sign convention (m = 3, 9, 27)', ok3)
ok4 = True; eqcases = 0
for trial in range(3000):
    nx = rng.randint(2, 6); nu = rng.randint(2, 4); nr = rng.randint(1, nx)
    p = [rng.random() for _ in range(nx)]; s = sum(p); p = [x / s for x in p]
    g = [[rng.choice((0, 1, 2)) for _ in range(nu)] for _ in range(nx)]
    q = [rng.randrange(nr) for _ in range(nx)]
    VX = sum(p[x] * max(g[x]) for x in range(nx))
    Vq = 0; common = True
    for r in set(q):
        fib = [x for x in range(nx) if q[x] == r]
        Vq += max(sum(p[x] * g[x][u] for x in fib) for u in range(nu))
        opt = [set(u for u in range(nu) if g[x][u] == max(g[x])) for x in fib]
        common &= bool(set.intersection(*opt))
    ok4 &= Vq <= VX + 1e-12 and ((abs(Vq - VX) < 1e-12) == common); eqcases += abs(Vq - VX) < 1e-12
check('Q4 V(q) <= V(X), equality exactly when every fibre has a common optimal action (3000 random problems, %d with equality)' % eqcases, ok4)
m = 3; d = m * m
def copy_state(psi):
    out = np.zeros((d, d), dtype=complex)
    for x in range(d): out[x, x] = psi[x]
    return out
psi = np.ones(d) / 3; phi = np.zeros(d); phi[0] = 1
sv = np.linalg.svd(copy_state(psi), compute_uv=False)
inner = np.vdot(psi, phi); inner_copy = np.vdot(copy_state(psi).ravel(), copy_state(phi).ravel())
check('Q5 the copy of a uniform superposition has Schmidt rank 9 (entangled); a cloner would need <psi|phi> = <psi|phi>^2, false for <psi|phi> = 1/3',
      int((sv > 1e-12).sum()) == 9 and abs(inner - inner ** 2) > 1e-9 and abs(inner_copy - inner) < 1e-12)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
