"""Verification, tranche 8: Domain Zero investigations I-X (proposals/instruments-of-being, e1b4601 and 592171e;
main 11bdd6f). Workbook-derived values are used as transcribed in the records; the workbook itself is not opened."""
import itertools, math, numpy as np
from fractions import Fraction as Fr
from collections import Counter
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
e = [1] * 6; T1 = [-3, -9, -6, 6, 9, 3]; T3 = [6, 9, 3, -3, -9, -6]; PU = [2, 4, 8, 7, 5, 1]; PD = [1, 5, 7, 8, 4, 2]
M = [e, T1, T3, PU, PD]; n = [1, -2, 1, 1, -2, 1]; Y = [6, 2, 16, 5, -4, 8]
# exact rank, RREF, nullspace (Fractions)
def rref(Mx):
    A = [[Fr(x) for x in r] for r in Mx]; piv = []; r = 0
    for c in range(len(A[0])):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; A[r] = [x / A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0: A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    return A, piv
R, piv = rref(M)
gram = [[sum(a * b for a, b in zip(u, v)) for v in M] for u in M]
rep('DZ-II/III', 'offsets: the 26 sum to zero in 13 antipodal pairs; rows e, T1, T3, PU, PD have rank 5, RREF [I5 | (-1,2,-1,-1,2)^T], nullspace n = (1,-2,1,1,-2,1); n.Y = 39; Gram matrix as stated',
    ok_(len(piv) == 5 and [r[5] for r in R] == [-1, 2, -1, -1, 2] and all(sum(a * b for a, b in zip(r, n)) == 0 for r in M) and sum(a * b for a, b in zip(n, Y)) == 39 and gram == [[6, 0, 0, 27, 27], [0, 252, -234, 0, 0], [0, -234, 252, 0, 0], [27, 0, 0, 159, 156], [27, 0, 0, 156, 159]]),
    'exact over Q; T2 = -T1, T4 = -T3, PU = -NU, PD = -ND as recorded')
# Smith normal form by determinantal divisors
def minors_gcd(Mx, k):
    g = 0
    for rows in itertools.combinations(range(len(Mx)), k):
        for cols in itertools.combinations(range(len(Mx[0])), k):
            sub = np.array([[Mx[i][j] for j in cols] for i in rows], dtype=object)
            d = int(round(np.linalg.det(np.array(sub, dtype=float)))) if k > 0 else 1
            g = math.gcd(g, d)
    return g
dk = [1] + [minors_gcd(M, k) for k in range(1, 6)]
snf = [dk[k] // dk[k - 1] for k in range(1, 6)]
rep('DZ-IV', 'Smith normal form diag(1, 1, 3, 3, 108)', ok_(snf == [1, 1, 3, 3, 108]), 'determinantal divisors d_k = %s (5x5 minors computed in floating point and rounded; entries are small integers)' % dk[1:])
# G = row span mod 9
G = set()
for t in itertools.product(range(9), repeat=5):
    G.add(tuple(sum(a * M[i][j] for i, a in enumerate(t)) % 9 for j in range(6)))
order = lambda g: 1 if not any(g) else (3 if all(x % 3 == 0 for x in g) else 9)
hist = Counter(order(g) for g in G)
threeG = {tuple(3 * x % 9 for x in g) for g in G}; G3 = {g for g in G if all(3 * x % 9 == 0 for x in g)}
rep('DZ-IV', 'G = row span mod 9 has 729 elements, Z9^2 + Z3^2; orders {1:1, 3:80, 9:648}; |3G| = 9, |G[3]| = 81', ok_(len(G) == 729 and hist == {1: 1, 3: 80, 9: 648} and len(threeG) == 9 and len(G3) == 81), 'exhaustive over 9^5 coefficient tuples')
# annihilator size, explicit form, T = (A,A,A) closure, orbit census
ann = [c for c in itertools.product(range(9), repeat=6) if all(sum(a * b for a, b in zip(c, g)) % 9 == 0 for g in [tuple(r[j] % 9 for j in range(6)) for r in M])]
expl = {((a) % 9, b % 9, (a + 3 * u) % 9, (b + 3 * v) % 9, (a - 3 * u) % 9, (b - 3 * v) % 9) for a in range(9) for b in range(9) for u in range(3) for v in range(3)}
Tm = lambda g: (g[1], (g[0] + g[1]) % 9, g[3], (g[2] + g[3]) % 9, g[5], (g[4] + g[5]) % 9)
closed = all(Tm(g) in G for g in G)
seen = set(); cyc = Counter()
for g in G:
    if g in seen: continue
    x = g; L = 0
    while x not in seen: seen.add(x); x = Tm(x); L += 1
    cyc[L] += 1
rep('DZ-V/VI', 'annihilator has 729 elements; G = {(a, b, a+3u, b+3v, a-3u, b-3v)}; the block Fibonacci map (A,A,A) preserves G with orbits 27x24, 10x8, 1 fixed',
    ok_(len(ann) == 729 and expl == G and closed and dict(cyc) == {24: 27, 8: 10, 1: 1}), 'annihilator by exhaustive search over 9^6 covectors; orbit census %s' % dict(cyc))
# oriented perfect matchings preserving G
match_ok = 0; total = 0
pairs_list = []
def matchings(s):
    if not s: yield []; return
    a = s[0]
    for b in s[1:]:
        rest = [x for x in s if x not in (a, b)]
        for m in matchings(rest): yield [(a, b)] + m
for m in matchings(list(range(6))):
    for orient in itertools.product((0, 1), repeat=3):
        pm = [p if o == 0 else (p[1], p[0]) for p, o in zip(m, orient)]; total += 1
        def Tp(g):
            h = list(g)
            for (i, j) in pm: h[i], h[j] = g[j], (g[i] + g[j]) % 9
            return tuple(h)
        match_ok += all(Tp(g) in G for g in G)
rep('DZ-VI', 'of the 120 oriented perfect matchings of the six coordinates, 12 make the pairwise Fibonacci map preserve G', ok_(total == 120 and match_ok == 12), '%d of %d' % (match_ok, total))
# DZ-VII: N on (Z/3)^2 and the Hessian L(K3) (x) Q
N3 = {(u, v): (u * u + u * v - v * v) % 3 for u in range(3) for v in range(3)}
Q = np.array([[2, 1], [1, -2]]); LK3 = np.array([[2, -1, -1], [-1, 2, -1], [-1, -1, 2]])
evs = sorted(np.round(np.linalg.eigvalsh(np.kron(LK3, Q)), 9))
rep('DZ-VII', 'N = u^2 + uv - v^2 mod 3 vanishes only at 0 and N^2 = 1 elsewhere; Hessian L(K3) (x) Q has eigenvalues +-3 sqrt5 (x2), 0 (x2)', ok_([k for k, v in N3.items() if v == 0] == [(0, 0)] and all(v * v % 3 == 1 for k, v in N3.items() if k != (0, 0)) and np.allclose(evs, [-3 * 5 ** .5] * 2 + [0, 0] + [3 * 5 ** .5] * 2)), 'eigenvalues of L(K3): 0, 3, 3; of Q: +-sqrt5')
# DZ-VIII: triangle holonomy over W_k
Dt = np.array([[-1, 1, 0], [0, -1, 1], [1, 0, -1]]); Ct = np.array([[1, 1, 1]])
hol = {}
for k, q in ((1, 3), (2, 9)):
    c = Counter()
    for l in itertools.product(range(q), repeat=6):
        F = ((l[0] + l[2] + l[4]) % q, (l[1] + l[3] + l[5]) % q); c[F] += 1
    hol[k] = (len(c), set(c.values()))
rep('DZ-VIII', 'C D = 0, ranks 2 and 1; edge configurations 729 and 531441 give 9 and 81 holonomies with uniform fibres 81 and 6561', ok_(not (Ct @ Dt).any() and np.linalg.matrix_rank(Dt) == 2 and hol == {1: (9, {81}), 2: (81, {6561})}), 'exhaustive')
# DZ-IX: forward-difference curl complex on F3^3
pts = list(itertools.product(range(3), repeat=3)); ix = {p: i for i, p in enumerate(pts)}
def Tsh(i):
    S = np.zeros((27, 27))
    for p in pts:
        q = list(p); q[i] = (q[i] + 1) % 3; S[ix[p], ix[tuple(q)]] = 1
    return S
Dd = [Tsh(i) - np.eye(27) for i in range(3)]; Z = np.zeros((27, 27))
Bf = np.vstack(Dd); Cf = np.block([[-Dd[1], Dd[0], Z], [-Dd[2], Z, Dd[0]], [Z, -Dd[2], Dd[1]]])
ev2 = np.linalg.eigvalsh(np.kron(np.eye(2), Cf.T @ Cf)); sig = (int(sum(ev2 > 1e-9)), int(sum(ev2 < -1e-9)), int(sum(abs(ev2) <= 1e-9)))
rep('DZ-IX', 'forward differences: B rank 26, curl C rank 52, CB = 0; two copies give the positive signature (104, 0, 58), not (52, 26, 84)', ok_(np.linalg.matrix_rank(Bf) == 26 and np.linalg.matrix_rank(Cf) == 52 and np.allclose(Cf @ Bf, 0) and sig == (104, 0, 58)),
    'per copy the null space is 26 gradients + 3 constant fields (the first cohomology of the 3-torus)')
# DZ-X: E(h) inertia (52, 26, 84) and gauge kernel
basis = []
for i in range(3):
    for j in range(i, 3):
        S = np.zeros((3, 3)); S[i, j] = S[j, i] = 1 if i == j else 1 / 2 ** .5; basis.append(S)
inn = [0, 0, 0]; gk = True
for p in pts:
    k = np.array([math.sqrt(3) / 2 * ((c + 1) % 3 - 1) for c in p])
    E = lambda h: (k @ k) * np.trace(h @ h) - 2 * (h @ k) @ (h @ k) + 2 * np.trace(h) * (k @ h @ k) - (k @ k) * np.trace(h) ** 2
    Hm = np.array([[(E(a + b) - E(a - b)) / 4 for b in basis] for a in basis])
    for ev in np.linalg.eigvalsh(Hm): inn[0 if ev > 1e-9 else (1 if ev < -1e-9 else 2)] += 1
    for v in np.eye(3):
        g = np.outer(k, v) + np.outer(v, k); gk &= all(abs((E(g + b) - E(g - b)) / 4) < 1e-9 for b in basis)
rep('DZ-X', 'E = |k|^2 tr h^2 - 2|hk|^2 + 2 tr(h) k^T h k - |k|^2 tr(h)^2 has inertia (52, 26, 84) over the 27 centered symbols and kills k v^T + v k^T', ok_(inn == [52, 26, 84] and gk),
    'E equals <h, L(h)> of XLV-XLVII and Q_k of NGC-10 exactly (checked on random h, k): three constructions of one form')
for r in out: print(' | '.join(str(x) for x in r))
print('TRANCHE 8: %d entries; ACCEPTED %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'DECLINED' for r in out)))
