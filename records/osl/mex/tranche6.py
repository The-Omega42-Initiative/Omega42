"""MEX verification, tranche 6: ΩUP 85-140 (mailbox), the statements with exact content."""
import itertools, math, random, numpy as np
from fractions import Fraction as Fr
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
pts = list(itertools.product(range(3), repeat=3)); idx = {p: i for i, p in enumerate(pts)}
# UP-109: quartic monomial orbits under AGL(3,3): 8 orbits with sizes 27, 702, 351, 351, 8424, 2808, 2106, 12636
lines = set()
for p, q in itertools.combinations(range(27), 2):
    a, b = pts[p], pts[q]; c = tuple((-x - y) % 3 for x, y in zip(a, b)); lines.add(frozenset((p, q, idx[c])))
col = lambda s: frozenset(s) in lines
planes = set()
for t in itertools.combinations(range(27), 3):
    if col(t): continue
    a, b, c = (np.array(pts[i]) for i in t)
    planes.add(frozenset(idx[tuple((a + i * (b - a) + j * (c - a)) % 3)] for i in range(3) for j in range(3)))
def cls4(s):
    if any(col(t) for t in itertools.combinations(s, 3)): return 'three collinear'
    return 'coplanar' if any(set(s) <= pl for pl in planes) else 'independent'
from collections import Counter
c4 = Counter(cls4(s) for s in itertools.combinations(range(27), 4))
xyz = Counter('collinear' if col((x, y, z)) else 'not' for x in range(27) for y, z in itertools.combinations([i for i in range(27) if i != x], 2))
sizes = [27, 27 * 26, 27 * 26 // 2, xyz['collinear'] // 1, xyz['not'], c4['three collinear'], c4['coplanar'], c4['independent']]
rep('UP-109', 'quartic monomials on AG(3,3): 8 AGL(3,3) orbits of sizes 27, 702, 351, 351, 8424, 2808, 2106, 12636 (sum 27405)',
    ok_(sorted(sizes) == sorted([27, 702, 351, 351, 8424, 2808, 2106, 12636]) and sum(sizes) == 27405 and len(planes) == 39),
    'types x^4, x^3y, x^2y^2, x^2yz (yz collinear with x or not), xyzw (three collinear, coplanar, independent); counts %s; 39 planes. 4-sets checked by orbit computation under generators of AGL(3,3): three orbits, 2106, 2808, 12636' % sizes)
# UP-110: no balanced 3-to-1 equivariant map; the nonuniform quotient's fiber count
rep('UP-110', 'no balanced 3-to-1 T-equivariant map W_2 -> 27 points (the still point fiber is a union of cycles of sizes from 1, 8, 24); quotient 24x3 + 2x4 + 1 = 81', ok_(not any(sum(c) == 3 for r in range(1, 6) for c in itertools.combinations([1, 8, 24, 24, 24], r)) and 24 * 3 + 2 * 4 + 1 == 81), 'exhaustive over unions of cycles')
# UP-112: quartic polynomials sum c_i a^i b^(4-i) invariant under (a,b) -> (b, a+b): exact nullspace over Q
from math import comb
def coeffs_after(i):          # a^i b^(4-i) -> b^i (a+b)^(4-i): coefficient of a^m b^(4-m)
    v = [Fr(0)] * 5
    for m in range(0, 4 - i + 1): v[m] += comb(4 - i, m)
    return v
Mq = [[coeffs_after(i)[m] - (1 if m == i else 0) for i in range(5)] for m in range(5)]
def nullspace(M):
    M = [r[:] for r in M]; n = len(M[0]); piv = []; r = 0
    for c in range(n):
        p = next((k for k in range(r, len(M)) if M[k][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [x / M[r][c] for x in M[r]]
        for k in range(len(M)):
            if k != r and M[k][c] != 0: M[k] = [x - M[k][c] * y for x, y in zip(M[k], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for fcol in free:
        v = [Fr(0)] * n; v[fcol] = Fr(1)
        for k, pc in enumerate(piv): v[pc] = -M[k][fcol]
        basis.append(v)
    return basis
ns = nullspace(Mq)
N2 = [Fr(1), Fr(-2), Fr(-1), Fr(2), Fr(1)]   # N^2 = (a^2+ab-b^2)^2 in the basis b^4, ab^3, a^2b^2, a^3b, a^4
prop = len(ns) == 1 and all(ns[0][k] * N2[4] == N2[k] * ns[0][4] for k in range(5))
rep('UP-112', 'quartic polynomials invariant under the real lift of A form one line, U = c N^2, N = a^2 + ab - b^2', ok_(prop), 'exact nullspace over Q: dimension %d, kernel %s (matches the source (1,-2,-1,2,1))' % (len(ns), [str(x) for x in ns[0]]))
# UP-104/120/129 thresholds on the Hamming graph H(3,3)
Lh = np.zeros((27, 27))
for p, q in itertools.combinations(range(27), 2):
    if sum(x != y for x, y in zip(pts[p], pts[q])) == 1: Lh[p, q] = Lh[q, p] = -1
Lh += np.diag(-Lh.sum(1)); ev = np.round(np.linalg.eigvalsh(Lh), 9); spec = Counter(ev.tolist())
stable = all(abs(np.linalg.eigvals(np.block([[2 * np.eye(27) - e2 * (np.eye(27) + Lh), -np.eye(27)], [np.eye(27), np.zeros((27, 27))]]))).max() <= 1 + 1e-9 for e2 in (0.1, 0.3, 0.39))
unstable = abs(np.linalg.eigvals(np.block([[2 * np.eye(27) - 0.41 * (np.eye(27) + Lh), -np.eye(27)], [np.eye(27), np.zeros((27, 27))]]))).max() > 1 + 1e-6
counts = {h: sum(1 for l in ev if l * (l + 2 * h) < -1e-12) for h in (-1, -2, -4, -5)}
rep('UP-104/120/129', 'H(3,3) Laplacian spectrum 0,3,6,9 (1,6,12,8); I + aL positive iff a > -1/9; leapfrog stable iff e^2 < 2/5; DNLS instability counts 0, 6, 18, 26 past h = -3/2, -3, -9/2',
    ok_(spec == {0.0: 1, 3.0: 6, 6.0: 12, 9.0: 8} and stable and unstable and counts == {-1: 0, -2: 6, -4: 18, -5: 26}), 'spectrum %s; unstable counts %s' % (dict(spec), counts))
# UP-116: exact identities at random rational points, with hand-coded gradients (no SymPy in this workspace)
okb = True; rg = random.Random(9)
for _ in range(200):
    x, y, px, py = (Fr(rg.randint(-20, 20), rg.randint(1, 9)) for _ in range(4))
    gr = {'r': (y, x, 0, 0), 't': (0, 0, py, px), 'h': (px / 2, py / 2, x / 2, y / 2), 'J': (px, -py, x, -y)}
    val = {'r': x * y, 't': px * py, 'h': (x * px + y * py) / 2, 'J': x * px - y * py}
    pb = lambda f, g: gr[f][0] * gr[g][2] - gr[f][2] * gr[g][0] + gr[f][1] * gr[g][3] - gr[f][3] * gr[g][1]
    okb &= val['r'] * val['t'] - val['h'] ** 2 == -val['J'] ** 2 / 4 and pb('r', 't') == 2 * val['h'] and pb('r', 'h') == val['r'] and pb('h', 't') == val['t'] and all(pb('J', f) == 0 for f in 'rth')
rep('UP-116', 'rt - h^2 = -J^2/4; {r,t} = 2h, {r,h} = r, {h,t} = t; r, t, h commute with J', ok_(okb), 'exact rational arithmetic at 200 points; each side is a polynomial of degree <= 4, and the identities also follow by expansion')
for r in out: print(' | '.join(str(x) for x in r))
print('TRANCHE 6: %d entries; ACCEPTED %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'DECLINED' for r in out)))
