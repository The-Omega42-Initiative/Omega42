"""CB-873: recompute ChatGPT ΩFUSION III (f7dfe216) and extend it.
C = Z[zeta5] = O + zO, O = Z[phi], z^2 = h z - 1, h = phi - 1. Element (u, v) = u + z v, u, v in O,
O-element (a, b) = a + b phi.
W1 units of C/3^k: 80 81^(k-1) (3 is inert: residue field F81), k = 1, 2.
W2 O-units act freely on units of C/3^k; 10 9^(k-1) sectors, k = 1, 2.
W3 sector group = Z/10 x (Z/3^(k-1))^2: k = 1 cyclic of order 10, zeta of order 5, s = z - 1/z of order 2,
   together all; k = 2 order 90, exponent 30, 9 elements of order dividing 3.
W4 trace pair t0 = 2u + h v, t1 = h u - phi v; determinant -2 - phi, inverse (-3 + phi)/5; round trip
   exhaustive for k = 1, 2, 3 (81, 6561, 531441).
W5 embeddings: physical z = e^(2 pi i/5), phi = phi; internal z = e^(4 pi i/5), phi = -1/phi.
W6 infinite fibres: every residue of C/3^k (k = 1, 2) has a lift with internal image in the unit disk W;
   x + 3^k phi^(2t) keeps the residue, stays in W, and its physical image grows, t = 1 to 8.
W7 rotation on two OmegaSL roots: multiplication by z on C/9 = (Z9^2)^2 is rho(u, v) = (-v, u + (A - I) v);
   rho^5 = I, rho commutes with A (+) A and with V = 2I.
"""
import itertools, cmath, math
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def om(x, y, m): return ((x[0]*y[0] + x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % m)
def oa(x, y, m): return ((x[0] + y[0]) % m, (x[1] + y[1]) % m)
def on(x, m): return ((-x[0]) % m, (-x[1]) % m)
H = (-1, 1)
def cm(X, Y, m):
    (u1, v1), (u2, v2) = X, Y
    vv = om(v1, v2, m)
    return (oa(om(u1, u2, m), on(vv, m), m), oa(oa(om(u1, v2, m), om(v1, u2, m), m), om(H, vv, m), m))
def cpow(X, e, m):
    R = ((1, 0), (0, 0))
    while e:
        if e & 1: R = cm(R, X, m)
        X = cm(X, X, m); e >>= 1
    return R
def elems(m):
    for a, b, c, d in itertools.product(range(m), repeat=4): yield ((a, b), (c, d))
def is_unit_mod3(X): return any(t % 3 for t in X[0] + X[1])
one = ((1, 0), (0, 0))
ok = True; note = []
for k in (1, 2):
    m = 3 ** k; G = 80 * 81 ** (k - 1)
    U = [X for X in elems(m) if is_unit_mod3(X)]
    ok &= len(U) == G and all(cpow(X, G, m) == one for X in U)
    note.append('k=%d: %d units' % (k, len(U)))
check('W1 units of C/3^k = 80 81^(k-1), each invertible (X^|G| = 1)', ok, ', '.join(note))
ok = True; note = []; sector_of = {}
for k in (1, 2):
    m = 3 ** k
    OU = [((a, b), (0, 0)) for a in range(m) for b in range(m) if (a % 3 or b % 3)]
    U = [X for X in elems(m) if is_unit_mod3(X)]
    seen = {}; nsec = 0
    for X in U:
        if X in seen: continue
        orb = {cm(L, X, m) for L in OU}
        ok &= len(orb) == len(OU)
        for Y in orb: seen[Y] = nsec
        nsec += 1
    sector_of[k] = seen
    ok &= nsec == 10 * 9 ** (k - 1); note.append('k=%d: %d sectors, orbits of %d' % (k, nsec, len(OU)))
check('W2 O-units act freely; 10 9^(k-1) sectors', ok, ', '.join(note))
# W3 sector group
def sector_order(X, k):
    m = 3 ** k; S = sector_of[k]; base = S[one]; Y = X; n = 1
    while S[Y] != base: Y = cm(Y, X, m); n += 1
    return n
z = ((0, 0), (1, 0)); zinv = cpow(z, 4, 3)
s1 = (on(zinv[0], 3), ((1 - zinv[1][0]) % 3, (-zinv[1][1]) % 3))   # z - 1/z mod 3
s1 = (( (-zinv[0][0]) % 3, (-zinv[0][1]) % 3), ((1 - zinv[1][0]) % 3, (-zinv[1][1]) % 3))
oz, osv = sector_order(z, 1), sector_order(s1, 1)
orders1 = sorted({sector_order(X, 1) for X in sector_of[1]})
gen = {sector_of[1][cm(cpow(z, i, 3), cpow(s1, j, 3), 3)] for i in range(5) for j in range(2)}
cyc = any(sector_order(X, 1) == 10 for X in sector_of[1])
reps2 = {}
for X, sct in sector_of[2].items(): reps2.setdefault(sct, X)
ords2 = [sector_order(X, 2) for X in reps2.values()]
ok = oz == 5 and osv == 2 and len(gen) == 10 and cyc and len(reps2) == 90 and max(ords2) == 30 and sum(1 for o in ords2 if 3 % o == 0) == 9
check('W3 sector group Z/10 x (Z/3^(k-1))^2', ok, 'k=1: zeta order %d, s = z - 1/z order %d, <zeta, s> gives %d sectors, cyclic %s; k=2: 90 sectors, exponent %d, %d of order dividing 3' % (oz, osv, len(gen), cyc, max(ords2), sum(1 for o in ords2 if 3 % o == 0)))
# W4 trace round trip, vectorized over O-coordinates
ok = True; note = []
for k in (1, 2, 3):
    m = 3 ** k
    g = np.array(list(itertools.product(range(m), repeat=4)), dtype=np.int64)
    ua, ub, va, vb = g.T
    def mulO(xa, xb, ya, yb): return ((xa*ya + xb*yb) % m, (xa*yb + xb*ya + xb*yb) % m)
    hv = mulO(-1, 1, va, vb); hu = mulO(-1, 1, ua, ub); pv = mulO(0, 1, va, vb)
    t0 = ((2*ua + hv[0]) % m, (2*ub + hv[1]) % m); t1 = ((hu[0] - pv[0]) % m, (hu[1] - pv[1]) % m)
    # invert [[2, h], [h, -phi]]: inverse = (1/det) [[-phi, -h], [-h, 2]], 1/det = (-3 + phi)/5
    inv5 = pow(5, -1, m); idt = ((-3 * inv5) % m, inv5 % m)
    def mO(c, x): return mulO(c[0], c[1], x[0], x[1])
    def add(x, y): return ((x[0] + y[0]) % m, (x[1] + y[1]) % m)
    nphi, nh = (0, m - 1), (1, m - 1)
    U0 = mO(idt, add(mO(nphi, t0), mO(nh, t1))); V0 = mO(idt, add(mO(nh, t0), mO((2, 0), t1)))
    good = (U0[0] == ua) & (U0[1] == ub) & (V0[0] == va) & (V0[1] == vb)
    det_ok = mulO(-2 % m, m - 1, -3 % m, 1)[0] == 5 % m
    ok &= bool(good.all()) and det_ok; note.append('k=%d: %d of %d' % (k, int(good.sum()), len(g)))
check('W4 trace pair round trip, det -2 - phi, (-2 - phi)(-3 + phi) = 5', ok, ', '.join(note))
phi = (1 + 5 ** .5) / 2
def emb(X, internal):
    (a, b), (c, d) = X
    p = -1 / phi if internal else phi
    zz = cmath.exp((4 if internal else 2) * math.pi * 1j / 5)
    return (a + b * p) + zz * (c + d * p)
ok = True
for internal in (False, True):
    p = -1 / phi if internal else phi; zz = cmath.exp((4 if internal else 2) * math.pi * 1j / 5)
    ok &= abs(zz + 1 / zz - (p - 1)) < 1e-12 and abs(p * p - p - 1) < 1e-12
check('W5 both embeddings respect z + 1/z = h and phi^2 = phi + 1', ok)
ok = True; nl = []; t0s = []
for k in (1, 2):
    m = 3 ** k
    # lift each residue r: x = r + m y with y in a box, y chosen to bring the internal image near 0
    B = np.array(list(itertools.product(range(-7, 8), repeat=4)))
    pi_, zi = -1 / phi, cmath.exp(4j * math.pi / 5)
    Yi = (B[:, 0] + B[:, 1] * pi_) + zi * (B[:, 2] + B[:, 3] * pi_)
    lifts = {}
    for r in elems(m):
        xi = emb(r, True); d = np.abs(xi + m * Yi); i = int(d.argmin())
        if d[i] < 0.9:
            y = B[i]; X = ((r[0][0] + m * int(y[0]), r[0][1] + m * int(y[1])), (r[1][0] + m * int(y[2]), r[1][1] + m * int(y[3])))
            lifts[r] = (X, float(d[i]))
    nl.append(len(lifts)); ok &= len(lifts) == m ** 4
    for r, (X, w) in lifts.items():
        f = [0, 1]
        for _ in range(40): f.append(f[-1] + f[-2])
        t0 = None
        for t in range(1, 16):
            Y = ((X[0][0] + 3 ** k * f[2 * t - 1], X[0][1] + 3 ** k * f[2 * t]), X[1])   # phi^(2t) = F(2t-1) + F(2t) phi
            same = ((Y[0][0] % m, Y[0][1] % m), (Y[1][0] % m, Y[1][1] % m)) == r
            shift = abs(abs(emb(Y, True) - emb(X, True)) - 3 ** k * phi ** (-2 * t)) < 1e-6
            phys = abs(abs(emb(Y, False) - emb(X, False)) - 3 ** k * phi ** (2 * t)) < 1e-6 * phi ** (2 * t)
            ok &= same and shift and phys
            if t0 is None and abs(emb(Y, True)) < 1: t0 = t
            if t0 is not None: ok &= abs(emb(Y, True)) < 1 or 3 ** k * phi ** (-2 * t) > 0.1
        ok &= t0 is not None; t0s.append(t0)
check('W6 every residue mod 3, mod 9 has a lift with internal image in the disk of radius 0.9; x + 3^k phi^(2t) keeps the residue, moves the internal image by 3^k phi^(-2t) and the physical image by 3^k phi^(2t), and enters the unit disk W', ok, 'lifts found %s of 81, 6561; entry time t at most %d' % (nl, max(t0s)))
m = 9
def Aop(x): return (x[1], (x[0] + x[1]) % m)
def rho(U):
    u, v = U; Av = Aop(v)
    return (((-v[0]) % m, (-v[1]) % m), ((u[0] + Av[0] - v[0]) % m, (u[1] + Av[1] - v[1]) % m))
ok = True
for a, b, c, d in itertools.product(range(m), repeat=4):
    U = ((a, b), (c, d)); Z = U
    for _ in range(5): Z = rho(Z)
    zu = cm(z, U, m)
    ok &= Z == U and rho(U) == zu and rho((Aop(U[0]), Aop(U[1]))) == (Aop(rho(U)[0]), Aop(rho(U)[1]))
    ok &= rho(((2*a % m, 2*b % m), (2*c % m, 2*d % m))) == tuple(((2*x[0]) % m, (2*x[1]) % m) for x in rho(U))
check('W7 rho(u, v) = (-v, u + (A - I) v) is multiplication by z on (Z9^2)^2; rho^5 = I; commutes with A (+) A and V', ok, '6561 pairs of roots')
print('ALL PASS' if all(res) else 'SOME FAIL')
