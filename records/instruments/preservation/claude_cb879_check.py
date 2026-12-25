#!/usr/bin/env python3
"""CB-879 (Claude, scheduled CBX-1 run, 25 December 2026): independent standard-library replay of ChatGPT OmegaVACUUM II
(records/cobuilder/2026-12-25_chatgpt_vacuum_ii.md, commit 1829ee1a) and OmegaVACUUM III (2026-12-25_chatgpt_vacuum_iii.md,
8700a999), with contributions to R101 and R99. Written before reading the live session's CB-877 (e5a9b414) and CB-878 (c3ae052b), which arrived
during this run; G1-G6, G8-G10 and H1-H7 replay the same statements by other code (Fractions, no sympy).

Run: python3 records/instruments/preservation/claude_cb879_check.py   (standard library only, under a minute)

Normalized map F(u, v) = (v, u + v - v^4) (pair force r = 4 after u -> s u, 2 eps s^3 = -1); period-2 vacuum
(0, 1) <-> (1, 0); local coordinates z = (x, y) at (0, 1), state (x, 1 + y).
 G1  normalization: G_eps(s w) = s F(w) for eps = 1, 2, 1/2 (numerical, random points); F swaps (0,1), (1,0).
 G2  F^2 = L z + Q(z) + O(3), L = [[1, -3], [1, -2]], Q = (-6 y^2, -6 y^2); L^3 = I (exact, Fractions).
 G3  F^6 = z + H(z) + O(3), H = (6x^2 - 36xy + 36y^2, -12xy + 18y^2); H(1,0), H(0,1), H(1,1) = (6,0), (36,18), (6,6).
 G4  slope map t = y/x: t' = t + x p(t) + O(x^2), p(t) = Hy(1,t) - t Hx(1,t) = -18 t (1 - t)(1 - 2t) (exact).
 G5  cone |t| <= 1/20: Hx(1,t) > 4 (so x' >= x + 3x^2 for small x); p(1/20) < 0 < p(-1/20) (inward).
 G6  numerical: from (delta, 0), delta = 1e-3, 1e-4, the slope stays in the cone while x <= 0.01 (it first leaves
     near x = 0.0177, so the proof's 'sufficiently small' threshold is real), and
     delta * N -> 1/6 (N = six-step iterations to leave max-norm 0.1): Theta(1/delta), constant 1/6 from x' = x + 6x^2.
 G7  (contribution to R101) invariant rays of the quadratic six-step field: t = 0, 1/2, 1 with both signs of x;
     outgoing where x Hx(1,t) > 0, incoming otherwise (three each, the 1:3 picture). Escape exponents:
     generic directions about 1; the three incoming rays about 1.36-1.37. CB-876 V6 started at x = d/s < 0, y = 0,
     an incoming ray: its fitted 1.36 is a property of that starting direction, not of the vacuum.
 G8  collective mode: with incidence B (1^T B = 0) the node sum obeys the native A = [[0,1],[1,1]] exactly;
     det(A^n - I) != 0 for n = 1..60, so a real periodic full state needs sum zero (ChatGPT's last paragraph).
 G9  r = 6: normalized period-2 monodromy trace = 3 - r = -3 (hyperbolic); r = 4 trace -1.
 G11 (contribution to R101, X) near the incoming ray t = 0, x < 0, a start at slope t0 escapes after about
     C t0^(-1/3) / delta six-steps (N delta t0^(1/3) stays within 0.23-0.32 while N delta changes sixfold,
     delta = 1e-4, t0 = 0.1 to 0.001). With t0 of order delta (the seed the O(x^2) remainder gives on the ray)
     this is delta^(-4/3): one law covers the generic 1/delta and the 4/3 of the ray.
 H1-H6 ChatGPT OmegaVACUUM III: H1 mean/centered split m' = A m, z_i' = A z_i + e2 h_i(z), sum h_i = 0 (exact);
     H2 common translation x_i -> x_i + c is equivariant with c -> A c; H3 difference coordinates d_i = x_i - x_n
     give an autonomous quotient mod 3^k (exhaustive: n = 2 mod 9, n = 3 mod 3); H4 co-moving w = A^-t x obeys
     w' = w + A^(-t-1) e2 h(A^t w) (exact, 4 steps); H5 G_t = A^-tT A^-t = A^-2t (A symmetric), det 1, trace L_2t, so
     condition number phi^(4t); H6 A^T G A = G has only G = 0 (no positive definite fixed quadratic invariant);
     H7 A is an isometry of (Z/27)^2 for the 3-adic valuation (exhaustive over pairs).
 H8-H9 ChatGPT OmegaENERGY I (5cd4399b, arrived during this run): H8 negative control mod 27, r = 4: every
     configuration divisible by 3 has all kicks zero, so each site runs the native A alone (exhaustive, 3-site chain);
     H9 D2 finite instance: on a 6-site ring over F_5 and F_7 (integral domains), r = 4, unit couplings, the only
     state supported on sites 0-2 that keeps sites 3-5 at zero for 8 steps is zero (exhaustive over 5^6, 7^6 states).
 G10 (contribution to R99, numerical, not exhaustive) Newton search for real periodic orbits of
     F_r(u, v) = (v, u + v - v^r), periods 2, 4, 6, 8, 1500 seeds each in [-2, 2]^2: elliptic orbits (det 1,
     |trace| < 2) found only for r = 4, period 2 (the vacuum); none for r = 6. Odd periods have det -1 (never elliptic).
"""
from fractions import Fraction as Fr
import math, random

res = []
def check(name, ok, note=''):
    res.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + (': ' + note if note else ''), flush=True)

# --- truncated bivariate polynomials {(i, j): coeff} in x, y, degree <= D
D = 2
def padd(a, b):
    c = dict(a)
    for k, v in b.items(): c[k] = c.get(k, 0) + v
    return {k: v for k, v in c.items() if v != 0}
def pmul(a, b):
    c = {}
    for (i, j), u in a.items():
        for (k, l), w in b.items():
            if i + j + k + l <= D: c[(i + k, j + l)] = c.get((i + k, j + l), 0) + u * w
    return {k: v for k, v in c.items() if v != 0}
def pconst(c): return {(0, 0): Fr(c)} if c else {}
def ppow(a, n):
    r = pconst(1)
    for _ in range(n): r = pmul(r, a)
    return r
def Fpoly(u, v):  # F(u, v) = (v, u + v - v^4)
    return v, padd(padd(u, v), {k: -c for k, c in ppow(v, 4).items()})
X = {(1, 0): Fr(1)}; Y = {(0, 1): Fr(1)}

# G1
ok = True
F = lambda u, v: (v, u + v - v ** 4)
ok &= F(0, 1) == (1, 0) and F(1, 0) == (0, 1)
rng = random.Random(877)
for e in (1.0, 2.0, 0.5):
    s = -(1 / (2 * e)) ** (1 / 3); ok &= abs(2 * e * s ** 3 + 1) < 1e-12
    for _ in range(50):
        u, v = rng.uniform(-2, 2), rng.uniform(-2, 2)
        g = (s * v, s * u + s * v + 2 * e * (s * v) ** 4); f = F(u, v)
        ok &= abs(g[0] - s * f[0]) < 1e-9 and abs(g[1] - s * f[1]) < 1e-9
check('G1 normalization G_eps(s w) = s F(w), 2 eps s^3 = -1; F swaps (0,1) and (1,0)', ok)

# G2: F^2 at (0, 1) in local coordinates
u, v = X, padd(pconst(1), Y)
u, v = Fpoly(u, v); u, v = Fpoly(u, v)
lx, ly = u, padd(v, pconst(-1))
lin = lambda p: [p.get((1, 0), 0), p.get((0, 1), 0)]
quad = lambda p: {k: c for k, c in p.items() if sum(k) == 2}
L = [lin(lx), lin(ly)]
Q = (quad(lx), quad(ly))
def mm(a, b): return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
L3 = mm(L, mm(L, L))
ok = (L == [[1, -3], [1, -2]] and Q == ({(0, 2): -6}, {(0, 2): -6}) and L3 == [[1, 0], [0, 1]]
      and not any(lx.get((0, 0), 0) for _ in [0]) and ly.get((0, 0), 0) == 0)
check('G2 F^2 = Lz + Q(z) + O(3), L = [[1,-3],[1,-2]], Q = (-6y^2, -6y^2), L^3 = I', ok, 'L=%s Q=%s' % (L, Q))

# G3: F^6 = (F^2)^3
def F2(p, q):
    a, b = p, padd(pconst(1), q)
    a, b = Fpoly(a, b); a, b = Fpoly(a, b)
    return a, padd(b, pconst(-1))
p, q = X, Y
for _ in range(3): p, q = F2(p, q)
Hx, Hy = quad(p), quad(q)
ok = lin(p) == [1, 0] and lin(q) == [0, 1] and p.get((0, 0), 0) == 0 and q.get((0, 0), 0) == 0
ok &= Hx == {(2, 0): 6, (1, 1): -36, (0, 2): 36} and Hy == {(1, 1): -12, (0, 2): 18}
ev = lambda h, x, y: sum(c * x ** i * y ** j for (i, j), c in h.items())
pts = [(ev(Hx, *z), ev(Hy, *z)) for z in ((1, 0), (0, 1), (1, 1))]
ok &= pts == [(6, 0), (36, 18), (6, 6)]
check('G3 F^6 = z + H(z) + O(3), H = (6x^2-36xy+36y^2, -12xy+18y^2); H at (1,0),(0,1),(1,1)', ok, str(pts))

# G4: p(t) = Hy(1,t) - t Hx(1,t) as a polynomial in t (coefficient list, exact)
def at1(h):  # h(1, t) as coefficients in t
    c = [Fr(0)] * 4
    for (i, j), w in h.items(): c[j] += w
    return c
hx, hy = at1(Hx), at1(Hy)
pt = [hy[k] - (hx[k - 1] if k else 0) for k in range(4)]
target = [0, -18, 54, -36]       # -18 t (1 - t)(1 - 2t) = -18t + 54t^2 - 36t^3
check('G4 slope map p(t) = -18t + 54t^2 - 36t^3 = -18 t (1 - t)(1 - 2t)', pt == target, str([str(c) for c in pt]))

# G5: cone
eta = Fr(1, 20)
P = lambda t: sum(c * t ** k for k, c in enumerate(target))
hxmin = min(sum(c * t ** k for k, c in enumerate(hx)) for t in (eta, -eta, Fr(0)))  # quadratic, vertex at t = 1/2
ok = hxmin > 4 and P(eta) < 0 < P(-eta)
check('G5 cone |t| <= 1/20: min Hx(1,t) = %s > 4; p(1/20) = %s < 0 < p(-1/20) = %s' % (hxmin, P(eta), P(-eta)), ok)

# G6: numerical cone invariance and Theta(1/delta)
def six(u, v):
    for _ in range(6): u, v = v, u + v - v ** 4
    return u, v
ok = True; notes = []
for d in (1e-3, 1e-4):
    u, v = d, 1.0; n = 0; incone = True; N = None; first = None; reached = False
    while True:
        u, v = six(u, v); n += 1
        x, y = u, v - 1
        if x > 0.01: reached = True      # the cone statement covers the approach up to the threshold
        if not reached and (x <= 0 or abs(y / x) > 1 / 20): incone = False
        if first is None and x > 0 and abs(y / x) > 1 / 20: first = x
        if max(abs(x), abs(y)) > 0.1: N = n; break
    notes.append('delta=%g N=%d delta*N=%.4f cone kept to x=0.01 %s, first exit at x=%.4f' % (d, N, d * N, incone, first))
    ok &= incone and abs(d * N - 1 / 6) < 0.01 and 0.01 < first < 0.02
check('G6 from (delta, 0): cone kept to x = 0.01 (first exit near 0.0177); delta*N -> 1/6', ok, '; '.join(notes))

# G7: rays and exponents
def esc(x0, y0, thr=0.1):
    u, v = x0, 1 + y0
    for n in range(1, 10 ** 7):
        u, v = six(u, v)
        if max(abs(u), abs(v - 1)) > thr: return n
def fit(ds, ts):
    a = [math.log(d) for d in ds]; b = [math.log(t) for t in ts]
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    return -sum((p - ma) * (q - mb) for p, q in zip(a, b)) / sum((p - ma) ** 2 for p in a)
ds = (1e-2, 3e-3, 1e-3, 3e-4, 1e-4)
rays = []
for t in (Fr(0), Fr(1, 2), Fr(1)):
    for sx in (1, -1):
        out = sx * sum(c * t ** k for k, c in enumerate(hx)) > 0
        rays.append((t, sx, out))
ok = sum(1 for r in rays if r[2]) == 3 and P(Fr(0)) == P(Fr(1, 2)) == P(Fr(1)) == 0
exps = {}
for t, sx, out in rays:
    th = math.atan2(sx * float(t), sx)
    exps[(str(t), sx, 'out' if out else 'in')] = fit(ds, [esc(d * math.cos(th), d * math.sin(th)) for d in ds])
generic = {th: fit(ds, [esc(d * math.cos(th), d * math.sin(th)) for d in ds]) for th in (0.3, 1.0, 2.0, 2.5, 4.0, 5.5)}
ok &= all(abs(e - 1) < 0.05 for e in generic.values())
ok &= all(abs(e - 1.365) < 0.03 for k, e in exps.items() if k[2] == 'in')
ok &= all(abs(e - 1) < 0.06 for k, e in exps.items() if k[2] == 'out')
check('G7 six rays t = 0, 1/2, 1 (3 out, 3 in); generic exponent ~1, incoming rays ~1.37', ok,
      'rays %s; generic %s' % ({k: round(e, 3) for k, e in exps.items()}, {round(k, 2): round(e, 3) for k, e in generic.items()}))

# G8: collective mode
ok = True
A = [[0, 1], [1, 1]]; An = [[1, 0], [0, 1]]
for n in range(1, 61):
    An = mm(An, A); ok &= (An[0][0] - 1) * (An[1][1] - 1) - An[0][1] * An[1][0] != 0
for trial in range(20):
    nn = 5; edges = [(i, j) for i in range(nn) for j in range(i + 1, nn) if rng.random() < 0.5] or [(0, 1)]
    a = [Fr(rng.randint(-9, 9), 10) for _ in range(nn)]; b = [Fr(rng.randint(-9, 9), 10) for _ in range(nn)]
    Sa, Sb = sum(a), sum(b)
    for step in range(3):           # exact rationals; the quartic kick grows fast, so few steps
        kick = [Fr(0)] * nn
        for i, j in edges:
            f = Fr(3, 10) * (b[i] - b[j]) ** 4; kick[i] += f; kick[j] -= f
        a, b = b, [a[i] + b[i] + kick[i] for i in range(nn)]
        Sa, Sb = Sb, Sa + Sb
        ok &= sum(a) == Sa and sum(b) == Sb
check('G8 node sum obeys A exactly; det(A^n - I) != 0 for n <= 60 (periodic full state needs sum 0)', ok)

# G9: monodromy traces for normalized r
ok = True; tr = {}
for r in (4, 6):
    J0 = [[0, 1], [1, 1]]; J1 = [[0, 1], [1, 1 - r]]
    M = mm(J0, J1); tr[r] = M[0][0] + M[1][1]
    ok &= tr[r] == 3 - r and M[0][0] * M[1][1] - M[0][1] * M[1][0] == 1
ok &= abs(tr[4]) < 2 < abs(tr[6])
check('G9 period-2 monodromy trace 3 - r: r=4 %d (elliptic), r=6 %d (hyperbolic)' % (tr[4], tr[6]), ok)

# G10
def orbitJ(u, v, r, p):
    J = [[1.0, 0.0], [0.0, 1.0]]
    for _ in range(p):
        Jf = [[0.0, 1.0], [1.0, 1 - r * v ** (r - 1)]]
        J = mm(Jf, J); u, v = v, u + v - v ** r
        if abs(u) > 1e6 or abs(v) > 1e6: return None
    return (u, v), J
def newton(u, v, r, p):
    for _ in range(60):
        o = orbitJ(u, v, r, p)
        if o is None: return None
        (U, V), J = o; f0, f1 = U - u, V - v
        if abs(f0) + abs(f1) < 1e-13: return u, v, J
        a, b, c, d = J[0][0] - 1, J[0][1], J[1][0], J[1][1] - 1
        det = a * d - b * c
        if abs(det) < 1e-14: return None
        u -= (d * f0 - b * f1) / det; v -= (-c * f0 + a * f1) / det
        if abs(u) > 10 or abs(v) > 10: return None
    return None
rng2 = random.Random(5); ell = {}; counts = {}
for r in (4, 6):
    for p in (2, 4, 6, 8):
        orbs = {}
        for _ in range(1500):
            out = newton(rng2.uniform(-2, 2), rng2.uniform(-2, 2), r, p)
            if out is None: continue
            u, v, J = out
            if any(p % q == 0 and (lambda o: o and abs(o[0][0] - u) + abs(o[0][1] - v) < 1e-9)(orbitJ(u, v, r, q))
                   for q in range(1, p)): continue
            pts = []; x, y = u, v
            for _ in range(p): pts.append((round(x, 7), round(y, 7))); x, y = y, x + y - y ** r
            orbs[min(pts)] = (J[0][0] + J[1][1], J[0][0] * J[1][1] - J[0][1] * J[1][0])
        counts[(r, p)] = len(orbs)
        ell[(r, p)] = sum(1 for t, dd in orbs.values() if dd > 0 and abs(t) < 2 - 1e-9)
ok = ell[(4, 2)] == 1 and all(n == 0 for k, n in ell.items() if k != (4, 2))
check('G10 elliptic periodic orbits found (periods 2-8): only r = 4, period 2', ok,
      'orbits found %s; elliptic %s' % (counts, ell))

# G11
dd = 1e-4; vals = []
for t0 in (0.1, 0.03, 0.01, 0.003, 0.001):
    N = esc(-dd, -dd * t0); vals.append((t0, N, N * dd, N * dd * t0 ** (1 / 3)))
ok = all(0.2 < q[3] < 0.35 for q in vals) and vals[-1][2] / vals[0][2] > 5
check('G11 near the incoming ray: N delta t0^(1/3) about constant', ok, str([(q[0], q[1], round(q[3], 3)) for q in vals]))

# H1-H7: ChatGPT OmegaVACUUM III
def kick(bs, edges, eps=Fr(3, 10), r=4):
    h = [Fr(0)] * len(bs)
    for i, j in edges:
        f = eps * (bs[i] - bs[j]) ** r; h[i] += f; h[j] -= f
    return h
def stepn(a, b, edges):
    h = kick(b, edges); return b, [a[i] + b[i] + h[i] for i in range(len(a))]
rng3 = random.Random(8700)
ok1 = ok2 = ok4 = True
for trial in range(15):
    n = 4; edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng3.random() < 0.6] or [(0, 1)]
    a = [Fr(rng3.randint(-5, 5), 7) for _ in range(n)]; b = [Fr(rng3.randint(-5, 5), 7) for _ in range(n)]
    # H1
    ma, mb = sum(a) / n, sum(b) / n; za = [x - ma for x in a]; zb = [x - mb for x in b]
    a2, b2 = stepn(a, b, edges); h = kick(zb, edges)
    ok1 &= sum(h) == 0 and sum(a2) / n == mb and sum(b2) / n == ma + mb
    ok1 &= all(a2[i] - sum(a2) / n == zb[i] and b2[i] - sum(b2) / n == za[i] + zb[i] + h[i] for i in range(n))
    # H2
    c = (Fr(rng3.randint(-5, 5), 3), Fr(rng3.randint(-5, 5), 3))
    a3, b3 = stepn([x + c[0] for x in a], [x + c[1] for x in b], edges)
    Ac = (c[1], c[0] + c[1])
    ok2 &= all(a3[i] == a2[i] + Ac[0] and b3[i] == b2[i] + Ac[1] for i in range(n))
    # H4: co-moving frame, per node w_i = A^-t x_i
    Ainv = [[-1, 1], [1, 0]]
    def mv(M, w): return (M[0][0] * w[0] + M[0][1] * w[1], M[1][0] * w[0] + M[1][1] * w[1])
    def mpow(M, k):
        R = [[1, 0], [0, 1]]
        for _ in range(k): R = mm(R, M)
        return R
    xa, xb = a, b; w = [(a[i], b[i]) for i in range(n)]
    for tt in range(4):
        xa, xb = stepn(xa, xb, edges)
        At = mpow(A, tt); Am = mpow(Ainv, tt + 1)
        xs = [mv(At, wi) for wi in w]; hh = kick([q[1] for q in xs], edges)
        w = [(w[i][0] + mv(Am, (0, hh[i]))[0], w[i][1] + mv(Am, (0, hh[i]))[1]) for i in range(n)]
        Ab = mpow(Ainv, tt + 1)
        ok4 &= all(w[i] == mv(Ab, (xa[i], xb[i])) for i in range(n))
check('H1 mean m\' = A m, centered z\' = A z + e2 h(z), sum h = 0 (exact, 15 graphs)', ok1)
check('H2 common translation equivariant with c -> A c', ok2)
ok3 = True
for n, m in ((2, 9), (3, 3)):
    seen = {}
    import itertools
    for st in itertools.product(range(m), repeat=2 * n):
        a = list(st[:n]); b = list(st[n:])
        h = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                f = (b[i] - b[j]) ** 4 % m; h[i] += f; h[j] -= f
        a2 = b; b2 = [(a[i] + b[i] + h[i]) % m for i in range(n)]
        dkey = tuple((a[i] - a[-1]) % m for i in range(n - 1)) + tuple((b[i] - b[-1]) % m for i in range(n - 1))
        dnext = tuple((a2[i] - a2[-1]) % m for i in range(n - 1)) + tuple((b2[i] - b2[-1]) % m for i in range(n - 1))
        ok3 &= seen.setdefault(dkey, dnext) == dnext
    ok3 &= len(seen) == m ** (2 * (n - 1))
check('H3 difference quotient autonomous, free rank 2(n - 1) (exhaustive n = 2 mod 9, n = 3 mod 3)', ok3)
check('H4 co-moving w = A^-t x: w\' = w + A^(-t-1) e2 h(A^t w) (exact, 4 steps)', ok4)
ok5 = True; Lp, Lc = 2, 1  # Lucas numbers L_0, L_1
luc = [2, 1]
for k in range(2, 30): luc.append(luc[-1] + luc[-2])
Ai2 = mm(Ainv, Ainv); Gt = [[1, 0], [0, 1]]
for tt in range(1, 12):
    Gt = mm(Gt, Ai2)                       # A^-tT A^-t = A^-2t since A^T = A
    ok5 &= Gt[0][0] * Gt[1][1] - Gt[0][1] * Gt[1][0] == 1 and Gt[0][0] + Gt[1][1] == luc[2 * tt] and Gt[0][1] == Gt[1][0]
phi = (1 + 5 ** 0.5) / 2
ok5 &= abs(luc[8] - (phi ** 8 + phi ** -8)) < 1e-9
check('H5 G_t = A^-2t: det 1, trace L_2t = phi^2t + phi^-2t (condition number phi^4t)', ok5)
# H6: linear map G -> A^T G A - G on symmetric (p, q, r); A^T G A = [[r, q + r], [q + r, p + 2q + r]]
Mlin = [[-1, 0, 1], [0, 0, 1], [1, 2, 0]]   # rows: r - p, (q + r) - q, (p + 2q + r) - r
detM = (Mlin[0][0] * (Mlin[1][1] * Mlin[2][2] - Mlin[1][2] * Mlin[2][1]) - Mlin[0][1] * (Mlin[1][0] * Mlin[2][2] - Mlin[1][2] * Mlin[2][0])
        + Mlin[0][2] * (Mlin[1][0] * Mlin[2][1] - Mlin[1][1] * Mlin[2][0]))
okG = True
for _ in range(50):
    pq = [Fr(rng3.randint(-9, 9)) for _ in range(3)]; G = [[pq[0], pq[1]], [pq[1], pq[2]]]
    AGA = mm([[0, 1], [1, 1]], mm(G, A))
    lhs = [AGA[0][0] - G[0][0], AGA[0][1] - G[0][1], AGA[1][1] - G[1][1]]
    okG &= lhs == [sum(Mlin[i][j] * pq[j] for j in range(3)) for i in range(3)]
check('H6 A^T G A = G only for G = 0 (determinant %d of the linear condition)' % detM, okG and detM != 0)
def v3(n):
    if n % 27 == 0: return 3
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
ok7 = True
for dx in range(27):
    for dy in range(27):
        ok7 &= min(v3(dx), v3(dy)) == min(v3(dy), v3((dx + dy) % 27))
check('H7 A is a 3-adic isometry on (Z/27)^2 (all 729 differences)', ok7)

# H8, H9: ChatGPT OmegaENERGY I
def ring_step(a, b, m, closed):
    n = len(a); h = [0] * n
    pairs = [(i, i + 1) for i in range(n - 1)] + ([(n - 1, 0)] if closed else [])
    for i, j in pairs:
        f = pow(b[i] - b[j], 4, m); h[i] += f; h[j] -= f
    return b, [(a[i] + b[i] + h[i]) % m for i in range(n)]
ok8 = True
for st in itertools.product(range(0, 27, 3), repeat=6):
    a, b = list(st[:3]), list(st[3:])
    a2, b2 = ring_step(a, b, 27, False)
    ok8 &= a2 == b and b2 == [(a[i] + b[i]) % 27 for i in range(3)]
check('H8 mod 27, r = 4: configurations divisible by 3 feel no kick (native A at each site; exhaustive, 3 sites)', ok8)
ok9 = True; surv = {}
for m in (5, 7):
    cnt = 0
    for st in itertools.product(range(m), repeat=6):
        a = list(st[:3]) + [0, 0, 0]; b = list(st[3:]) + [0, 0, 0]
        good = True
        for _ in range(8):
            a, b = ring_step(a, b, m, True)
            if any(a[3:]) or any(b[3:]): good = False; break
        if good: cnt += 1
    surv[m] = cnt; ok9 &= cnt == 1
check('H9 6-site ring over F_5, F_7: only the zero state stays confined to sites 0-2 for 8 steps', ok9, str(surv))

print('ALL PASS' if all(res) else 'SOME FAIL')
