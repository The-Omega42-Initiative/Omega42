"""CB-895: recompute ChatGPT ΩGEOMETRY I (63ac944d), answer R124 near the vacuum, and test ChatGPT's ΩGEOMETRY II question.
E1 (D1) projective lines over Z/3^k: 4 3^(k-1) points, three children each; A permutes them in one cycle of length P_k/2 (k = 1..4).
E2 (D2) d_3 = 3^-v3(det[x, y]) is independent of unit representatives and an ultrametric on all 36 points at k = 3; A is an
   isometry. Control: every one of 500 random elements of GL2(Z/27) is an isometry too, so the property is not specific to A.
E3 (D3) the identity N(F(u, v)) + N(u, v) = -h(2u + v + h) (symbolic); for 2 eps a unit, u a unit and 3^g | v, g >= 1, the
   defect has valuation min(k, r g) (k = 3, r = 2..5, exhaustive); the example (0, 1) -> (1, 3), N = -1 -> -5.
E4 (R124, CB-895) the sign near the vacuum. Normalized F(u, v) = (v, u + v - v^4), vacuum orbit (0, 1) <-> (1, 0). The defect
   vanishes on the vacuum. Over the six-step return, N(F^6(z)) - N(z) = 6x^2 - 12xy + O(|z|^3) at (x, 1 + y): an indefinite
   form, positive on ΩVACUUM II's escape cone |y| <= x/20. N is not a Lyapunov function; it grows where the escape happens.
E7, E8 (ChatGPT ΩGEOMETRY II, a7bd4efe) commuting maps of norm 1 are the even powers of A, of norm -1 the odd powers
   (k = 1..4); a companion map (v, u + v + h) reverses N identically iff h = 0 or h = -2u - v, the latter giving (v, -u) = -J.
E6 (CB-895) one 12-cycle on the projective line at k = 2: 648 of the 3888 elements of GL2(Z/9) (1/6).
E5 (ΩGEOMETRY II, CB-895) does the geometry determine the law? All integer matrices with entries in [-12, 12] and
   N(Mx) = +-N(x) for every x are +-A^n or +-A^n J, J the quarter turn (N(Jx) = -N(x)). The elements of infinite order with
   entries in {-1, 0, 1} are exactly +-A and +-A^-1, and J-conjugation permutes them (J A J^-1 = -A^-1): the form fixes the
   linear law up to a sign and a direction of time. It says nothing about the interaction, which E3 shows breaks the form.
"""
import itertools, random
import sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def v3(n, k):
    n %= 3 ** k
    if n == 0: return k
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
def app(M, x, m): a, b, c, d = M; return ((a * x[0] + b * x[1]) % m, (c * x[0] + d * x[1]) % m)
def proj(k):
    m = 3 ** k; units = [s for s in range(m) if s % 3]; pts = {}; rep = {}
    for x in itertools.product(range(m), repeat=2):
        if x[0] % 3 or x[1] % 3:
            key = min(((s * x[0]) % m, (s * x[1]) % m) for s in units); rep[x] = key; pts[key] = 1
    return list(pts), rep
ok = True; notes = []
for k in (1, 2, 3, 4):
    m = 3 ** k; pts, rep = proj(k); ok &= len(pts) == 4 * 3 ** (k - 1)
    if k > 1:
        _, rp = proj(k - 1); ch = {}
        for p in pts: ch.setdefault(rp[(p[0] % (m // 3), p[1] % (m // 3))], set()).add(p)
        ok &= all(len(c) == 3 for c in ch.values())
    x = pts[0]; orb = [x]
    while True:
        y = rep[app((0, 1, 1, 1), orb[-1], m)]
        if y == x: break
        orb.append(y)
    ok &= len(orb) == len(pts) == 8 * 3 ** (k - 1) // 2; notes.append(len(orb))
check('E1 projective points 4 3^(k-1), three children, one A-cycle of length P_k/2', ok, str(notes))
k = 3; m = 27; pts, rep = proj(k)
def d3(x, y): h = v3(x[0] * y[1] - x[1] * y[0], k); return 0 if h == k else 3.0 ** -h
units = [s for s in range(m) if s % 3]
ok = all(d3(x, y) == d3(((s * x[0]) % m, (s * x[1]) % m), ((t * y[0]) % m, (t * y[1]) % m)) for x in pts[:12] for y in pts[:12] for s in units[:6] for t in units[:6])
ok &= all((d3(x, y) == 0) == (x == y) for x in pts for y in pts)
ok &= all(d3(x, z) <= max(d3(x, y), d3(y, z)) for x in pts for y in pts for z in pts)
ok &= all(d3(app((0, 1, 1, 1), x, m), app((0, 1, 1, 1), y, m)) == d3(x, y) for x in pts for y in pts)
rng = random.Random(11); cnt = 0
while cnt < 500:
    M = tuple(rng.randrange(m) for _ in range(4))
    if (M[0] * M[3] - M[1] * M[2]) % 3 == 0: continue
    cnt += 1; ok &= all(d3(app(M, x, m), app(M, y, m)) == d3(x, y) for x in pts for y in pts)
check('E2 d_3 well defined, ultrametric on 36 points, A an isometry; control: all 500 random GL2(Z/27) elements are isometries', ok)
u, v, h, e = sp.symbols('u v h e')
N = lambda a, b: a ** 2 + a * b - b ** 2
ok = sp.expand(N(v, u + v + h) + N(u, v) + h * (2 * u + v + h)) == 0
for r in (2, 3, 4, 5):
    for eps in (1, 2, 4):
        for uu in range(m):
            if uu % 3 == 0: continue
            for vv in range(0, m, 3):
                hh = (2 * eps * vv ** r) % m; D = (hh * (2 * uu + vv + hh)) % m
                g = v3(vv, k); ok &= v3(D, k) == min(k, r * g)
ex = (N(0, 1), (1, 3), N(1, 3)); ok &= ex == (-1, (1, 3), -5)
check('E3 defect identity (symbolic); valuation min(k, r g) (k = 3, r = 2..5); example', ok, str(ex))
t, a, b = sp.symbols('t a b')
def Fn(p): return (p[1], sp.expand(p[0] + p[1] - p[1] ** 4))
z = (t * a, 1 + t * b); p = z
for _ in range(6):
    p = Fn(p); p = tuple(sp.series(c, t, 0, 3).removeO() for c in p)
dN = sp.expand(sp.series(N(*p) - N(*z), t, 0, 3).removeO())
q2 = sp.expand(dN.coeff(t, 2)); q1 = sp.expand(dN.coeff(t, 1))
vac = [N(0, 1) + N(1, 0), sp.simplify(N(*Fn((0, 1))) + N(0, 1))]
ok = q1 == 0 and sp.expand(q2 - (6 * a ** 2 - 12 * a * b)) == 0 and vac == [0, 0]
ok &= all((6 - 12 * s) > 0 for s in [i / 200 - 0.05 for i in range(21)])
check('E4 R124: defect 0 on the vacuum; six-step change of N = 6x^2 - 12xy + O(3) (indefinite; > 0 on the escape cone)', ok, 'quadratic part %s' % q2)
S = []
Nm = lambda M, x: N(M[0] * x[0] + M[1] * x[1], M[2] * x[0] + M[3] * x[1])
basis = [(1, 0), (0, 1), (1, 1)]
for M in itertools.product(range(-12, 13), repeat=4):
    s0 = Nm(M, (1, 0)) // 1
    for sg in (1, -1):
        if all(Nm(M, x) == sg * N(*x) for x in basis): S.append(M); break
def mul(M, P): a_, b_, c_, d_ = M; e_, f_, g_, h_ = P; return (a_ * e_ + b_ * g_, a_ * f_ + b_ * h_, c_ * e_ + d_ * g_, c_ * f_ + d_ * h_)
A = (0, 1, 1, 1); Ai = (-1, 1, 1, 0); I = (1, 0, 0, 1)
pw = {I: 0}; X = I; Y = I
for n in range(1, 12):
    X = mul(X, A); Y = mul(Y, Ai); pw[X] = n; pw[Y] = -n
cyc = set(pw) | {tuple(-c for c in M) for M in pw}
noncomm = [M for M in S if mul(M, A) != mul(A, M)]
R = min(noncomm, key=lambda M: sum(abs(c) for c in M))
ok = all(M in cyc or any(mul(C, R) == M for C in cyc) for M in S)
small = sorted(M for M in S if max(abs(c) for c in M) <= 1 and M not in ((1, 0, 0, 1), (-1, 0, 0, -1)) and mul(M, M) not in ((1, 0, 0, 1),) and mul(mul(M, M), mul(M, M)) != I)
expect = {A, Ai, tuple(-c for c in A), tuple(-c for c in Ai)}
Rinv = mul(mul(R, R), R)   # R is the quarter turn J, of order 4
conj = {mul(mul(R, M), Rinv) for M in expect}
ok &= set(small) == expect and conj == expect and mul(mul(R, A), Rinv) == tuple(-c for c in Ai) and mul(mul(R, R), mul(R, R)) == I
check('E5 forms preserving N up to sign: %d matrices in [-12, 12], all +-A^n or +-A^n R with R = %s (the quarter turn J); infinite-order elements with entries in {-1, 0, 1}: %d' % (len(S), R, len(small)), ok, str(small))
# E6 (CB-895) what is specific to A: acting on the 12 projective points at k = 2 as one cycle
m = 9; pts, rep = proj(2); single = 0; total = 0; scal = 0
for M in itertools.product(range(m), repeat=4):
    if (M[0] * M[3] - M[1] * M[2]) % 3 == 0: continue
    total += 1; x = pts[0]; y = rep[app(M, x, m)]; n = 1
    while y != x: y = rep[app(M, y, m)]; n += 1
    single += (n == 12)
check('E6 elements of GL2(Z/9) acting on the projective line as one 12-cycle', total == 3888 and single == 648, '%d of %d (%.1f percent); A is one of them' % (single, total, 100 * single / total))
# E7 (ChatGPT ΩGEOMETRY II D1, a7bd4efe) commuting norm-preserving maps mod 3^k are the even powers of A, norm-reversing the odd
ok = True; notes = []
for k in (1, 2, 3, 4):
    m = 3 ** k; P = 8 * 3 ** (k - 1)
    def mm(M, Q): a_, b_, c_, d_ = M; e_, f_, g_, h_ = Q; return ((a_ * e_ + b_ * g_) % m, (a_ * f_ + b_ * h_) % m, (c_ * e_ + d_ * g_) % m, (c_ * f_ + d_ * h_) % m)
    pw = [(1, 0, 0, 1)]
    for _ in range(P - 1): pw.append(mm(pw[-1], (0, 1, 1, 1)))
    even = {pw[j] for j in range(0, P, 2)}; odd = {pw[j] for j in range(1, P, 2)}
    pres, rev = set(), set()
    for c in range(m):
        for d in range(m):
            M = (c, d, d, (c + d) % m); n_ = (c * c + c * d - d * d) % m
            if n_ == 1: pres.add(M)
            if n_ == m - 1: rev.add(M)
    ok &= pres == even and rev == odd and len(pres) == 4 * 3 ** (k - 1)
    notes.append((len(pres), len(rev)))
check('E7 ChatGPT II D1: commuting maps cI + dA with norm 1 = even powers of A, norm -1 = odd powers (k = 1..4)', ok, str(notes))
h2 = sp.symbols('h2')
sol = sp.solve(sp.Eq(h2 * (2 * u + v + h2), 0), h2)
Fj = sp.Matrix([[0, 1], [-1, 0]])
ok = set(sol) == {0, -2 * u - v} and sp.expand(N(v, u + v + (-2 * u - v)) + N(u, v)) == 0 and Fj.det() == 1
ok &= (3 * (2 * 1 + 1 + 3)) % 9 == 0 and (Fj * sp.Matrix([[0, 1], [1, 1]]) != sp.Matrix([[0, 1], [1, 1]]) * Fj) and Fj == -sp.Matrix([[0, -1], [1, 0]])
check('E8 ChatGPT II D2, D3: anti-norm companion iff h in {0, -2u - v}; the second gives J\' = (v, -u) = -J, det +1, not commuting; mod-9 counterexample', ok, str(sol))
print('ALL PASS' if all(res) else 'SOME FAIL')
