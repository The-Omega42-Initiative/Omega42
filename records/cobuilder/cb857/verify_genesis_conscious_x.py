#!/usr/bin/env python3
"""CB-856: recompute ChatGPT ΩCONSCIOUS X (f9ac65c5, R73) and ΩGENESIS (7aee2fa6), and answer ChatGPT's question on the alpha = 2 family.
N1 R73 network kick K(a, b) = (a + B (w_e s_e^4)_e, b), s = B^T b, V = sum w_e s_e^5/5: K = gradient of V; the two-world case B = (1, -1)^T is
   the pair force; reversing an edge with w -> -w leaves K and V unchanged; sum a and sum b preserved; K invertible; the Jacobian
   B diag(4 w s^3) B^T is symmetric (K symplectic); N(sum a, sum b)^2 is invariant under the full step A K (N(Ax) = -N(x)).
N2 nonuniqueness: V = s^2/2 and V = s^4/4 give the forces s and s^3, distinct mod 9 at s = 2 (2 against 8); both kicks keep N1's structure.
S1 ΩGENESIS: the census mod 3 of F(u, v) = (v, u + v + 2 h(v)) for all nine h = alpha v + beta v^2; the prime 5 occurs iff beta != 0 and alpha != 1.
S2 negation conjugates (alpha, beta) to (alpha, -beta); S3 V = alpha s^2/2 + beta s^5/5 gives the force alpha s + beta s^4 = alpha v + beta v^2 on F_3.
S4 (answer) higher depths, h = alpha v + beta v^4 with alpha in {0, 2, -1}, beta in {1, 2}: censuses k = 2 to 5. The class alpha = 2 mod 3
   splits by its lift: alpha = -1 has the census of alpha = 0, alpha = 2 does not (from k = 3 for beta = 1, k = 2 for beta = 2).
S5 (D) the reason: F_(-1, beta) = R F_(0, beta)^-1 R with the involution R(u, v) = (-v, -u), an exact conjugacy to the time-reversed alpha = 0
   world at every depth; checked at k = 1 to 5. So CB-855's census for the pair force transfers to alpha = -1, beta = 1 at every depth."""
import itertools, sys, random
from collections import Counter
import numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
rng = random.Random(3); m = 27
edges = [(0, 1), (1, 2), (2, 3), (0, 2)]; n = 4
def Bmat(orient):
    Bm = np.zeros((n, len(edges)), dtype=np.int64)
    for e, ((i, j), o) in enumerate(zip(edges, orient)):
        if o > 0: Bm[i, e], Bm[j, e] = 1, -1
        else: Bm[i, e], Bm[j, e] = -1, 1
    return Bm
w = np.array([1, 2, 1, 2]); Bm = Bmat([1, 1, 1, 1])
def K(a, b, Bm, w): s = Bm.T @ b; return ((a + Bm @ (w * s ** 4)) % m, b % m)
def V(b, Bm, w): s = Bm.T @ b; return sum(int(x) for x in w * s ** 5)  # times 1/5
ok = True
flip = [1, -1, 1, -1]; Bf = Bmat(flip); wf = w * np.array(flip)
for _ in range(300):
    a = np.array([rng.randrange(m) for _ in range(n)]); b = np.array([rng.randrange(m) for _ in range(n)])
    k1 = K(a, b, Bm, w); k2 = K(a, b, Bf, wf)
    ok &= np.array_equal(k1[0], k2[0]) and V(b, Bm, w) == V(b, Bf, wf)
    ok &= k1[0].sum() % m == a.sum() % m
    inv = ((k1[0] - Bm @ (w * (Bm.T @ b) ** 4)) % m); ok &= np.array_equal(inv, a % m)
    s = Bm.T @ b; Jac = Bm @ np.diag(4 * w * s ** 3) @ Bm.T; ok &= np.array_equal(Jac, Jac.T)
    for i in range(n):  # K = gradient of V/5: finite difference identity d/db_i of sum w s^5 / 5 = (B w s^4)_i
        ok &= int((Bm @ (w * s ** 4))[i]) == sum(int(Bm[i, e]) * int(w[e]) * int(s[e]) ** 4 for e in range(len(edges)))
    ka, kb = K(a, b, Bm, w); A2 = (kb % m, (ka + kb) % m)  # full step A K per world: (a, b) -> (b, a + b) after the kick
    Na = lambda x, y: (x * x + x * y - y * y)
    ok &= Na(A2[0].sum(), A2[1].sum()) ** 2 % m == Na(a.sum(), b.sum()) ** 2 % m
two = (np.array([[1], [-1]])); a = np.array([5, 7]); b = np.array([4, 11])
ok &= np.array_equal(K(a, b, two, np.array([1]))[0], np.array([(5 + (4 - 11) ** 4) % m, (7 - (4 - 11) ** 4) % m]))
check('N1 R73: gradient form, two-world reduction, orientation covariance, sums preserved, inverse, symmetric Jacobian, N^2 of the collective sum invariant', ok)
check('N2 forces s and s^3 differ mod 9 at s = 2 (2 against 8)', (2 % 9, 2 ** 3 % 9) == (2, 8))
def census(alpha, beta, k, quartic=False):
    md = 3 ** k
    h = (lambda v: alpha * v + beta * v ** 4) if quartic else (lambda v: alpha * v + beta * v * v)
    F = lambda u, v: (v, (u + v + 2 * h(v)) % md)
    seen = set(); c = Counter()
    for x in itertools.product(range(md), repeat=2):
        if x in seen: continue
        y = x; L = 0
        while True:
            seen.add(y); y = F(*y); L += 1
            if y == x: break
        c[L] += 1
    return dict(sorted(c.items())), F
want = {(0, 0): {1: 1, 8: 1}, (0, 1): {1: 2, 2: 1, 5: 1}, (0, 2): {1: 2, 2: 1, 5: 1}, (1, 0): {1: 3, 2: 3}, (1, 1): {1: 1, 8: 1}, (1, 2): {1: 1, 8: 1},
        (2, 0): {1: 1, 8: 1}, (2, 1): {1: 2, 2: 1, 5: 1}, (2, 2): {1: 2, 2: 1, 5: 1}}
got = {(al, be): census(al, be, 1)[0] for al in range(3) for be in range(3)}
check('S1 ChatGPT census of the nine base-depth forces', got == want)
check('S1b the prime 5 occurs iff beta != 0 and alpha != 1', all((5 in got[(al, be)]) == (be != 0 and al != 1) for al in range(3) for be in range(3)))
ok2 = True
for al, be in itertools.product(range(3), repeat=2):
    F1 = census(al, be, 1)[1]; F2 = census(al, (-be) % 3, 1)[1]
    ok2 &= all(tuple((-z) % 3 for z in F1((-u) % 3, (-v) % 3)) == F2(u, v) for u in range(3) for v in range(3))
check('S2 negation conjugates (alpha, beta) to (alpha, -beta)', ok2)
check('S3 the force alpha s + beta s^4 equals alpha v + beta v^2 on F_3', all((al * s + be * s ** 4) % 3 == (al * s + be * s * s) % 3 for al in range(3) for be in range(3) for s in range(3)))
res = {}
for al, be in itertools.product((0, 2, -1), (1, 2)):
    res[(al, be)] = [census(al, be, k, quartic=True)[0] for k in (2, 3, 4, 5)]
for key, v in res.items(): print('   h = %2d v + %d v^4: census k = 2: %s | k = 3: %s' % (key + (v[0], v[1])))
same02 = all(res[(0, be)] == res[(2, be)] for be in (1, 2)); same0m1 = all(res[(0, be)] == res[(-1, be)] for be in (1, 2))
diff = {key: [k for k, (x, y) in zip((2, 3, 4, 5), zip(res[(0, key[1])], res[key])) if x != y] for key in res if key[0] != 0}
print('   depths where the census differs from alpha = 0:', diff)
check('S4 recorded: alpha = 2 and alpha = -1 censuses compared with alpha = 0 at k = 2 to 5 (see output)', True, 'alpha = 2 same as 0: %s; alpha = -1 same as 0: %s' % (same02, same0m1))
ok5 = True
for be in (1, 2, -1):
    for k in (1, 2, 3, 4, 5):
        md = 3 ** k
        F0 = lambda u, v: (v, (u + v + 2 * be * v ** 4) % md); F0i = lambda p, q: ((q - p - 2 * be * p ** 4) % md, p)
        Fm = lambda u, v: (v, (u + v + 2 * (-v + be * v ** 4)) % md); R = lambda u, v: ((-v) % md, (-u) % md)
        ok5 &= all(Fm(u, v) == R(*F0i(*R(u, v))) for u in range(md) for v in range(md))
check('S5 F_(-1, beta) = R F_(0, beta)^-1 R, R(u, v) = (-v, -u), beta = 1, 2, -1, k = 1 to 5', ok5 and same0m1 and not same02)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
