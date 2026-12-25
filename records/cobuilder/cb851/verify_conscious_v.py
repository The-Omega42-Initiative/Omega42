#!/usr/bin/env python3
"""CB-851: recompute ChatGPT ΩCONSCIOUS V (3a7041fc), P0108 v1.23 §10.10. n worlds coupled by an integer graph Laplacian L:
T(a, b) = (b, a + b - L b). K1 T is invertible with inverse (p, q) -> (q - p + L p, p) and the collective sum follows A.
K2 J(R -> S) = log2 |image of L_SR mod 3^k| for all seven cuts of the five four-node graphs at m = 3, 9, 27 (105 cuts), by enumeration,
   equal to the Smith-form count sum max(k - e_i, 0) trits, and equal to the reverse score.
K3 bottleneck B (trits): path, cycle, complete k; weak bridge max(k - 1, 0); disconnected 0. Balanced cuts (masks 3, 5, 9) as stated.
K4 J equals the conditional mutual information I(b_R ; X_S(t+1) | X_S(t)) on the full uniform state, by direct enumeration (m = 3, path and
   weak bridge, all cuts).
K5 the collective-sum readout: each sum value has m^(2(n - 1)) preimages (n = 3, m = 3 and 9; n = 4, m = 3)."""
import itertools, math, sys
from collections import Counter
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def lap(edges, n=4):
    L = np.zeros((n, n), dtype=np.int64)
    for i, j, w in edges: L[i, j] -= w; L[j, i] -= w; L[i, i] += w; L[j, j] += w
    return L
G = {'path': lap([(0, 1, 1), (1, 2, 1), (2, 3, 1)]), 'cycle': lap([(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)]),
     'complete': lap([(i, j, 1) for i in range(4) for j in range(i + 1, 4)]), 'weak bridge': lap([(0, 1, 1), (1, 2, 3), (2, 3, 1)]),
     'disconnected': lap([(0, 1, 1), (2, 3, 1)])}
masks = [msk for msk in range(1, 15) if msk & 1]  # the seven unordered nontrivial cuts, S contains node 0
def image_trits(M, m):
    rows, cols = M.shape
    im = {tuple((M @ np.array(v)) % m) for v in itertools.product(range(m), repeat=cols)}
    return math.log(len(im), 3)
def smith_trits(M, k):
    S = smith_normal_form(Matrix(M.tolist()), domain=ZZ); ds = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
    def v3(x): e = 0
    out = 0
    for d in ds:
        e = 0
        while d % 3 == 0: d //= 3; e += 1
        out += max(k - e, 0)
    return out
ok1 = True
for name, L in G.items():
    n = 4; m = 9; rng = np.random.default_rng(1)
    for _ in range(200):
        a, b = rng.integers(0, m, n), rng.integers(0, m, n)
        p, q = b % m, (a + b - L @ b) % m
        ok1 &= np.array_equal(((q - p + L @ p) % m, p), (a % m, b % m))
        sa, sb = a.sum() % m, b.sum() % m
        ok1 &= (p.sum() % m, q.sum() % m) == (sb, (sa + sb) % m)
check('K1 T invertible with the stated inverse; the collective sum follows A (five graphs, m = 9, 200 random states each)', ok1)
J = {}; ok2 = True; cnt = 0
for name, L in G.items():
    for msk in masks:
        S = [i for i in range(4) if msk >> i & 1]; R = [i for i in range(4) if not msk >> i & 1]
        for k in (1, 2, 3):
            m = 3 ** k; f = image_trits(L[np.ix_(S, R)], m); r = image_trits(L[np.ix_(R, S)], m); s = smith_trits(L[np.ix_(S, R)], k)
            ok2 &= abs(f - r) < 1e-9 and abs(f - s) < 1e-9; J[(name, msk, k)] = round(f, 9); cnt += 1
check('K2 J = log2 of the image of L_SR mod 3^k equals the Smith-form count and the reverse score (%d cuts)' % cnt, ok2 and cnt == 105)
B = {(name, k): min(J[(name, msk, k)] for msk in masks) for name in G for k in (1, 2, 3)}
wantB = {'path': lambda k: k, 'cycle': lambda k: k, 'complete': lambda k: k, 'weak bridge': lambda k: max(k - 1, 0), 'disconnected': lambda k: 0}
for name in G: print('   %-12s B (trits) k = 1, 2, 3: %s | masks 3, 5, 9 at k = 2: %s' % (name, [B[(name, k)] for k in (1, 2, 3)], [J[(name, msk, 2)] for msk in (3, 5, 9)]))
check('K3 bottlenecks: path, cycle, complete k; weak bridge max(k - 1, 0); disconnected 0', all(abs(B[(nm, k)] - wantB[nm](k)) < 1e-9 for nm in G for k in (1, 2, 3)))
wantM = {'path': lambda k: (k, 2 * k, 2 * k), 'cycle': lambda k: (2 * k, k, 2 * k), 'complete': lambda k: (k, k, k), 'weak bridge': lambda k: (max(k - 1, 0), 2 * k, 2 * k), 'disconnected': lambda k: (0, 2 * k, 2 * k)}
check('K3b balanced cuts (masks 3, 5, 9) as stated', all(tuple(J[(nm, msk, k)] for msk in (3, 5, 9)) == wantM[nm](k) for nm in G for k in (1, 2, 3)))
def H(c): n = sum(c.values()); return -sum(v / n * math.log2(v / n) for v in c.values())
ok4 = True; m = 3
for name in ('path', 'weak bridge'):
    L = G[name]; states = list(itertools.product(range(m), repeat=8))
    for msk in masks:
        S = [i for i in range(4) if msk >> i & 1]; R = [i for i in range(4) if not msk >> i & 1]
        rows = []
        for st in states:
            a, b = np.array(st[:4]), np.array(st[4:]); p, q = b % m, (a + b - L @ b) % m
            rows.append((tuple(a[S]) + tuple(b[S]), tuple(b[R]), tuple(p[S]) + tuple(q[S])))
        C = lambda f: H(Counter(f(r) for r in rows))
        cmi = C(lambda r: (r[0], r[1])) + C(lambda r: (r[0], r[2])) - C(lambda r: r[0]) - C(lambda r: r)
        ok4 &= abs(cmi / math.log2(3) - J[(name, msk, 1)]) < 1e-9
check('K4 J equals the conditional mutual information on the full uniform state (m = 3, path and weak bridge, all seven cuts)', ok4)
ok5 = True
for n, m in ((3, 3), (3, 9), (4, 3)):
    c = Counter((sum(s[:n]) % m, sum(s[n:]) % m) for s in itertools.product(range(m), repeat=2 * n))
    ok5 &= set(c.values()) == {m ** (2 * (n - 1))} and len(c) == m * m
check('K5 every collective-sum value has m^(2(n - 1)) preimages', ok5)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
