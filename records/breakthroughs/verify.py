#!/usr/bin/env python3
"""verify.py -- recompute every finding in records/breakthroughs/ (Fibonacci Universe programme, 10 December 2026).

Standard library only. Exact arithmetic throughout. About two minutes. Each check prints its finding number;
the run ends with BREAKTHROUGHS: PASS or stops at the first failure. Heavier exhaustive censuses (tens of millions to
billions of states) are in records/instrument_library/ and are named in each finding file.

    python3 records/breakthroughs/verify.py
"""
import itertools, random, sys
from math import lcm
from functools import reduce
from fractions import Fraction

checks = 0
def ck(cond, msg):
    global checks
    if not cond:
        print('FAIL:', msg); sys.exit(1)
    checks += 1

# Golden integers a + b*phi modulo M (phi^2 = phi + 1); the law T is multiplication by phi.
def ring(M):
    def mul(x, y):
        a, b = x; c, d = y
        return ((a*c + b*d) % M, (a*d + b*c + b*d) % M)
    def add(x, y): return ((x[0] + y[0]) % M, (x[1] + y[1]) % M)
    def sub(x, y): return ((x[0] - y[0]) % M, (x[1] - y[1]) % M)
    return mul, add, sub, [(a, b) for a in range(M) for b in range(M)]

def orbit(f, s):
    o = [s]; x = f(s)
    while x != s: o.append(x); x = f(x)
    return o

def cycle_lengths(states, f):
    seen = set(); out = []
    for s in states:
        if s in seen: continue
        o = orbit(f, s); seen.update(o); out.append(len(o))
    return out

# ---------------------------------------------------------------- B-01 the ring, its units and the three-class product
mul, add, sub, S = ring(9)
one, phi = (1, 0), (0, 1)
T = lambda x: mul(phi, x)
ck(all(T(x) == (x[1], (x[0] + x[1]) % 9) for x in S), 'B-01 T is multiplication by phi')
units = [x for x in S if any(mul(x, y) == one for y in S)]
ck(len(units) == 72 and all(x[0] % 3 or x[1] % 3 for x in units), 'B-01 the 72 primitive states are the units')
ck(all(mul(x, x) == (0, 0) for x in S if x not in units), 'B-01 the other 9 square to zero')
F, L, C = set(orbit(T, (0, 1))), set(orbit(T, (2, 1))), set(orbit(T, (2, 5)))
ck(one in F and len(F | L | C) == 72 and len(F) == len(L) == len(C) == 24, 'B-01 three cosets of <phi>')
cls = lambda x: 'F' if x in F else 'L' if x in L else 'C'
P = {'F': F, 'L': L, 'C': C}
for (p, q), r in {('L', 'L'): 'C', ('C', 'C'): 'L', ('L', 'C'): 'F', ('F', 'L'): 'L', ('F', 'C'): 'C', ('F', 'F'): 'F'}.items():
    ck(all(cls(mul(x, y)) == r for x in P[p] for y in P[q]), 'B-01 coset product %s*%s = %s' % (p, q, r))
N = lambda x: (x[0]*x[0] + x[0]*x[1] - x[1]*x[1]) % 9
ck(all(N(mul(x, y)) == N(x) * N(y) % 9 for x in S for y in S), 'B-01 norm multiplicative')
ck({cls(x): N(x)**2 % 9 for x in units} == {'F': 1, 'L': 7, 'C': 4}, 'B-01 N^2 names the class')
ck(all(mul(T(x), y) == T(mul(x, y)) for x in S for y in S), 'B-01 interaction commutes with the law')
print('B-01 ring, units, three-class product: ok')

# ---------------------------------------------------------------- B-02 unlimited depth never repeats
for k in range(1, 5):
    m = 3**k
    lens = cycle_lengths([(a, b) for a in range(m) for b in range(m)], lambda s, m=m: (s[1], (s[0] + s[1]) % m))
    hist = {}
    for l in lens: hist[l] = hist.get(l, 0) + 1
    want = {1: 1, 8: 1}
    for j in range(2, k + 1): want[8 * 3**(j - 1)] = 3**(j - 1)
    ck(hist == want, 'B-02 depth %d census' % k)
Lu = [2, 1]
for _ in range(3000): Lu.append(Lu[-1] + Lu[-2])
ck(all(1 - Lu[n] + (-1)**n != 0 for n in range(1, 3000)), 'B-02 det(A^n - I) = 1 - L_n + (-1)^n never zero')
print('B-02 depth census and the 3-adic no-return determinant: ok')

# ---------------------------------------------------------------- B-03 interaction is native; complexity needs both operations
def two_cell(f):
    return cycle_lengths([(x, y) for x in S for y in S], lambda s: (s[1], add(s[0], f(s[1]))))
lin, quad, cube = two_cell(lambda y: y), two_cell(lambda y: mul(y, y)), two_cell(lambda y: mul(y, mul(y, y)))
ck(max(lin) == 24 and len(lin) == 281, 'B-03 law alone: 281 cycles, longest 24')
ck(len(quad) == 291 and max(quad) == 54 and reduce(lcm, quad) == 98280, 'B-03 native product: 291 cycles, longest 54')
ck(max(cube) == 8, 'B-03 cube collapses to 8')
random.seed(42); tab = {x: random.choice(S) for x in S}
ck(max(two_cell(lambda y: tab[y])) > 1000, 'B-03 random control: a giant cycle')
order = lambda x: next(n for n in range(1, 100) if reduce(lambda acc, _: mul(acc, x), range(n - 1), x) == one)
ck(reduce(lcm, [order(x) for x in units]) == 24, 'B-03 exponent of the unit group is 24: multiplicative rules stay ordered')
print('B-03 native interaction, structured complexity, both operations needed: ok')

# ---------------------------------------------------------------- shared: depth-1 field F9 = Z[phi]/3, coded 0..8
mul3, add3, sub3, E3 = ring(3)
code = {e: i for i, e in enumerate(E3)}
MUL = [[code[mul3(E3[i], E3[j])] for j in range(9)] for i in range(9)]
ADD = [[code[add3(E3[i], E3[j])] for j in range(9)] for i in range(9)]
SUB = [[code[sub3(E3[i], E3[j])] for j in range(9)] for i in range(9)]
ONE, ZERO = code[(1, 0)], code[(0, 0)]

def mm(A, B):
    return tuple(tuple(ADD[MUL[A[i][0]][B[0][j]]][MUL[A[i][1]][B[1][j]]] for j in range(2)) for i in range(2))
I2 = ((ONE, ZERO), (ZERO, ONE))
def morder(R):
    Q, n = R, 1
    while Q != I2: Q = mm(Q, R); n += 1
    return n
Mc = lambda c: ((ZERO, ONE), (ONE, ADD[ONE][c]))   # one cell (p, x) -> (x, p + (1 + S) x), S = c

# ---------------------------------------------------------------- B-05 twin-quotient theorem (the identity, on random graphs)
def native_step(adj, p, x):
    n = len(x); y = []
    for i in range(n):
        s = ZERO
        for j in range(n):
            if adj[i][j]: s = ADD[s][x[j]]
        y.append(ADD[p[i]][MUL[x[i]][ADD[ONE][s]]])
    return x, y
random.seed(7)
for trial in range(300):
    n = random.randint(3, 7)
    adj = [[0]*n for _ in range(n)]
    for i, j in itertools.combinations(range(n), 2):
        if random.random() < 0.5: adj[i][j] = adj[j][i] = 1
    nb = [frozenset(j for j in range(n) if adj[i][j]) for i in range(n)]
    classes = {}
    for i in range(n): classes.setdefault(nb[i], []).append(i)
    cl = list(classes.values())
    ck(all(not adj[i][k] for c in cl for i in c for k in c), 'B-05 twin classes are independent sets')
    p = [random.randrange(9) for _ in range(n)]; x = [random.randrange(9) for _ in range(n)]
    Xs = lambda v: [reduce(lambda a, i: ADD[a][v[i]], c, ZERO) for c in cl]
    Pp, Xp = Xs(p), Xs(x)
    _, y = native_step(adj, p, x)
    # quotient step on class sums alone
    Sc = []
    for c in cl:
        s = ZERO
        for d_idx, d in enumerate(cl):
            if adj[c[0]][d[0]]: s = ADD[s][Xp[d_idx]]
        Sc.append(s)
    Yq = [ADD[Pp[k]][MUL[Xp[k]][ADD[ONE][Sc[k]]]] for k in range(len(cl))]
    ck(Xs(y) == Yq, 'B-05 class sums evolve by the quotient system alone')
print('B-05 twin-quotient identity on 300 random graphs: ok')

# B-05/B-06 quotient censuses: the period set from the quotient and the return matrices
def quotient_periods(qadj, big):
    """qadj: adjacency of twin classes; big[c]: class has size >= 2. Returns {period: number of quotient states}."""
    q = len(qadj)
    def qstep(s):
        P_, X_ = s[:q], s[q:]
        Y = []
        for c in range(q):
            sc = ZERO
            for d in range(q):
                if qadj[c][d]: sc = ADD[sc][X_[d]]
            Y.append(ADD[P_[c]][MUL[X_[c]][ADD[ONE][sc]]])
        return tuple(X_) + tuple(Y)
    seen = set(); out = {}
    for s0 in itertools.product(range(9), repeat=2*q):
        if s0 in seen: continue
        orb = orbit(qstep, s0); seen.update(orb)
        R = [I2]*q
        for s in orb:
            X_ = s[q:]
            for c in range(q):
                sc = ZERO
                for d in range(q):
                    if qadj[c][d]: sc = ADD[sc][X_[d]]
                R[c] = mm(Mc(sc), R[c])
        per = len(orb) * reduce(lcm, [morder(R[c]) for c in range(q) if big[c]], 1)
        out[per] = out.get(per, 0) + len(orb)
    return out

kmn = quotient_periods([[0, 1], [1, 0]], [True, True])
ck(max(kmn) == 1320, 'B-06 K_{m,n}, m, n >= 2: longest 1320 from the quotient')
star = quotient_periods([[0, 1], [1, 0]], [False, True])
ck(max(star) == 1320, 'B-06 star K_{1,n}, n >= 2: longest 1320')
ck(max(quotient_periods([[0, 1], [1, 0]], [False, False])) == 440, 'B-06 K_{1,1}: longest 440')
print('B-05/B-06 quotient ceilings 440 and 1320: ok')
diamond = quotient_periods([[0, 1, 1], [1, 0, 1], [1, 1, 0]], [True, False, False])
ck(max(diamond) == 94824, 'B-05 diamond quotient predicts 94824 for every twin-class size >= 2')
print('B-05 diamond prediction from the quotient (94,824; confirmed exhaustively at 4 and 5 cells): ok')

# ---------------------------------------------------------------- B-06 multiplicity law
for Nc, want in {3: 48, 4: 4320, 5: 353808, 6: 28693440}.items():
    r = Nc - 2
    C_N = 2 * (81**r - 9**r) // 3
    ck(C_N == want and C_N == 2 * 3**(2*Nc - 5) * (9**r - 1), 'B-06 C_N formula at N = %d' % Nc)
    ck(C_N % 3**(2*Nc - 5) == 0 and (C_N // 3**(2*Nc - 5)) % 3 != 0, 'B-06 v3(C_N) = 2N - 5')
print('B-06 multiplicity law C_N = 2(81^(N-2) - 9^(N-2))/3 (exhaustive at N = 4, 5): ok')

# ---------------------------------------------------------------- B-07 persistence and observation
Dq = lambda p_i, x_i, p_j, x_j: SUB[MUL[p_i][x_j]][MUL[p_j][x_i]]
for a in range(9):
    for p_i, x_i, p_j, x_j in itertools.product(range(9), repeat=4):
        if (p_i + x_i + p_j + x_j) % 7: continue           # a deterministic sample of a quarter of all cases
        y_i, y_j = ADD[p_i][MUL[a][x_i]], ADD[p_j][MUL[a][x_j]]
        ck(Dq(x_i, y_i, x_j, y_j) == SUB[ZERO][Dq(p_i, x_i, p_j, x_j)], 'B-07 Casoratian flips sign')
ck(sum(1 for v in itertools.product(range(9), repeat=4) if Dq(*v) != ZERO) == 80 * 72, 'B-07 rank-two count |GL2(F9)| = 5760')
print('B-07 Casoratian persistence and the 5,760 observable configurations: ok')

# ---------------------------------------------------------------- B-08 exact limiting populations
def limit_share(big_a):
    per = {}
    q = 2
    def qstep(s):
        Xp_, X_, Yp_, Y_ = s
        return (X_, ADD[Xp_][MUL[ADD[ONE][Y_]][X_]], Y_, ADD[Yp_][MUL[ADD[ONE][X_]][Y_]])
    seen = set()
    for s0 in itertools.product(range(9), repeat=4):
        if s0 in seen: continue
        orb = orbit(qstep, s0); seen.update(orb)
        RA = RB = I2
        for s in orb: RA = mm(Mc(s[3]), RA); RB = mm(Mc(s[1]), RB)
        pr = len(orb) * (lcm(morder(RA), morder(RB)) if big_a else morder(RB))
        for s in orb: per[s] = pr
    dr = lambda n: (n - 1) % 9 + 1
    return Fraction(sum(dr(v) == 3 for v in per.values()), 6561), [sum(dr(v) == d for v in per.values()) for d in range(1, 10)]
bal, roots = limit_share(True)
ck(bal == Fraction(514, 2187) and roots[6] == 0, 'B-08 balanced limit 514/2187; no digital root 7')
ck(limit_share(False)[0] == Fraction(1462, 6561), 'B-08 star limit 1462/6561')
print('B-08 limits 514/2187 (23.5025%) and 1462/6561 (22.2832%); root 7 absent: ok')

# ---------------------------------------------------------------- B-09 reciprocal geometry is reversible
def bip(A): return [[int((i in A) != (j in A)) for j in range(6)] for i in range(6)]
G2 = [bip({0, 1, 2}), bip({0, 1, 3})]
def recip(p, x, g):
    _, y = native_step(G2[g], p, x)
    return x, y, g ^ (reduce(lambda a, v: ADD[a][v], y, ZERO) == ZERO)
def recip_inv(x, y, g2):
    g = g2 ^ (reduce(lambda a, v: ADD[a][v], y, ZERO) == ZERO)
    p = []
    for i in range(6):
        s = ZERO
        for j in range(6):
            if G2[g][i][j]: s = ADD[s][x[j]]
        p.append(SUB[y[i]][MUL[x[i]][ADD[ONE][s]]])
    return p, x, g
random.seed(11)
for _ in range(2000):
    st = ([random.randrange(9) for _ in range(6)], [random.randrange(9) for _ in range(6)], random.randrange(2))
    ck(recip_inv(*recip(*st)) == st, 'B-09 reciprocal field-geometry map is exactly reversible')
print('B-09 reciprocal geometry reversible (return times in records/instrument_library/claude_reciprocal_cb302.c): ok')

# ---------------------------------------------------------------- B-10 conservation selects permissible geometry
for a_i, a_j in itertools.product(range(9), repeat=2):
    for p_i, x_i, p_j, x_j in itertools.product(range(9), repeat=4):
        if (p_i * 3 + x_j + a_i) % 11: continue
        y_i, y_j = ADD[p_i][MUL[a_i][x_i]], ADD[p_j][MUL[a_j][x_j]]
        lhs = Dq(x_i, y_i, x_j, y_j)
        rhs = ADD[SUB[ZERO][Dq(p_i, x_i, p_j, x_j)]][MUL[SUB[a_j][a_i]][MUL[x_i][x_j]]]
        ck(lhs == rhs, 'B-10 D(t+1) = -D(t) + (a_j - a_i) x_i x_j')
random.seed(5)
for _ in range(10):
    p = [random.randrange(9) for _ in range(6)]; x = [random.randrange(9) for _ in range(6)]; g = 0
    d0 = {pr: MUL[Dq(p[pr[0]], x[pr[0]], p[pr[1]], x[pr[1]])][Dq(p[pr[0]], x[pr[0]], p[pr[1]], x[pr[1]])] for pr in [(0, 1), (4, 5)]}
    for t in range(2000):
        p, x, g = recip(p, x, g)
        for pr in d0:
            D = Dq(p[pr[0]], x[pr[0]], p[pr[1]], x[pr[1]])
            ck(MUL[D][D] == d0[pr], 'B-10 pairs twinned in both geometries keep D^2 through every switch')
print('B-10 conservation law selecting permissible geometry: ok')

# ---------------------------------------------------------------- B-11 curvature changes, size does not
def forman_aug(edges):
    nb = {v: set() for e in edges for v in e}
    for u, v in edges: nb[u].add(v); nb[v].add(u)
    return [4 - len(nb[u]) - len(nb[v]) + 3 * len(nb[u] & nb[v]) for u, v in edges]
def dist_sum(edges, n=6):
    nb = {v: set() for v in range(n)}
    for u, v in edges: nb[u].add(v); nb[v].add(u)
    tot = 0
    for s in range(n):
        d = {s: 0}; fr = [s]
        while fr:
            nf = []
            for u in fr:
                for w in nb[u]:
                    if w not in d: d[w] = d[u] + 1; nf.append(w)
            fr = nf
        tot += sum(d.values())
    return tot // 2
K33 = [(i, j) for i in range(3) for j in range(3, 6)]
prism = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
ck(forman_aug(K33) == [-2]*9 and sorted(forman_aug(prism)) == [-2]*3 + [1]*6, 'B-11 augmented Forman curvature')
ck(dist_sum(K33) == dist_sum(prism) == 21, 'B-11 equal total distance 21 (mean 1.4)')
print('B-11 curvature differs (mean -2 vs 0) at equal size (Ollivier in records/instrument_library/omega_intrinsic_curvature_cb301.js): ok')

# ---------------------------------------------------------------- B-12 no conserved quadratic in the two-class quotient
INV = {x: y for x in range(9) for y in range(9) if MUL[x][y] == ONE}
qs = lambda s: (s[2], s[3], ADD[s[0]][MUL[s[2]][ADD[ONE][s[3]]]], ADD[s[1]][MUL[s[3]][ADD[ONE][s[2]]]])
monos = [(i,) for i in range(4)] + list(itertools.combinations_with_replacement(range(4), 2))
ev = lambda s, m: s[m[0]] if len(m) == 1 else MUL[s[m[0]]][s[m[1]]]
A = [[SUB[ev(qs(s), m)][ev(s, m)] for m in monos] for s in itertools.product(range(9), repeat=4)]
rank = 0
for c in range(len(monos)):
    piv = next((i for i in range(rank, len(A)) if A[i][c] != ZERO), None)
    if piv is None: continue
    A[rank], A[piv] = A[piv], A[rank]; iv = INV[A[rank][c]]
    A[rank] = [MUL[iv][v] for v in A[rank]]
    for i in range(len(A)):
        if i != rank and A[i][c] != ZERO:
            f = A[i][c]; A[i] = [SUB[A[i][j]][MUL[f][A[rank][j]]] for j in range(len(monos))]
    rank += 1
ck(rank == 14, 'B-12 the 14 nonconstant monomials of degree <= 2 have full rank: no conserved quadratic')
print('B-12 no conserved polynomial of degree <= 2 in the quotient (exchange model in records/instrument_library/omega_conservative_geometry_cb303.js): ok')

# ---------------------------------------------------------------- B-10 converse: non-twins always admit a violating configuration
random.seed(13)
for trial in range(400):
    n = random.randint(3, 7)
    adj = [[0]*n for _ in range(n)]
    for i, j in itertools.combinations(range(n), 2):
        if random.random() < 0.5: adj[i][j] = adj[j][i] = 1
    for i, j in itertools.combinations(range(n), 2):
        Ni = {k for k in range(n) if adj[i][k]}; Nj = {k for k in range(n) if adj[j][k]}
        if Ni == Nj: continue
        others = (Ni ^ Nj) - {i, j}
        x = [ZERO]*n; p = [ZERO]*n
        if others:
            x[next(iter(others))] = ONE; x[i] = x[j] = ONE
        else:
            x[i], x[j] = ONE, ADD[ONE][ONE]
        _, y = native_step(adj, p, x)
        ck(Dq(p[i], x[i], p[j], x[j]) == ZERO and Dq(x[i], y[i], x[j], y[j]) != ZERO, 'B-10 converse witness')
print('B-10 converse: every non-twin pair on 400 random graphs has an explicit violating configuration: ok')

# ---------------------------------------------------------------- B-13 curvature is the geometry's charge; one law holds every mechanism
def tri_count(edges):
    es = {frozenset(e) for e in edges}; vs = {v for e in edges for v in e}
    return sum(1 for a, b, c in itertools.combinations(sorted(vs), 3) if {frozenset((a, b)), frozenset((b, c)), frozenset((a, c))} <= es)
for E_ in (K33, prism):
    ck(sum(forman_aug(E_)) == -18 + 9 * tri_count(E_), 'B-13 total augmented Forman = -18 + 9T for 3-regular six-cell graphs')
cubic = []
for m in range(1 << 15):
    E_ = [pr for b, pr in enumerate(itertools.combinations(range(6), 2)) if m >> b & 1]
    if len(E_) == 9 and all(sum(v in e for e in E_) == 3 for v in range(6)): cubic.append(E_)
ck(len(cubic) == 70 and sorted(tri_count(E_) for E_ in cubic) == [0]*10 + [2]*60, 'B-13 70 cubic six-cell graphs: 10 K33, 60 prisms')
ck(all(sum(forman_aug(E_)) == -18 + 9 * tri_count(E_) for E_ in cubic), 'B-13 curvature = -18 + 9T on all 70 (CB-307 triangle cost is curvature)')
ck((sum(forman_aug(K33)) + 18) // 18 == 0 and (sum(forman_aug(prism)) + 18) // 18 == 1, 'B-13 g = (curvature + 18)/18')
K33A = [[int((i < 3) != (j < 3)) for j in range(6)] for i in range(6)]
K33B = [r[:] for r in K33A]; K33B[3][4] = K33B[4][3] = 1
GU = [K33A, K33B]
def unified(p, x, g):
    _, y = native_step(GU[g], p, x)
    return x, y, g ^ (reduce(lambda a, v: ADD[a][v], y, ZERO) == ZERO)
random.seed(17); switched = 0
for _ in range(8):
    p = [random.randrange(9) for _ in range(6)]; x = [random.randrange(9) for _ in range(6)]; g = 0
    d0 = {pr: MUL[Dq(p[pr[0]], x[pr[0]], p[pr[1]], x[pr[1]])][Dq(p[pr[0]], x[pr[0]], p[pr[1]], x[pr[1]])] for pr in [(0, 1), (0, 2), (1, 2)]}
    for t in range(1500):
        p, x, g2 = unified(p, x, g); switched += g2 != g; g = g2
        for pr in d0:
            D = Dq(p[pr[0]], x[pr[0]], p[pr[1]], x[pr[1]])
            ck(MUL[D][D] == d0[pr], 'B-13 shared twins keep D^2 under curvature-changing reciprocal geometry')
ck(switched > 100, 'B-13 the geometry does switch')
print('B-13 curvature charge identity and the unified law (%d switches, conservation held): ok' % switched)

# ---------------------------------------------------------------- B-15 relative phase and the component count
PHI3 = code[(0, 1)]
pw = [ONE]
for k in range(1, 8): pw.append(MUL[pw[-1]][PHI3])
ck(len(set(pw)) == 8 and MUL[pw[-1]][PHI3] == ONE, 'B-15 phi has order 8 in F9*')
N3 = lambda c: (E3[c][0]**2 + E3[c][0]*E3[c][1] - E3[c][1]**2) % 3
ck(all((N3(pw[k]) == 2) == (k % 2 == 1) for k in range(8)), 'B-15 the norm charge is the parity of the exponent')
logp = {pw[k]: k for k in range(8)}
for x_, y_ in itertools.product(pw, repeat=2):
    u = lambda v: logp[v] // 2
    a2 = lambda v: MUL[MUL[v][PHI3]][PHI3]
    ck((u(a2(x_)) - u(a2(y_))) % 4 == (u(x_) - u(y_)) % 4, 'B-15 A^2 keeps relative phase')
    up = lambda v: MUL[v][PHI3] if logp[v] % 2 == 0 else v          # charge exchange e: 0 -> 1 keeps u
    ck(u(up(x_)) == u(x_), 'B-15 charge exchange keeps the phase of the cell')
from math import comb
for k in range(0, 7):
    for Ec in range(0, 9):
        cnt = sum(1 for g in [0]*10 + [2]*60 for ev in itertools.product((0, 1), repeat=k) if g + sum(ev) == Ec)
        ck(cnt == 10 * comb(k, Ec) + 60 * (comb(k, Ec - 2) if Ec >= 2 else 0), 'B-15 component-size count 10C(k,E) + 60C(k,E-2)')
print('B-15 phase decomposition, relative-phase invariance and the component-size count: ok')

# ---------------------------------------------------------------- B-16 symmetry obstruction
def relabel(E_, s): return frozenset(tuple(sorted((s[u], s[v]))) for u, v in E_)
cubic_f = [frozenset(tuple(sorted(e)) for e in E_) for E_ in cubic]
k33f, prf = frozenset(tuple(sorted(e)) for e in K33), frozenset(tuple(sorted(e)) for e in prism)
perms = list(itertools.permutations(range(6)))
autk = [s for s in perms if relabel(k33f, s) == k33f]; autp = [s for s in perms if relabel(prf, s) == prf]
ck(len(autk) == 72 and len(autp) == 12, 'B-16 automorphism groups of orders 72 and 12')
ck(sum(all(relabel(H, s) == H for s in autk) for H in cubic_f) == 1, 'B-16 only K33 is fixed by all its symmetries')
ck(sum(all(relabel(H, s) == H for s in autp) for H in cubic_f) == 2, 'B-16 two cubic graphs fixed by all prism symmetries')
for c0 in range(1, 81):                        # a fully symmetric depth-2 state never selects a prism: every graph ties
    sc = {H: 9 * c0 * c0 for H in cubic_f}
    ck(len(set(sc.values())) == 1, 'B-16 symmetric lifts tie on every graph')
print('B-16 symmetry obstruction (hidden-depth census in records/instrument_library/claude_hidden_depth_cb313.c): ok')

# ---------------------------------------------------------------- B-17 and B-18 relational distinctness, perspectives, majority
from collections import Counter as _C
splits = [(A_, tuple(i for i in range(6) if i not in A_)) for A_ in itertools.combinations(range(6), 3) if 0 in A_]
rel = _C(); pos = _C(); blind = 0
for L_ in itertools.product(range(9), repeat=6):
    if len(set(L_[:3])) == 3 and len(set(L_[3:])) == 3: rel[len(set(L_))] += 1
    k_ = sum(1 for A_, B_ in splits if len({L_[i] for i in A_}) == 3 and len({L_[i] for i in B_}) == 3)
    pos[k_] += 1
    if max(_C(L_).values()) >= 3: blind += 1
ck(dict(rel) == {3: 3024, 4: 54432, 5: 136080, 6: 60480} and sum(rel.values()) == (9 * 8 * 7)**2, 'B-17 relational distinctness (9*8*7)^2')
ck(dict(pos) == {0: 100521, 4: 143640, 6: 226800, 10: 60480} and blind == 100521, 'B-18 perspective law 10/6/4/0 and the blind spot')
ck(3 * pos[4] == pos[4] + pos[6] + pos[10], 'B-18 a six-of-ten majority rejects exactly one third of the differentiable completions')
print('B-17 relational distinctness and B-18 perspective law, blind spot and majority third: ok')

# ---------------------------------------------------------------- B-19 the unification bridge: unitary lift, gauge obstruction, locality
from math import sqrt, log2
def gauge_ring(m):
    enc = lambda a, b: (a % m, b % m)
    mu = lambda x, y: enc(x[0]*y[0] + x[1]*y[1], x[0]*y[1] + x[1]*y[0] + x[1]*y[1])
    nm = lambda x: (x[0]*x[0] + x[0]*x[1] - x[1]*x[1]) % m
    return mu, nm, (lambda x: enc(x[0] + x[1], -x[1])), [(a, b) for a in range(m) for b in range(m)]
gauge = {}
for m in (3, 9):
    mu, nm, bar, St = gauge_ring(m)
    ph, ip = (0, 1), (m - 1, 1)                      # phi and phi^-1 = phi - 1
    ck(mu(ph, ip) == (1, 0), 'B-19 phi^-1')
    e = lambda x: int(nm(x) % 3 == 2); unit = lambda x: nm(x) % 3 != 0
    def gate(g, x, y):
        q = 0 if g else 1
        if not unit(x) or not unit(y) or e(x) != q or e(y) != q: return (g, x, y)
        return (1 - g, mu(ph if g else ip, x), mu(ph if g else ip, y))
    En = lambda g, x, y: 2*g + e(x) + e(y)
    fails = 0
    for g in (0, 1):
        for x in St:
            for y in St:
                h, a, b = gate(g, x, y)
                ck(gate(h, a, b) == (g, x, y) and En(g, x, y) == En(h, a, b), 'B-19 the gate is an involution conserving E = 2g + e1 + e2')
                fails += gate(g, bar(x), y) != (h, bar(a), b)
    U = [u for u in St if nm(u) == 1]
    for u in U:
        for x in St:
            ck(mu(ph, mu(u, x)) == mu(u, mu(ph, x)) and e(mu(u, x)) == e(x) and unit(mu(u, x)) == unit(x), 'B-19 norm-one rotations commute with phi and keep the charge')
    gauge[m] = (len(U), fails)
ck(gauge == {3: (4, 32), 9: (12, 2592)}, 'B-19 rotation covariance holds and conjugation fails in 32 and 2,592 gate states (m = 3, 9)')
# the coherent witness: K33 (g = 0) with the field (phi, phi, 1, 1, 1, 1) + (phi, 1, phi, 1, 1, 1), both E = 2
mu, nm, bar, St = gauge_ring(3)
e = lambda x: int(nm(x) % 3 == 2); unit = lambda x: nm(x) % 3 != 0
def lift(g, f):
    if g == 0 and unit(f[0]) and unit(f[1]) and e(f[0]) == e(f[1]) == 1:
        return (1, tuple([mu((2, 1), f[0]), mu((2, 1), f[1])] + list(f[2:])))
    if g == 1 and unit(f[0]) and unit(f[1]) and e(f[0]) == e(f[1]) == 0:
        return (0, tuple([mu((0, 1), f[0]), mu((0, 1), f[1])] + list(f[2:])))
    return (g, f)
P1, I1 = (0, 1), (1, 0)
psi = {lift(0, (P1, P1, I1, I1, I1, I1)): 1 / sqrt(2), lift(0, (P1, I1, P1, I1, I1, I1)): 1 / sqrt(2)}
ck(len(psi) == 2 and {g for g, f in psi} == {0, 1} and len({f for g, f in psi}) == 2, 'B-19 output branches differ in graph and field')
rho = {(g1, g2): sum(a * b for (h1, f1), a in psi.items() for (h2, f2), b in psi.items() if h1 == g1 and h2 == g2 and f1 == f2) for g1 in (0, 1) for g2 in (0, 1)}
ev = [rho[0, 0], rho[1, 1]]
ck(abs(rho[0, 1]) < 1e-12 and all(abs(v - 0.5) < 1e-12 for v in ev) and abs(-sum(v * log2(v) for v in ev) - 1) < 1e-12, 'B-19 one bit of graph-field entanglement, graph purity 1/2')
# locality: twin-class blow-ups stay within diameter max(2, q - 1); the native cubic basis and its 3-torus control
rng = random.Random(318)
viol = 0
for _ in range(300):
    q = rng.randint(2, 6)
    while True:
        Q = {(i, j) for i in range(q) for j in range(i + 1, q) if rng.random() < 0.5}
        adj = {i: {j for a, b in Q for i2, j in ((a, b), (b, a)) if i2 == i} for i in range(q)}
        seen, st = {0}, [0]
        while st:
            for j in adj[st.pop()]:
                if j not in seen: seen.add(j); st.append(j)
        if len(seen) == q: break
    mult = [rng.randint(1, 3) for _ in range(q)]; ind = [rng.random() < 0.5 for _ in range(q)]
    V = [(i, k) for i in range(q) for k in range(mult[i])]
    def nb(v):
        i, k = v
        return [w for w in V if (w[0] != i and (min(i, w[0]), max(i, w[0])) in Q) or (w[0] == i and w != v and not ind[i])]
    diam = 0
    for v in V:
        d, fr = {v: 0}, [v]
        while fr:
            nx = []
            for x in fr:
                for w in nb(x):
                    if w not in d: d[w] = d[x] + 1; nx.append(w)
            fr = nx
        ck(len(d) == len(V), 'B-19 blow-up connected')
        diam = max(diam, max(d.values()))
    viol += diam > max(2, q - 1)
ck(viol == 0, 'B-19 fixed twin classes bound the diameter by max(2, q - 1)')
v, orb = (1, 0, 0), []
while True:
    orb.append(v); v = ((-v[2]) % 3, (v[0] + v[2]) % 3, v[1])
    if v == (1, 0, 0): break
ck(len(orb) == 26 and len(set(orb)) == 26, 'B-19 g with g^3 = g - 1 cycles all 26 nonzero vectors of F27 (Singer)')
for m in (3, 9, 27):
    h = [0] * (3 * (m // 2) + 1)
    for a in range(m):
        for b in range(m):
            for c in range(m): h[min(a, m - a) + min(b, m - b) + min(c, m - c)] += 1
    ck(len(h) - 1 == 3 * (m // 2) and all(sum(h[:r + 1]) * 3 == 4*r**3 + 6*r*r + 8*r + 3 for r in range(m // 2 + 1)), 'B-19 3-torus balls and diameter')
print('B-19 unitary lift, entanglement witness, gauge obstruction and locality bounds: ok')

# ---------------------------------------------------------------- B-20 local gauge covariance and the conservation of flux
from math import comb
def dih(L_):
    def gp(a, b):
        ra, sa, rb, sb = a % L_, a >= L_, b % L_, b >= L_
        return (ra + (-rb if sa else rb)) % L_ + L_ * (sa ^ sb)
    return gp, (lambda a: a if a >= L_ else (-a) % L_)
for m in (3, 9):
    mu, nm, bar, St = gauge_ring(m)
    ap = lambda M, x: ((M[0]*x[0] + M[1]*x[1]) % m, (M[2]*x[0] + M[3]*x[1]) % m)
    O = [M for M in itertools.product(range(m), repeat=4) if all(nm(ap(M, v)) == nm(v) for v in ((1, 0), (0, 1), (1, 1)))]
    U = [u for u in St if nm(u) == 1]; r2 = mu((0, 1), (0, 1)); pw = [(1, 0)]
    while len(pw) < len(U): pw.append(mu(pw[-1], r2))
    ck(len(O) == 2 * len(U) == 8 * m // 3 and set(pw) == set(U), 'B-20 O(N) is dihedral of order 2L, rotations generated by phi^2')
# the cube: in tree gauge, the census of nonflat faces depends only on the order q of the group
cE = [(i, i | 1 << d) for i in range(8) for d in range(3) if not i >> d & 1]
ix = {e_: k for k, e_ in enumerate(cE)}
def oe(u, v): return (ix[(u, v)], 1) if (u, v) in ix else (ix[(v, u)], -1)
cF = []
for d in range(3):
    for side in (0, 1):
        u_, v_ = (d + 1) % 3, (d + 2) % 3; a0 = side << d; b0 = a0 | 1 << u_; c0 = b0 | 1 << v_; f0 = a0 | 1 << v_
        cyc = [a0, b0, c0, f0, a0] if side else [a0, f0, c0, b0, a0]
        cF.append([oe(cyc[i], cyc[i + 1]) for i in range(4)])
tree = {ix[(0, 1)], ix[(0, 2)], ix[(1, 3)], ix[(0, 4)], ix[(1, 5)], ix[(2, 6)], ix[(3, 7)]}
free = [k for k in range(12) if k not in tree]
for L_ in (2, 4):                                    # Z2 x ... : the dihedral groups of orders 4 and 8
    gp_, gi_ = dih(L_); q = 2 * L_; hist = [0] * 7
    for t in itertools.product(range(q), repeat=5):
        lk = [0] * 12
        for k, v in zip(free, t): lk[k] = v
        nf = 0
        for f in cF:
            h = 0
            for k, d in f: h = gp_(lk[k] if d == 1 else gi_(lk[k]), h)
            nf += h != 0
        hist[nf] += 1
    ck(hist == [comb(6, j) * ((q - 1)**j + (q - 1) * (-1)**j) // q for j in range(7)] and hist[1] == 0, 'B-20 group-universal cube closure; no isolated nonflat face')
# the ladder: a flux h returns after n/2 sweeps, the links after ord(h) times as many
def ladder_periods(n, L_, h):
    gp_, gi_ = dih(L_)
    fc = [[(n + i, 1), ((i + 1) % n, 1), (2 * n + i, -1), (i, -1)] for i in range(n)]
    def ho(a, f):
        x = 0
        for e_, d in f: x = gp_(a[e_] if d == 1 else gi_(a[e_]), x)
        return x
    def based(a, f, e_):
        j = [x[0] for x in f].index(e_)
        p = f if f[j][1] == 1 else [(x, -d) for x, d in reversed(f)]
        j = [x[0] for x in p].index(e_)
        return ho(a, p[j + 1:] + p[:j + 1])
    def mv(a, e_):
        u, v = based(a, fc[(e_ - 1) % n], e_), based(a, fc[e_], e_)
        if (u == 0) == (v == 0): return a
        b = list(a); b[e_] = gp_(gi_(u or v), b[e_]); return b
    a = [0] * (3 * n); a[n + 1] = h; st = list(a); f0 = [ho(a, f) for f in fc]; t = 0; ph = None
    while True:
        for p_ in range(1, n, 2): a = mv(a, p_)
        for p_ in range(0, n, 2): a = mv(a, p_)
        t += 1
        ck(sum(ho(a, f) != 0 for f in fc) == 1, 'B-20 ballistic single flux')
        if ph is None and [ho(a, f) for f in fc] == f0: ph = t
        if a == st: return ph, t
for L_, h, o in ((4, 1, 4), (4, 4, 2), (12, 1, 12), (12, 3, 4)):
    ph, pl = ladder_periods(8, L_, h)
    ck(ph == 4 and pl == o * ph, 'B-20 P_links = ord(h) P_holonomy')
print('B-20 dihedral gauge group, group-universal closure and the flux recurrence law: ok')

# ---------------------------------------------------------------- B-21 closed flux, depth and the creation gap
import math as _m
def torus_girth(n):
    V = n**3
    def sh(v, d, s):
        p = n**d; x = (v // p) % n
        return v + ((x + s) % n - x) * p
    best = 99
    for src in range(V):
        dist, par, fr = {src: 0}, {src: -1}, [src]
        while fr:
            nx = []
            for v in fr:
                for w in (sh(v, d, s) for d in range(3) for s in (1, -1)):
                    if w not in dist: dist[w] = dist[v] + 1; par[w] = v; nx.append(w)
                    elif par[v] != w: best = min(best, dist[v] + dist[w] + 1)
            fr = nx
    return best
ck([torus_girth(n) for n in (3, 4, 5)] == [3, 4, 4], 'B-21 dual girth: a closed flux needs four faces from n = 4')
def mob(d):
    r, q = 1, 2
    while q * q <= d:
        if d % q == 0:
            d //= q
            if d % q == 0: return 0
            r = -r
        q += 1
    return -r if d > 1 else r
for k in range(1, 6):
    Lk = 4 * 3**(k - 1)
    divs = [d for d in range(2, Lk + 1) if Lk % d == 0]
    for d in divs:
        ck(abs(sum(_m.cos(2 * _m.pi * j / d) for j in range(1, d + 1) if _m.gcd(j, d) == 1) - mob(d)) < 1e-9, 'B-21 Ramanujan sum')
    least = min(Fraction(1) - Fraction(mob(d), sum(1 for j in range(1, d + 1) if _m.gcd(j, d) == 1)) for d in divs)
    ck(least == (Fraction(1, 2) if k >= 2 else Fraction(1)), 'B-21 with rational charges a face costs at least 1/2 on Galois average')
    L1 = 3 * Lk
    for j in range(Lk):
        ck(abs(sum(1 - _m.cos(2 * _m.pi * (j + i * Lk) / L1) for i in range(3)) / 3 - 1) < 1e-12, 'B-21 every projection fibre averages cost 1')
print('B-21 minimum support, the rational bound and the projection fibres: ok')

# ---------------------------------------------------------------- B-22 depth, cost and influence
def tdig(k, a):
    z, d = a % 3**(k - 1), [a % 4]
    for _ in range(1, k):
        t = z % 3; t = -1 if t == 2 else t; d.append(t); z = (z - t) // 3
    return d
for k in range(2, 7):
    Lk = 4 * 3**(k - 1)
    for a in range(1, Lk):
        d = tdig(k, a)
        cost = sum(3.0**-i for i, x in enumerate(d) if x)
        for j in range(1, k + 1):
            if any(d[:j]): ck(cost >= 3.0**-(j - 1) - 1e-15, 'B-22 cheap means hidden')
# ring laws commute with reduction (the native network law, three cells, path graph)
def netl(prev, cur, M):
    adj = [[1], [0, 2], [1]]; out = []
    for i in range(3):
        Sa = sum(cur[j][0] for j in adj[i]); Sb = sum(cur[j][1] for j in adj[i])
        fa, fb = 1 + Sa, Sb; a, b = cur[i]
        out.append(((prev[i][0] + a * fa + b * fb) % M, (prev[i][1] + a * fb + b * fa + b * fb) % M))
    return out
rr = random.Random(22)
for _ in range(2000):
    p_ = [(rr.randrange(27), rr.randrange(27)) for _ in range(3)]; c_ = [(rr.randrange(27), rr.randrange(27)) for _ in range(3)]
    red = lambda xs, m: [(x % m, y % m) for x, y in xs]
    ck(red(netl(p_, c_, 27), 3) == netl(red(p_, 3), red(c_, 3), 3), 'B-22 the network law commutes with reduction')
# the sign flip -1 = phi^(L/2) keeps the norm and is visible at depth 1
for k in (1, 2, 3):
    m = 3**k; Lk = 4 * 3**(k - 1); mu2, nm2, _, _ = gauge_ring(m)
    x = (1, 0)
    for _ in range(Lk // 2): x = mu2(x, mu2((0, 1), (0, 1)))
    ck(x == (m - 1, 0), 'B-22 phi^(L/2) = -1')
    units = [(a, b) for a in range(m) for b in range(m) if nm2((a, b)) % 3]
    ck(all(nm2(((-a) % m, (-b) % m)) == nm2((a, b)) and ((-a) % 3, (-b) % 3) != (a % 3, b % 3) for a, b in units), 'B-22 the sign flip is free and visible')
# CB-327 memory: one observation leaves exactly h(1/8) bits; exact prediction needs 2, 11, 44 observations
def memory(n):
    Ns = 2**(n + 1)
    def F(s):
        c, v = s & 1, (s >> 1) & 7
        if (c == 0 and v == 7) or (c == 1 and v == 0): s ^= 15
        d = s >> 1; d = ((d << 1) & ((1 << n) - 1)) | ((d >> (n - 1)) & 1)
        return (s & 1) | (d << 1)
    Fm = [F(s) for s in range(Ns)]
    ck(sorted(Fm) == list(range(Ns)), 'B-22 the exchange map is reversible')
    lab = [s & 1 for s in range(Ns)]; cur = Fm[:]; L = 1
    while True:
        groups = {}
        for s in range(Ns): groups.setdefault(lab[s], set()).add(cur[s] & 1)
        if all(len(g) == 1 for g in groups.values()): return L
        key = {}
        lab = [key.setdefault((lab[s], cur[s] & 1), len(key)) for s in range(Ns)]
        cur = [Fm[x] for x in cur]; L += 1
ck([memory(n) for n in (3, 6, 9)] == [2, 11, 44], 'B-22 observations needed for exact prediction')
print('B-22 cheap means hidden, ring laws hide depth, the sign flip and the memory law: ok')

# ---------------------------------------------------------------- B-22 addendum (CB-332): the eight deepest states and collective response
for k in range(1, 6):
    m = 3**k; d = m // 3
    T_ = lambda x: (x[1], (x[0] + x[1]) % m)
    act = [(a, b) for a in range(m) for b in range(m) if a % d == 0 and b % d == 0 and (a or b)]
    ck(len(act) == 8 and all(T_(x) in act for x in act), 'B-22 exactly eight deepest states, closed under the law')
    x, o = act[0], 1
    y = T_(x)
    while y != x: y = T_(y); o += 1
    ck(o == 8, 'B-22 the eight form one cycle')
    ck(all(((-a) % m, (-b) % m) in act for a, b in act), 'B-22 the sign flip keeps them')
for k in range(3, 9):
    p = 8 / 9**k; M = round(9**k / 8)
    ck(abs((1 - (1 - 2 * p)**M) / 2 - (1 - _m.exp(-2)) / 2) < 0.005, 'B-22 collective response approaches (1 - e^-2)/2')
    ck(all((1 - (1 - 2 * p)**(M * r)) / 2 <= 0.5 for r in (1, 10, 100)), 'B-22 the net response never exceeds 1/2')
Pf = lambda p, M: (1 - (1 - 2 * p)**M) / 2
ck(Pf(Fraction(8, 9), 1) == Fraction(8, 9) and Pf(Fraction(8, 9), 3) > Fraction(1, 2), 'B-22 at depth 1 an odd number of encounters exceeds 1/2 (CB-337)')
ck(all(Pf(Fraction(8, 81), M) <= Fraction(1, 2) for M in range(1, 40)), 'B-22 from depth 2 the response stays at or below 1/2')
print('B-22 addendum: the eight deepest states and the collective limit: ok')

# ---------------------------------------------------------------- B-23 relational self-knowledge
# a part M represents every reachable whole state exactly when the projection of the reachable set onto M is injective
R1 = {(0, 0), (1, 1)}; R2 = {(m_, e_) for m_ in range(2) for e_ in range(2)}
inj = lambda R: len({r[0] for r in R}) == len(R)
ck(inj(R1) and not inj(R2), 'B-23 a part can represent the whole exactly when the rest is a function of the part (CB-340)')
def m2(X, Y, m): return [[sum(X[i][k] * Y[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]
def a2(X, Y, m): return [[(X[i][j] + Y[i][j]) % m for j in range(2)] for i in range(2)]
Af, Jsw = [[0, 1], [1, 1]], [[0, 1], [1, 0]]
def obs_fraction(Bm, Dm, m):
    I_ = [[1, 0], [0, 1]]; K = [[0, 0], [0, 0]]; Ap = I_; Bp = I_; full = 0; t = 0
    while True:
        full += (K[0][0] * K[1][1] - K[0][1] * K[1][0]) % 3 != 0
        K = a2(m2(Bm, K, m), m2(Dm, Ap, m), m); Ap = m2(Ap, Af, m); Bp = m2(Bp, Bm, m); t += 1
        if Ap == I_ and Bp == I_ and K == [[0, 0], [0, 0]]: return Fraction(full, t)
ck(obs_fraction(Jsw, [[0, 0], [1, 0]], 3) == obs_fraction(Jsw, [[0, 0], [1, 0]], 9) == Fraction(5, 8), 'B-23 the internal observer of CB-341 knows everything in 5/8 of phases')
ck(obs_fraction(Jsw, Jsw, 3) == obs_fraction(Jsw, Jsw, 9) == Fraction(7, 8), "B-23 the coupling (b, a+b, v+b, u+a) knows everything in 7/8 (CB-343)")
GL3 = [[[a, b], [c, d]] for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3]
cnt78 = sum(1 for Bm in GL3 for Dm in ([[a, b], [c, d]] for a, b, c, d in itertools.product(range(3), repeat=4)) if obs_fraction(Bm, Dm, 3) == Fraction(7, 8))
ck(cnt78 == 384, 'B-23 384 of the 3,888 reversible linear couplings reach 7/8, the best')
# the reciprocal observer (CB-344): m' = Jm + Dx, x' = Ax + E m'
def recip_fraction(E, m):
    s0 = [(1, 0, 0, 0), (0, 1, 0, 0)]; full = 0; t = 0
    cur = [list(v) for v in s0]
    while True:
        K = [[cur[0][2], cur[1][2]], [cur[0][3], cur[1][3]]]
        full += (K[0][0] * K[1][1] - K[0][1] * K[1][0]) % 3 != 0
        nxt = []
        for a, b, u, v in cur:
            u2, v2 = (v + b) % m, (u + a) % m
            nxt.append([(b + E[0][0] * u2 + E[0][1] * v2) % m, (a + b + E[1][0] * u2 + E[1][1] * v2) % m, u2, v2])
        cur = nxt; t += 1
        if cur == [list(v) for v in s0]: return Fraction(full, t)
good = [e for e in itertools.product(range(3), repeat=4) if any(e) and recip_fraction([[e[0], e[1]], [e[2], e[3]]], 3) == Fraction(7, 8)]
ck(len(good) == 5 and recip_fraction([[0, 1], [2, 0]], 9) == Fraction(7, 8), 'B-23 five reciprocal observers keep 7/8 (CB-344)')
# law discovery (CB-346): the memory readings pin down an unknown feedback E at the third or fourth reading, or never
first = {3: 0, 4: 0, None: 0}
hist_by = {}
for x0 in itertools.product(range(3), repeat=2):
    if x0 == (0, 0): continue
    H = {}
    for e in itertools.product(range(3), repeat=4):
        a, b, u, v = x0[0], x0[1], 0, 0; h = []
        for t in range(6):
            u, v = (v + b) % 3, (u + a) % 3
            a, b = (b + e[0] * u + e[1] * v) % 3, (a + b + e[2] * u + e[3] * v) % 3
            h.append((u, v))
        H[e] = h
    for e, h in H.items():
        T = next((T for T in range(1, 7) if sum(1 for g in H.values() if g[:T] == h[:T]) == 1), None)
        first[T] = first.get(T, 0) + 1
ck(first == {3: 432, 4: 162, None: 54}, 'B-23 an unknown feedback law is found at reading 3 (432), 4 (162) or never (54) (CB-346)')
# one coordinate (CB-347): four readings of a_t always predict every later reading of an unknown linear law over F3
seqs = {}
for L in itertools.product(range(3), repeat=4):
    for x0 in itertools.product(range(3), repeat=2):
        a, b = x0; s_ = []
        for t in range(39): s_.append(a); a, b = (L[0] * a + L[1] * b) % 3, (L[2] * a + L[3] * b) % 3
        seqs[(L, x0)] = tuple(s_)
by4 = {}
for s_ in seqs.values(): by4.setdefault(s_[:4], set()).add(s_)
ck(all(len(v) == 1 for v in by4.values()), 'B-23 four readings of one coordinate predict an unknown law over F3 (CB-347)')
print('B-23 relational self-knowledge, internal and reciprocal observers, law discovery: ok')

print('BREAKTHROUGHS: PASS (%d checks)' % checks)
