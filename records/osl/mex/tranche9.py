"""Verification, tranche 9: Domain Zero XI-XV (proposal/instruments-of-being fc6b774). Independent reimplementation;
ChatGPT's own certificates osl_sector_transition.py and osl_reciprocal_control.py were also run and print the reported counts."""
import itertools, math, numpy as np
from collections import Counter
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
A = np.array([[0, 1], [1, 1]])
# XI: real symmetric M with A^T M A = +-M
def solve(sign):
    rows = []
    for (i, j) in ((0, 0), (0, 1), (1, 1)):
        r = []
        for (a, b) in ((0, 0), (0, 1), (1, 1)):
            M = np.zeros((2, 2)); M[a, b] = M[b, a] = 1
            r.append((A.T @ M @ A - sign * M)[i, j])
        rows.append(r)
    return 3 - np.linalg.matrix_rank(np.array(rows, dtype=float))
Q = np.array([[2, 1], [1, -2]])
rep('XI', 'A^T M A = M has only M = 0; A^T M A = -M is spanned by [[2,1],[1,-2]]', ok_(solve(1) == 0 and solve(-1) == 1 and (A.T @ Q @ A == -Q).all()), 'kernels of dimension %d and %d' % (solve(1), solve(-1)))
pts = list(itertools.product(range(3), repeat=3)); idx = {p: i for i, p in enumerate(pts)}
P = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
def E(k, h): return (k @ k) * np.trace(h @ h) - 2 * (h @ k) @ (h @ k) + 2 * np.trace(h) * (k @ h @ k) - (k @ k) * np.trace(h) ** 2
rng = np.random.default_rng(0); okE = True
for p in pts:
    k = np.array([math.sqrt(3) / 2 * ((c + 1) % 3 - 1) for c in p]); h = rng.normal(size=(3, 3)); h = h + h.T
    okE &= np.isclose(E(P @ k, P @ h @ P.T), E(k, h))
fixed = sum(1 for p in pts if tuple(P @ np.array(p) % 3) == p)
rep('XI', 'E(Pk, PhP^T) = E(k, h) for the cyclic coordinate permutation P; 3 fixed momentum labels and 8 three-cycles', ok_(okE and fixed == 3 and (27 - fixed) // 3 == 8), 'E is O(3)-invariant, so any permutation of axes preserves it')
# XII: R_k kills gauge; J histograms
okR = True
for p in pts:
    k = np.array([(c + 1) % 3 - 1 for c in p], dtype=float)
    for v in np.eye(3):
        g = np.outer(k, v) + np.outer(v, k); okR &= abs((k @ k) * np.trace(g) - k @ g @ k) < 1e-12
N = lambda a, b, q: (a * a + a * b - b * b) % q
h3 = Counter(int(N(a, b, 3) ** 2 % 3) for a, b in itertools.product(range(3), repeat=2))
h9 = Counter(int(N(a, b, 9) ** 2 % 9) for a, b in itertools.product(range(9), repeat=2))
rep('XII', 'R_k(h) = |k|^2 tr h - k^T h k vanishes on k v^T + v k^T; squared norm mod 3 has histogram 0:1, 1:8; mod 9: 0:9, 1:24, 4:24, 7:24; both recurrence-invariant',
    ok_(okR and dict(h3) == {0: 1, 1: 8} and dict(h9) == {0: 9, 1: 24, 4: 24, 7: 24} and all(N(b, (a + b) % 9, 9) ** 2 % 9 == N(a, b, 9) ** 2 % 9 for a, b in itertools.product(range(9), repeat=2))), 'N changes sign under the law, so N^2 is invariant')
# XIII: the centered Laplacian stencil
def sh(i, s):
    M = np.zeros((27, 27))
    for p in pts:
        q = list(p); q[i] = (q[i] + s) % 3; M[idx[p], idx[tuple(q)]] = 1
    return M
D = [(sh(i, 1) - sh(i, -1)) / 2 for i in range(3)]; L = -sum(d @ d for d in D)
col = L[:, 0]; nb = [idx[p] for p in pts if sum(1 for c in p if c) == 1]
rep('XIII', 'L = -sum D_i^2 has rank 26; L delta_0 = 1.5 at the origin, -0.25 at the six axis neighbours, 0 elsewhere; on length 3 it is a quarter of the nearest-neighbour Laplacian',
    ok_(np.linalg.matrix_rank(L) == 26 and np.isclose(col[0], 1.5) and all(np.isclose(col[i], -.25) for i in nb) and np.isclose(np.abs(col).sum(), 1.5 + 6 * .25)), 'on Z/3 the centered second difference reaches only the two other points of each axis line')
# XIV: pair shear F(a,b) = (a+s, b-s), s = a+b, on W_1 pairs
S = list(itertools.product(range(3), repeat=2))
add = lambda a, b: tuple((x + y) % 3 for x, y in zip(a, b)); neg = lambda a: tuple(-x % 3 for x in a)
T = lambda d: (d[1], (d[0] + d[1]) % 3)
def F(a, b): s = add(a, b); return add(a, s), add(b, neg(s))
Pairs = list(itertools.product(S, repeat=2))
J = lambda d: int(d != (0, 0))
cnt = Counter((J(a) + J(b), J(F(a, b)[0]) + J(F(a, b)[1])) for a, b in Pairs)
ok14 = len({F(a, b) for a, b in Pairs}) == 81 and all(F(*F(*F(a, b))) == (a, b) for a, b in Pairs) and all(add(*F(a, b)) == add(a, b) for a, b in Pairs) and all(F(T(a), T(b)) == tuple(map(T, F(a, b))) for a, b in Pairs)
rep('XIV', 'F is a bijection of order 3 on the 81 pairs, conserves a + b, commutes with T; activity transitions (0,0):1, (1,1):8, (1,2):8, (2,1):8, (2,2):56', ok_(ok14 and dict(cnt) == {(0, 0): 1, (1, 1): 8, (1, 2): 8, (2, 1): 8, (2, 2): 56}),
    'F is the linear map (a, b) -> (2a + b, -a); its matrix [[2,1],[-1,0]] is unipotent over F_3, (M - I)^2 = 0, so M^3 = I')
# XV: reversible feedback with control register c
def Fp(p, c):
    for _ in range(c % 3): p = F(*p)
    return p
Rc = lambda p: J(p[0]) - J(p[1])
fwd = lambda p, c: (Fp(p, (c + Rc(p)) % 3), (c + Rc(p)) % 3)
def inv(p, c):
    q = Fp(p, -c % 3); return q, (c - Rc(q)) % 3
X = [(p, c) for p in Pairs for c in range(3)]
img = {fwd(*x) for x in X}
naive = {Fp(p, 1 if Rc(p) >= 0 else 2) for p in Pairs}
changes = sum(1 for p, c in X if (J(p[0]), J(p[1])) != (J(fwd(p, c)[0][0]), J(fwd(p, c)[0][1])))
rep('XV', 'naive curvature-sign selection has only 73 outputs; with a control register c the update is a bijection of 243 states, inverted exactly, T-equivariant; 48 states change activity pattern',
    ok_(len(naive) == 73 and len(img) == 243 and all(inv(*fwd(*x)) == x for x in X) and all(fwd(tuple(map(T, p)), c) == (tuple(map(T, fwd(p, c)[0])), fwd(p, c)[1]) for p, c in X) and changes == 48),
    'reversibility comes from storing the control, the standard construction for reversible feedback (Toffoli/Bennett); naive selector outputs %d' % len(naive))
for r in out: print(' | '.join(r))
print('TRANCHE 9: %d entries; ACCEPTED %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'DECLINED' for r in out)))
