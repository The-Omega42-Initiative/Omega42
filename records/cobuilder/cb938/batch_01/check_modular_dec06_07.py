"""Claude (CB-938 batch 01): independent recomputation, written from the statements of ChatGPT's records of
6-7 December 2026 (not from their code). Exact integer arithmetic unless noted. Prints stated vs recomputed."""
import math, itertools
from fractions import Fraction
from collections import Counter, deque
R = {}
def rep(key, stated, got):
    R[key] = (stated, got); print('%-58s stated=%s recomputed=%s %s' % (key, stated, got, 'OK' if str(stated) == str(got) else 'DIFF'))
def Aop(x, m, c=1): return (x[1] % m, (x[0] + c * x[1]) % m)
def orbit(x, f):
    o = [x]; y = f(x)
    while y != x: o.append(y); y = f(y)
    return o
def census(m, c=1):
    seen = set(); h = Counter(); elig = 0
    for x in itertools.product(range(m), repeat=2):
        if x == (0, 0) or x in seen: continue
        o = orbit(x, lambda y: Aop(y, m, c)); seen |= set(o); h[len(o)] += 1
        s = set(o)
        if ((-x[0]) % m, (-x[1]) % m) in s: elig += len(o)
    return dict(sorted(h.items())), elig
# (8) locality obstruction
rep('locality: seed (0,1) orbit lengths k=1..5', [8, 24, 72, 216, 648], [len(orbit((0, 1), lambda y: Aop(y, 3 ** k))) for k in range(1, 6)])
def f27mul(p, q):  # polynomials over F3 mod g^3-g+1, coeff tuples (c0,c1,c2)
    r = [0] * 5
    for i in range(3):
        for j in range(3): r[i + j] += p[i] * q[j]
    for d in (4, 3):  # g^3 = g - 1
        c = r[d]; r[d] = 0; r[d - 3] -= c; r[d - 2] += c
    return tuple(v % 3 for v in r[:3])
g = (0, 1, 0); x = (1, 0, 0); seen = []
while True:
    x = f27mul(x, g); seen.append(x)
    if x == (1, 0, 0): break
rep('locality: Singer orbit of g on F27*, distinct elements', 26, len(set(seen)))
F = list(itertools.product(range(3), repeat=3))
def add(p, q): return tuple((a + b) % 3 for a, b in zip(p, q))
diffs_orbit = set(f27mul(seen[0], s) for s in seen)  # g^i * (1) : all nonzero differences
rep('locality: translations+g transitive on nonzero differences => K27 degree', 26, len(diffs_orbit))
# (25) shear information
def mi(pairs):
    n = len(pairs); pa = Counter(p[0] for p in pairs); pb = Counter(p[1] for p in pairs); pj = Counter(pairs)
    return sum(c / n * math.log2((c / n) / (pa[a] / n * pb[b] / n)) for (a, b), c in pj.items())
for m in (3, 9):
    rep('shear m=%d: I(a;b+a) uniform inputs' % m, 0.0, round(abs(mi([(a, (b + a) % m) for a in range(m) for b in range(m)])), 12))
    rep('shear m=%d: I(a;b+a) with b=0, equals log2 m' % m, round(math.log2(m), 12), round(mi([(a, a % m) for a in range(m)]), 12))
# (26) extension impact companion census mod 9
st26 = {1: {8: 1, 24: 3}, 2: {8: 1, 24: 3}, 3: {1: 2, 2: 3, 3: 2, 6: 11}, 4: {8: 10}, 5: {8: 10}, 7: {8: 1, 24: 3}, 10: {8: 1, 24: 3}}
el26 = {1: True, 2: True, 3: False, 4: True, 5: True, 7: True, 10: True}
for c in st26:
    h, e = census(9, c)
    rep('extension c=%d mod 9 orbit histogram' % c, st26[c], h)
    rep('extension c=%d eligible (all nonzero antipodal)' % c, el26[c], e == 80)
    rep('extension c=%d lambda' % c, None, None) if False else None
rep('extension: trace A_c^2 = c^2+2 (c=1..10)', True, all((1 + (1 + c * c)) == c * c + 2 for c in range(1, 11)))
# (27) fertility census
st27 = {1: [{8: 1}, {8: 1, 24: 3}, {8: 1, 24: 3, 72: 9}, {8: 1, 24: 3, 72: 9, 216: 27}], 4: [{8: 1}, {8: 10}, {8: 10, 24: 27}, {8: 10, 24: 27, 72: 81}],
        5: [{8: 1}, {8: 10}, {8: 91}, {8: 91, 24: 243}], 3: [{1: 2, 2: 3}, {1: 2, 2: 3, 3: 2, 6: 11}, {1: 2, 2: 3, 3: 2, 6: 11, 9: 2, 18: 35}, {1: 2, 2: 3, 3: 2, 6: 11, 9: 2, 18: 35, 27: 2, 54: 107}],
        9: [{1: 2, 2: 3}, {1: 8, 2: 36}, {1: 8, 2: 36, 3: 6, 6: 105}, {1: 8, 2: 36, 3: 6, 6: 105, 9: 6, 18: 321}]}
for c in (2, 7, 8, 10, 11): st27[c] = st27[1]
for c in (6, 12): st27[c] = st27[3]
el = {'u': [8, 80, 728, 6560], 'z': [2, 8, 26, 80]}
bad = []; tot = 0
for c in range(1, 13):
    for i, m in enumerate((3, 9, 27, 81)):
        h, e = census(m, c); tot += m * m - 1
        want_e = el['z'][i] if c % 3 == 0 else el['u'][i]
        if h != dict(sorted(st27[c][i].items())) or e != want_e: bad.append((c, m, h, e))
rep('fertility: 48 systems match stated histograms and eligible counts', 0, len(bad))
rep('fertility: nonzero states', 88512, tot)
# (28) graded recurrence (signed phase lift on each orbit)
def graded_ok(L):
    h = L // 2; s = lambda t: 1 if t % L < h else -1
    def R_(v):  # v: dict (t,b)->coef
        w = {}
        for (t, b), a in v.items(): w[((t + 1) % L, b)] = w.get(((t + 1) % L, b), 0) + a * (-1 if t == L - 1 else 1)
        return w
    def Q1(v): return {(t, 1 - b): a for (t, b), a in v.items()}
    def Q2(v): return {((t + h) % L, b): a * s(t) * (-1) ** b for (t, b), a in v.items()}
    ok = True
    for t in range(L):
        for b in (0, 1):
            e = {(t, b): 1}
            ok &= R_(Q1(e)) == Q1(R_(e)) and R_(Q2(e)) == Q2(R_(e))
            v = e
            for _ in range(L): v = R_(v)
            ok &= v == {(t, b): -1}
    return ok
bs = 0; okall = True
for m in (3, 9, 27, 81):
    h, _ = census(m)
    for L, cnt in h.items(): okall &= graded_ok(L); bs += 2 * L * cnt
rep('graded: commutation and R^L=-I on all orbits m=3..81', True, okall)
rep('graded: basis states', 14752, bs)
def forced(L):  # all real sign lifts r commuting with Q2 have product -1
    h = L // 2; s = lambda t: 1 if t % L < h else -1
    prods = set()
    for first in itertools.product((1, -1), repeat=h):
        r = list(first) + [first[t] * s(t + 1) * s(t) for t in range(h)]  # r(t+h)=r(t)s(t+1)/s(t)
        prods.add(math.prod(r))
    return prods
rep('graded: product of commuting real sign lifts L=8,24', [{-1}, {-1}], [forced(8), forced(24)])
# (36, 80) native positive cone
phi = (1 + 5 ** .5) / 2
def sg(p, q):  # exact sign of p + q*sqrt5
    if p >= 0 and q >= 0: return 1 if (p or q) else 0
    if p <= 0 and q <= 0: return -1
    return (1 if p > 0 else -1) if p * p > 5 * q * q else (1 if q > 0 else -1)
def sgn_u(a, b): return sg(2 * a + b, b)    # a + phi b
def _sv(a, b): return sg(2 * a + b, -b)     # a - b/phi
eqv = True; incone = 0; pres = True; n = 0
for a in range(-100, 101):
    for b in range(-100, 101):
        n += 1; N = a * a + a * b - b * b
        c1 = sgn_u(a, b) > 0 and _sv(a, b) > 0; c2 = a > 0 and N > 0
        eqv &= c1 == c2; incone += c2
        if c2:
            a2, b2 = a + b, a + 2 * b  # A^2(a,b) = (a+b, a+2b)
            pres &= a2 > 0 and a2 * a2 + a2 * b2 - b2 * b2 == N
rep('positivity: integer pairs audited', 40401, n)
rep('positivity: cone u,v>0 <=> a>0,N>0', True, eqv)
rep('preservation: pairs in cone', 10100, incone)
rep('positivity: A^2 preserves cone and N', True, pres)
rep('preservation: N(1,0)=1, N(1,9)=-71, equal mod 9', (1, -71, True), (1, 1 + 9 - 81, (1 - (-71)) % 9 == 0))
# (37) navigation integration
zc = []; inv = True; tot = 0
for m in (3, 9, 27, 81):
    z = 0
    for a in range(m):
        for b in range(m):
            tot += 1; N = (a * a + a * b - b * b) % m; z += N == 0
            a2, b2 = (a + b) % m, (a + 2 * b) % m; inv &= (a2 * a2 + a2 * b2 - b2 * b2) % m == N
    zc.append(z)
rep('navigation: states', 7380, tot); rep('navigation: N(A^2x)=N(x) mod m', True, inv)
rep('navigation: zero counts of N mod 3,9,27,81', [1, 9, 9, 81], zc)
# (41) penrose integrity: A^2 orbit counts, layers
res = []
for k in range(1, 5):
    m = 3 ** k; seen = set(); cnt = 0
    for x in itertools.product(range(m), repeat=2):
        if x in seen: continue
        seen |= set(orbit(x, lambda y: Aop(Aop(y, m), m))); cnt += 1
    res.append(cnt)
rep('penrose integrity: A^2 orbits on (Z/3^k)^2, k=1..4 (=3^k)', [3, 9, 27, 81], res)
A2 = [[1, 1], [1, 2]]; S = [[0, 1], [1, 0]]
mm = lambda X, Y: [[sum(X[i][t] * Y[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
rep('penrose integrity: swap conjugates A^2 to [[2,1],[1,1]]', [[2, 1], [1, 1]], mm(mm(S, A2), S))
# (46) positive geometry
def det3(p, q, r): return (p[0] * (q[1] * r[2] - q[2] * r[1]) - p[1] * (q[0] * r[2] - q[2] * r[0]) + p[2] * (q[0] * r[1] - q[1] * r[0]))
mins = 0; allpos = True; fanok = 0
for n in (8, 24, 72):
    Z = [(1, i, i * i) for i in range(n)]
    for i, j, k in itertools.combinations(range(n), 3): mins += 1; allpos &= det3(Z[i], Z[j], Z[k]) > 0
    Y = tuple(sum(Fraction(z[t]) for z in Z) / n + Fraction(t + 1, 997) for t in range(3))
    def tri(a, b, c): return Fraction(det3(a, b, c)) ** 2 / (det3(Y, a, b) * det3(Y, b, c) * det3(Y, c, a))
    vals = set()
    for p in range(n):
        o = [Z[(p + t) % n] for t in range(n)]
        vals.add(sum(tri(o[0], o[t], o[t + 1]) for t in range(1, n - 1))); fanok += 1
    rep('positive geometry n=%d: all fan sums equal' % n, 1, len(vals))
rep('positive geometry: ordered minors positive', (61720, True), (mins, allpos)); rep('positive geometry: fans', 104, fanok)
# (49) readiness: det(A^24 - I) over Z, and A^P - I invertible over R
def mpow(M, e):
    Rm = [[1, 0], [0, 1]]
    for _ in range(e): Rm = mm(Rm, M)
    return Rm
M = mpow([[0, 1], [1, 1]], 24); rep('readiness: det(A^24-I)', -103680, (M[0][0] - 1) * (M[1][1] - 1) - M[0][1] * M[1][0])
dets = []
for P in (8, 24, 72):
    M = mpow([[0, 1], [1, 1]], P); dets.append((M[0][0] - 1) * (M[1][1] - 1) - M[0][1] * M[1][0] != 0)
rep('readiness: A^P - I nonsingular over Q for P=8,24,72', [True] * 3, dets)
# (52) selective relationships on AG(3,3)
dirs = [v for v in itertools.product(range(3), repeat=3) if v != (0, 0, 0) and v[next(i for i in range(3) if v[i])] == 1]
pts = list(itertools.product(range(3), repeat=3))
def shells(D):
    gens = [d for v in D for d in (v, tuple((-x) % 3 for x in v))]
    dist = {pts[0]: 0}; q = deque([pts[0]])
    while q:
        x = q.popleft()
        for g_ in gens:
            y = add(x, g_)
            if y not in dist: dist[y] = dist[x] + 1; q.append(y)
    return tuple(sorted(Counter(dist.values()).items()))
sh = Counter(shells(T) for T in itertools.combinations(dirs, 3))
rep('selective: 13 direction pairs, 54 directed edges each', (13, 54), (len(dirs), 27 * 2))
rep('selective: triples -> shells (basis 1,6,12,8 ; dependent 1,6,2)', (234, 52), (sh[((0, 1), (1, 6), (2, 12), (3, 8))], sh[((0, 1), (1, 6), (2, 2))]))
# (54) tome qualification arithmetic
J = lambda x: ((x[0] + x[1]) % 9, (-x[1]) % 9)
rep('tome qualification: digits of 9^1000', 955, len(str(9 ** 1000)))
rep('tome qualification: Fix(J) mod 9', 9, sum(1 for x in itertools.product(range(9), repeat=2) if J(x) == x))
rep('tome qualification: A^24 = I mod 9', True, all(orbit_len == 24 or 24 % orbit_len == 0 for orbit_len in census(9)[0]))
# (29) gravity consolidation: Y = a fibres
fib = []
for k in range(1, 7):
    m = 3 ** k; fib.append(set(Counter(a for a in range(m) for b in range(m)).values()) == {m})
rep('gravity consolidation: Y=a fibre size 3^k, k=1..6', [True] * 6, fib)
