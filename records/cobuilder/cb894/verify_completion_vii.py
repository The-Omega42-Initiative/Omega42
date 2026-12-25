"""CB-894: recompute ChatGPT ΩCOMPLETION VII (d379f175) and compare the geometry of the two places.
G1 (D1) primitive counts 8, 72, 648 (k = 1, 2, 3); det B_x = N(x) = a^2 + ab - b^2 is a unit; P = B_y B_x^-1 commutes with A,
   sends x to y, and is the only commuting matrix doing so.
G2 (D1) k = 2, exhaustive: the orbits of marked pairs (x, x1), x primitive, under the 72 commuting units are exactly the
   classes of the invariant B_x^-1 x1; the unit group acts freely and transitively on primitive vectors.
G3 (D2) refinement agreement and d = 3^-h: ultrametric on 3000 random triples of 2-mark classes, invariant under common unit
   changes; ChatGPT's examples (distance 1/3 and 1).
G4 (D3) temporal equivalence is finer: <A> has order 24 at k = 2, index 3 in the 72 units; its orbits on primitive vectors are
   exactly the 3 classes of +-N(x) mod 9 (N(Ax) = -N(x)).
G5 (two places) N is anisotropic at 3 (no primitive x with 3 | N(x), k = 1); at the real place N is indefinite, its null lines
   are the eigenlines of A (slopes phi and -1/phi), A reverses N and A^2 preserves it: in null coordinates
   A^2 = diag(phi^2, phi^-2), a hyperbolic rotation of rapidity 2 ln phi.
"""
import itertools, random, math
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def N(x, m): a, b = x; return (a * a + a * b - b * b) % m
def Ax(x, m): return (x[1] % m, (x[0] + x[1]) % m)
def prim(m): return [x for x in itertools.product(range(m), repeat=2) if x[0] % 3 or x[1] % 3]
def inv2(M, m):
    a, b, c, d = M; det = (a * d - b * c) % m; di = pow(det, -1, m)
    return ((d * di) % m, (-b * di) % m, (-c * di) % m, (a * di) % m)
def mul(M, P, m):
    a, b, c, d = M; e, f, g, h = P
    return ((a * e + b * g) % m, (a * f + b * h) % m, (c * e + d * g) % m, (c * f + d * h) % m)
def app(M, x, m): a, b, c, d = M; return ((a * x[0] + b * x[1]) % m, (c * x[0] + d * x[1]) % m)
def B(x, m): y = Ax(x, m); return (x[0], y[0], x[1], y[1])
Am = (0, 1, 1, 1)
counts = [len(prim(3 ** k)) for k in (1, 2, 3)]
ok = counts == [8, 72, 648]
for k in (1, 2, 3):
    m = 3 ** k; P_ = prim(m)
    for x in P_:
        a, b, c, d = B(x, m); ok &= (a * d - b * c) % m == N(x, m) and N(x, m) % 3 != 0
m = 9; P9 = prim(m); rng = random.Random(7)
for _ in range(400):
    x, y = rng.choice(P9), rng.choice(P9); P = mul(B(y, m), inv2(B(x, m), m), m)
    ok &= mul(P, Am, m) == mul(Am, P, m) and app(P, x, m) == y
cent = [M for M in itertools.product(range(m), repeat=4) if mul(M, Am, m) == mul(Am, M, m)]
units = [M for M in cent if (M[0] * M[3] - M[1] * M[2]) % 3]
ok &= len(cent) == 81 and len(units) == 72
for x in P9[:10]:
    for y in P9[:10]: ok &= sum(1 for U in cent if app(U, x, m) == y) == 1
check('G1 primitive counts %s; det B_x = N(x) unit; P = B_y B_x^-1 commutes and is unique; centralizer 81, units 72' % counts, ok)
def inv_of(x, x1): return app(inv2(B(x, m), m), x1, m)
allv = list(itertools.product(range(m), repeat=2))
seen = set(); orbits = []
for x in P9:
    for x1 in allv:
        if (x, x1) in seen: continue
        orb = {(app(U, x, m), app(U, x1, m)) for U in units}; seen |= orb; orbits.append(orb)
ok = all(len({inv_of(x, x1) for x, x1 in o}) == 1 for o in orbits) and len(orbits) == 81
ok &= all(len({app(U, P9[0], m) for U in units}) == 72 for _ in [0])
check('G2 orbits of marked pairs under the 72 units = classes of B_x^-1 x1 (k = 2, exhaustive)', ok, '%d orbits of %d pairs' % (len(orbits), len(seen)))
def v3(n):
    n %= m
    if n == 0: return 2
    return 1 if n % 3 == 0 else 0
def h(c1, c2):
    if not c1: return 2
    return min(2, min(min(v3(p[0] - q[0]), v3(p[1] - q[1])) for p, q in zip(c1, c2)))
dist = lambda c1, c2: 0 if h(c1, c2) == 2 else 3.0 ** -h(c1, c2)
def cls(x, marks): return tuple(inv_of(x, y) for y in marks)
ok = True
for _ in range(3000):
    cs = [cls(rng.choice(P9), [rng.choice(allv), rng.choice(allv)]) for _ in range(3)]
    ok &= dist(cs[0], cs[2]) <= max(dist(cs[0], cs[1]), dist(cs[1], cs[2])) + 1e-15
for _ in range(500):
    x = rng.choice(P9); ms = [rng.choice(allv) for _ in range(2)]; U = rng.choice(units)
    ok &= cls(x, ms) == cls(app(U, x, m), [app(U, y, m) for y in ms])
ex = (dist(cls((1, 0), [(2, 1)]), cls((1, 0), [(2, 4)])), dist(cls((1, 0), [(2, 1)]), cls((1, 0), [(2, 2)])))
ok &= B((1, 0), m) == (1, 0, 0, 1) and ex == (1 / 3, 1.0)
check('G3 d = 3^-h ultrametric (3000 triples), invariant under common unit changes; examples', ok, str(ex))
pw = [(1, 0, 0, 1)]
while True:
    nx = mul(pw[-1], Am, m)
    if nx == (1, 0, 0, 1): break
    pw.append(nx)
torb = []; seen = set()
for x in P9:
    if x in seen: continue
    o = {app(M, x, m) for M in pw}; seen |= o; torb.append(o)
pmN = lambda x: frozenset({N(x, m), (-N(x, m)) % m})
ok = len(pw) == 24 and len(torb) == 3 and all(len({pmN(x) for x in o}) == 1 for o in torb) and len({pmN(next(iter(o))) for o in torb}) == 3
ok &= all(N(Ax(x, m), m) == (-N(x, m)) % m for x in P9)
check('G4 <A> order %d, index %d in the units; temporal orbits on primitive vectors = classes of +-N mod 9' % (len(pw), 72 // len(pw)), ok, str(sorted(sorted(pmN(next(iter(o)))) for o in torb)))
ok = all(N(x, 3) != 0 for x in prim(3))
phi = (1 + 5 ** .5) / 2
A = np.array([[0., 1.], [1., 1.]]); G = np.array([[1., .5], [.5, -1.]])
ok &= np.allclose(A.T @ G @ A, -G) and np.allclose((A @ A).T @ G @ (A @ A), G) and np.linalg.det(G) < 0
w, V = np.linalg.eig(A)
ok &= all(abs(v @ G @ v) < 1e-12 for v in V.T)
sl = sorted(V[1] / V[0]); ok &= np.allclose(sl, sorted([phi, -1 / phi]))
D = np.linalg.inv(V) @ (A @ A) @ V
ok &= np.allclose(sorted(np.diag(D)), sorted([phi ** 2, phi ** -2])) and abs(D[0, 1]) < 1e-12
check('G5 N anisotropic at 3; indefinite at the real place; null lines = eigenlines (slopes phi, -1/phi); A reverses N, A^2 = hyperbolic rotation of rapidity 2 ln phi = %.6f' % (2 * math.log(phi)), ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
