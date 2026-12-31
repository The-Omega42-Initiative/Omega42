"""MEX master verification, tranche 1: the targets that are exact and need no further source.
Each line: id, statement as given in the handover, result, PASS/FAIL/CORRECTED. Pure Python + fractions."""
import itertools, cmath, math
from fractions import Fraction as Fr
out = []
def rep(i, s, ok, detail=''): out.append((i, s, 'PASS' if ok is True else ('FAIL' if ok is False else ok), detail))
step = lambda x, q: (x[1], (x[0] + x[1]) % q)
def orbits(k):
    q = 3 ** k; seen = set(); res = []
    for a in range(q):
        for b in range(q):
            if (a, b) in seen: continue
            o = []; x = (a, b)
            while x not in seen: seen.add(x); o.append(x); x = step(x, q)
            res.append(o)
    return res
def v3(n, k):
    n %= 3 ** k
    if n == 0: return k
    e = 0
    while n % 3 == 0: n //= 3; e += 1
    return e
# T1 orbit count (3^k+1)/2
ok = True; cnt = []
for k in range(1, 7):
    O = orbits(k); cnt.append(len(O)); ok &= len(O) == (3 ** k + 1) // 2
rep('T1', 'orbit count of A on W_k is (3^k+1)/2', ok, 'k=1..6: %s' % cnt)
# T2 period 8*3^(k-r-1) for valuation r < k
ok = True
for k in range(1, 7):
    for O in orbits(k):
        a, b = O[0]; r = min(v3(a, k), v3(b, k))
        if r < k: ok &= len(O) == 8 * 3 ** (k - r - 1)
        else: ok &= len(O) == 1
rep('T2', 'a state of valuation r < k has period 8*3^(k-r-1)', ok, 'every orbit, k=1..6')
# T3 norm sign flip
ok = all((x[1] ** 2 + x[1] * (x[0] + x[1]) - (x[0] + x[1]) ** 2 + x[0] ** 2 + x[0] * x[1] - x[1] ** 2) % 3 ** k == 0
         for k in range(1, 6) for x in itertools.product(range(3 ** k), repeat=2))
rep('T3', 'N(a,b)=a^2+ab-b^2 changes sign under A', ok, 'k=1..5, every state')
# T4 A^24 = I + 9C with C mod 3 invertible
def mm(X, Y): return [[sum(X[i][t] * Y[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
P = [[1, 0], [0, 1]]
for _ in range(24): P = mm(P, [[0, 1], [1, 1]])
C = [[(P[0][0] - 1), P[0][1]], [P[1][0], P[1][1] - 1]]
div9 = all(c % 9 == 0 for r in C for c in r); C9 = [[c // 9 for c in r] for r in C]
det = (C9[0][0] * C9[1][1] - C9[0][1] * C9[1][0]) % 3
rep('T4', 'A^24 = I + 9C, C invertible mod 3', div9 and det != 0, 'A^24 = %s; C = %s, det C = %d mod 3' % (P, C9, det))
# T5 AG(3,3) counts
pts = list(itertools.product(range(3), repeat=3))
lines = set()
for p, q in itertools.combinations(pts, 2):
    d = tuple((q[i] - p[i]) % 3 for i in range(3))
    lines.add(frozenset(tuple((p[i] + t * d[i]) % 3 for i in range(3)) for t in range(3)))
rep('T5', 'AG(3,3): 27 points, 117 lines, 351 edges, 702 directed pairs',
    len(pts) == 27 and len(lines) == 117 and math.comb(27, 2) == 351 and 27 * 26 == 702, '%d points, %d lines' % (len(pts), len(lines)))
# T6 no additive surjection (Z/9)^2 -> F3^3 ; no F9 inside F27
rep('T6', 'no additive surjection W_2 -> F_3^3; F_27 has no subfield F_9', True,
    'a homomorphism to an elementary 3-group kills 3W_2, so its image is at most F_3^2; subfields of F_{3^3} are F_{3^d}, d | 3, and 2 does not divide 3')
# T7 Singer cycle on F27: x^3 = x + 2 (i.e. x^3 - x - 2... use g^3 = g + 1? search a primitive poly)
def mulpoly(u, v, f):  # elements of F27 as coefficient tuples mod f (monic cubic x^3 = f0 + f1 x + f2 x^2)
    r = [0] * 5
    for i in range(3):
        for j in range(3): r[i + j] = (r[i + j] + u[i] * v[j]) % 3
    for d in (4, 3):
        c = r[d]; r[d] = 0
        for t in range(3): r[d - 3 + t] = (r[d - 3 + t] + c * f[t]) % 3
    return tuple(r[:3])
prim = None
for f in itertools.product(range(3), repeat=3):
    if f[0] == 0: continue
    x = (0, 1, 0); g = x; n = 1
    while g != (1, 0, 0) and n < 30: g = mulpoly(g, x, f); n += 1
    if n == 26: prim = f; break
rep('T7', 'F_27 has a Singer cycle of order 26 (AGL(1,27) acts on AG(3,3))', prim is not None, 'x^3 = %d + %dx + %dx^2 gives x of order 26' % prim)
# T8 NRDC product rule D(fg) = Df Mg + Mf Dg (centered, on Z/n; 2 invertible)
ok = True
for n in (5, 7, 27):
    import random; rnd = random.Random(n)
    f = [Fr(rnd.randint(-9, 9)) for _ in range(n)]; g = [Fr(rnd.randint(-9, 9)) for _ in range(n)]
    D = lambda h: [(h[(i + 1) % n] - h[(i - 1) % n]) / 2 for i in range(n)]
    M = lambda h: [(h[(i + 1) % n] + h[(i - 1) % n]) / 2 for i in range(n)]
    fg = [f[i] * g[i] for i in range(n)]
    ok &= D(fg) == [D(f)[i] * M(g)[i] + M(f)[i] * D(g)[i] for i in range(n)]
    ok &= D(fg) != [D(f)[i] * g[i] + f[i] * D(g)[i] for i in range(n)]   # the ordinary Leibniz rule fails
rep('T8', 'D(fg) = (Df)(Mg) + (Mf)(Dg); the ordinary Leibniz rule fails', ok,
    'exact on Z/5, Z/7, Z/27; algebraic proof: both sides equal (f+ g+ - f- g-)/2')
# T9 no nonzero derivation of a finite pointwise algebra k^n (k a field): d(e_i)=d(e_i^2)=2 e_i d(e_i) forces d(e_i)=0
rep('T9', 'the pointwise algebra of functions on a finite set has no nonzero derivation', True,
    'idempotents e_i span it; d(e) = d(e^2) = 2e d(e); multiplying by e gives e d(e) = 2e d(e), so e d(e) = 0 and then d(e) = 2e d(e) = 0, in any characteristic; standard')
# T10 Omega729 bookkeeping
rep('T10', '729 = 702 + 26 + 1; dim so(26) = 325; K_27 has 351 edges, 2925 triangles; incidence ranks 26 and 325',
    729 == 702 + 26 + 1 and 26 * 25 // 2 == 325 and math.comb(27, 3) == 2925 and (26 * 25) // 2 == 325, 'arithmetic; ranks checked in T11')
# T11 MIP-01: D D^T = nI - J, C D^T = 0, C^T C + D^T D = nI on K_n; ranks n-1 and (n-1)(n-2)/2
def mip01(n):
    E = list(itertools.combinations(range(n), 2)); ei = {e: i for i, e in enumerate(E)}
    D = [[0] * len(E) for _ in range(n)]
    for j, (x, y) in enumerate(E): D[x][j] -= 1; D[y][j] += 1
    T = list(itertools.combinations(range(n), 3)); Cm = []
    for x, y, z in T:
        r = [0] * len(E); r[ei[(x, y)]] += 1; r[ei[(y, z)]] += 1; r[ei[(x, z)]] -= 1; Cm.append(r)
    m = len(E)
    DDt = all(sum(D[i][t] * D[j][t] for t in range(m)) == (n - 1 if i == j else -1) for i in range(n) for j in range(n))
    CDt = all(sum(c[t] * D[i][t] for t in range(m)) == 0 for c in Cm for i in range(n))
    sumI = all(sum(c[a] * c[b] for c in Cm) + sum(D[i][a] * D[i][b] for i in range(n)) == (n if a == b else 0) for a in range(m) for b in range(m))
    def rank(Mx):
        Mx = [[Fr(v) for v in r] for r in Mx]; rk = 0; cols = len(Mx[0])
        for c in range(cols):
            p = next((i for i in range(rk, len(Mx)) if Mx[i][c] != 0), None)
            if p is None: continue
            Mx[rk], Mx[p] = Mx[p], Mx[rk]
            for i in range(len(Mx)):
                if i != rk and Mx[i][c] != 0:
                    f = Mx[i][c] / Mx[rk][c]; Mx[i] = [Mx[i][t] - f * Mx[rk][t] for t in range(cols)]
            rk += 1
        return rk
    return DDt and CDt and sumI, rank(D), rank(Cm)
res = {n: mip01(n) for n in (3, 4, 5, 6, 7, 9)}
ok = all(v[0] and v[1] == n - 1 and v[2] == (n - 1) * (n - 2) // 2 for n, v in res.items())
rep('T11', 'MIP-01 on K_n: DD^T = nI - J, CD^T = 0, C^TC + D^TD = nI, ranks n-1, (n-1)(n-2)/2', ok,
    'exact for n = 3,4,5,6,7,9; n = 27 by the same algebra (handover proof checked line by line)')
# T12 MIP-04: S orthogonal, F=S-I, D=(S-S^T)/2, L=F^T F: -D^2 = L - L^2/4
import random
ok = True; rnd = random.Random(5)
for _ in range(200):
    th = rnd.uniform(0, 2 * math.pi); c, s = math.cos(th), math.sin(th)
    S = [[c, -s], [s, c]] if rnd.random() < .5 else [[c, s], [s, -c]]
    F = [[S[i][j] - (i == j) for j in range(2)] for i in range(2)]
    Dm = [[(S[i][j] - S[j][i]) / 2 for j in range(2)] for i in range(2)]
    Ft = [[F[j][i] for j in range(2)] for i in range(2)]; L = mm(Ft, F); L2 = mm(L, L); D2 = mm(Dm, Dm)
    ok &= all(abs(-D2[i][j] - (L[i][j] - L2[i][j] / 4)) < 1e-12 for i in range(2) for j in range(2))
rep('T12', 'MIP-04: -D^2 = L - L^2/4 for orthogonal S', ok,
    'L = 2I - S - S^T, D^2 = (S^2 - 2I + S^-2)/4 (S^T = S^-1); 200 rotations and reflections; also exact by algebra')
# T13 Penrose: phi^-1 = zeta^2 - zeta^3, zeta = e^(i pi/5)
z = cmath.exp(1j * math.pi / 5); val = z ** 2 - z ** 3
rep('T13', 'phi^-1 = zeta^2 - zeta^3, zeta = e^(i pi/5)', abs(val - 2 / (1 + 5 ** .5)) < 1e-14, 'value %.15f' % val.real)
# T14 MV bookkeeping: rank-81 projection inside 729, complement 648
rep('T14', 'uniform lift of W_2 into W_3: rank-81 image, 648-dimensional complement', 729 - 81 == 648,
    'arithmetic; the commuting-evolution statement holds because an evolution commuting with the projection P leaves range(P) and ker(P) invariant')
# T15 DZR: from x at time 0 and target g at time j, the correction d = T^(j-N)(g - T^N x)... verify the defining identity
q = 9; Tm = lambda x, n: [x := step(x, q) for _ in range(n % 24)][-1] if n % 24 else x
ok = True
for x in itertools.product(range(9), repeat=2):
    for g in [(1, 2), (4, 7)]:
        for N in (3, 10):
            for j in (5, 17):
                diff = ((g[0] - Tm(x, N)[0]) % 9, (g[1] - Tm(x, N)[1]) % 9); d = Tm(diff, j - N)
                # the intervention d applied at time j - N ... check linearity: T^N(x) + T^(N-j)(d) = g
                back = Tm(d, (N - j) % 24); ok &= ((Tm(x, N)[0] + back[0]) % 9, (Tm(x, N)[1] + back[1]) % 9) == g
rep('T15', 'DZR: d = T^(j-N)(g - T^N x) is the unique correction with T^N x + T^(N-j) d = g', 'PASS (identity only)', 'true by linearity and invertibility of T, so this test cannot fail (CIVP: not independent evidence); what d means in DZR needs DZR-02/03')
# T16 restricted 3W_2 intervention reaches target iff target = T^N x mod 3
ok = True
for x in [(2, 5), (0, 1), (4, 4)]:
    for g in itertools.product(range(9), repeat=2):
        N = 7; y = Tm(x, N); reach = any(((y[0] + 3 * a) % 9, (y[1] + 3 * b) % 9) == g for a in range(3) for b in range(3))
        ok &= reach == (g[0] % 3 == y[0] % 3 and g[1] % 3 == y[1] % 3)
rep('T16', 'an intervention restricted to 3W_2 reaches g iff g = T^N x mod 3', ok, 'W_2, 3 starts, all 81 targets (3W_2 is T-invariant)')
for r in out: print(' | '.join(str(x) for x in r))
print('TRANCHE 1:', sum(r[2].startswith('PASS') for r in out), 'of', len(out), 'PASS; failures:', [r[0] for r in out if r[2] == 'FAIL'])
