"""CB-897: check of the statement that Penrose geometry, Sacred Geometry and vortex mathematics have been merged into the
Fibonacci structure, and recompute ChatGPT ΩGEOMETRY IV (8d744540).
M1 vortex mathematics. D = A^2 - A + I equals 2I exactly; the circuit 1-2-4-8-7-5 is <2> mod 9; Fibonacci digital roots have
   period 24 and fall on the 3-6-9 axis exactly when 4 | n; mirror pairs d <-> 9 - d are the antipode x <-> -x; the primitive
   roots mod 9 are 2 and 5 (one choice).
M2 Penrose. The Fibonacci-chain inflation matrix [[1, 1], [1, 0]] is A conjugated by the letter swap; phi = 1 + z + z^-1 with z a
   primitive fifth root, so Q(sqrt 5) is the real subfield of Q(z); 3 is inert in Z[z] (residue field of 81 elements). No element
   of order 5 exists in the native unit group (order 8 9^(k-1), k = 1..6) or among the integer matrices preserving N up to sign
   (whose finite-order elements have orders 1, 2, 4): fivefold rotation cannot come from the native ring.
M3 Sacred Geometry. Golden solids: the icosahedron (cyclic permutations of (0, +-1, +-phi)) has 12 vertices, 30 edges of squared
   length 4, coordinates in Q(phi); its rotation group has elements of order 5, so again not native. Sixfold motifs: the sixth
   root eta (eta^2 = eta - 1) generates Q(sqrt -3), where 3 ramifies (pi = 1 + eta, pi^2 = 3 eta; x^2 - x + 1 = (x + 1)^2 mod 3),
   while 3 is inert in the native ring (x^2 - x - 1 irreducible mod 3). The vesica overlap r^2(2 pi/3 - sqrt 3/2) involves sqrt 3.
M4 ChatGPT ΩGEOMETRY IV. sigma: z -> z^2 has order 4 and sigma(phi) = -1/phi; T(x) = phi z sigma(x) satisfies T^4 = id, T^2 != id,
   T^2(x) = -z^3 conj(x); the stated integer matrix; an invariant positive form by averaging. Control: averaging gives an invariant
   positive form for any map of finite order.
M5 (CB-897) the quarter turn J is the native Galois twist: on Z[phi], x -> phi sigma(x) is (a, b) -> (-b, a), the matrix J of
   CB-892 and CB-895; N(Jx) = -N(x) because N(phi) = -1. ChatGPT's T restricted to the real subring without z is this J.
"""
import itertools, math, cmath
import sympy as sp
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
A = sp.Matrix([[0, 1], [1, 1]]); I2 = sp.eye(2)
ok = A ** 2 - A + I2 == 2 * I2
circ = [pow(2, j, 9) for j in range(6)]; ok &= circ == [1, 2, 4, 8, 7, 5]
F = [0, 1]
while len(F) < 200: F.append(F[-1] + F[-2])
dr = [(f - 1) % 9 + 1 if f else 9 for f in F]
per = next(p for p in range(1, 100) if all(dr[i] == dr[i + p] for i in range(100)))
ok &= per == 24 and all((dr[n] in (3, 6, 9)) == (n % 4 == 0) for n in range(1, 150))
ok &= all((9 - d) % 9 == (-d) % 9 for d in range(1, 9))
prim = [g for g in range(1, 9) if math.gcd(g, 9) == 1 and len({pow(g, j, 9) for j in range(6)}) == 6]
ok &= prim == [2, 5]
check('M1 vortex: D = 2I exactly; circuit <2> mod 9; digital roots period %d, 3-6-9 axis iff 4 | n; mirror pairs = antipode; primitive roots %s' % (per, prim), ok)
S = sp.Matrix([[0, 1], [1, 0]]); infl = sp.Matrix([[1, 1], [1, 0]])
ok = S * A * S == infl
z = cmath.exp(2j * math.pi / 5); phi = (1 + 5 ** .5) / 2
ok &= abs(1 + z + 1 / z - phi) < 1e-12 and abs(-z ** 2 - z ** 3 - phi) < 1e-12
ok &= next(j for j in range(1, 10) if pow(3, j, 5) == 1) == 4
ok &= all(math.gcd(8 * 9 ** (k - 1), 5) == 1 for k in range(1, 7))
def Nf(M, x): a, b = x; return (M[0] * a + M[1] * b) ** 2 + (M[0] * a + M[1] * b) * (M[2] * a + M[3] * b) - (M[2] * a + M[3] * b) ** 2
Npl = lambda x: x[0] ** 2 + x[0] * x[1] - x[1] ** 2
Sset = [M for M in itertools.product(range(-6, 7), repeat=4) if any(all(Nf(M, x) == s * Npl(x) for x in ((1, 0), (0, 1), (1, 1))) for s in (1, -1))]
def order(M, lim=60):
    X = np.eye(2, dtype=int); Mm = np.array(M, dtype=int).reshape(2, 2)
    for n in range(1, lim):
        X = X @ Mm
        if (X == np.eye(2, dtype=int)).all(): return n
    return None
orders = sorted({order(M) for M in Sset if order(M)})
ok &= orders == [1, 2, 4]
check('M2 Penrose: inflation = swap A swap; phi = 1 + z + 1/z = -z^2 - z^3; 3 inert in Z[z]; no order 5 in native units (k = 1..6); finite orders of N-preserving integer matrices %s' % orders, ok)
verts = set()
for s1 in (1, -1):
    for s2 in (1, -1):
        base = (0, s1, s2 * phi)
        for r in range(3): verts.add(tuple(round(base[(i - r) % 3], 12) for i in range(3)))
V = list(verts)
d2 = [sum((p - q) ** 2 for p, q in zip(V[i], V[j])) for i in range(12) for j in range(i + 1, 12)]
edges = sum(1 for x in d2 if abs(x - 4) < 1e-9)
# rotation of order 5 about a vertex axis exists in the icosahedral group: check via the known order census 1:1, 2:15, 3:20, 5:24 (CB-637, CB-643)
ok = len(V) == 12 and edges == 30
x = sp.symbols('x')
ok &= sp.factor(x ** 2 - x + 1, modulus=3) == (x + 1) ** 2 and sp.Poly(x ** 2 - x - 1, x, modulus=3).is_irreducible
eta = sp.Rational(1, 2) + sp.sqrt(-3) / 2
ok &= sp.simplify(eta ** 2 - eta + 1) == 0 and sp.simplify((1 + eta) ** 2 - 3 * eta) == 0
ves = 2 * math.pi / 3 - 3 ** .5 / 2
ok &= abs(ves / math.pi - 0.3910) < 1e-4
check('M3 Sacred Geometry: icosahedron 12 vertices, %d edges of squared length 4 in Q(phi); sixfold eta: 3 ramified (pi^2 = 3 eta), native 3 inert; vesica overlap %.4f of a disk (sqrt 3)' % (edges, ves / math.pi), ok)
# M4: work in Q(z) with basis 1, z, z^2, z^3 (z^4 = -1 - z - z^2 - z^3)
Z = sp.symbols('Z'); minpoly = Z ** 4 + Z ** 3 + Z ** 2 + Z + 1
def red(p): return sp.rem(sp.expand(p), minpoly, Z)
def sig(p, e=2): return red(sp.expand(p).subs(Z, Z ** e))
ph = red(-Z ** 2 - Z ** 3)
def T(p): return red(ph * Z * sig(p))
gen = sp.symbols('g0:4'); X = sum(g * Z ** i for i, g in enumerate(gen))
t1 = T(X); t2 = T(t1); t4 = T(T(t2))
ok = sp.expand(t4 - X) == 0 and sp.expand(t2 - X) != 0
ok &= sp.expand(t2 - red(-Z ** 3 * sig(X, 4))) == 0   # conj = sigma^2: z -> z^4
ok &= sp.expand(sig(sig(sig(sig(X)))) - X) == 0 and sp.expand(sig(sig(X)) - X) != 0
ok &= sp.expand(sig(ph) - red(-(1 / sp.Integer(1)) * (ph - 1))) == 0   # -1/phi = 1 - phi
cols = [sp.Poly(T(Z ** i), Z).all_coeffs()[::-1] for i in range(4)]
cols = [c + [0] * (4 - len(c)) for c in cols]
Mt = sp.Matrix(cols).T
ok &= Mt.T == sp.Matrix([[1, 1, 1, 0], [-1, -1, 0, 0], [0, 0, -1, -1], [0, 1, 1, 1]])   # ChatGPT lists the columns
Mf = np.array(Mt, dtype=float); G = sum(np.linalg.matrix_power(Mf, j).T @ np.linalg.matrix_power(Mf, j) for j in range(4))
ok &= np.allclose(Mf.T @ G @ Mf, G) and np.all(np.linalg.eigvalsh(G) > 0)
ctrl = np.array([[0., -2.], [0.5, 0.]])  # order 4, not orthogonal
Gc = sum(np.linalg.matrix_power(ctrl, j).T @ np.linalg.matrix_power(ctrl, j) for j in range(4))
ok &= np.allclose(np.linalg.matrix_power(ctrl, 4), np.eye(2)) and np.allclose(ctrl.T @ Gc @ ctrl, Gc) and np.all(np.linalg.eigvalsh(Gc) > 0)
check('M4 ChatGPT IV: sigma order 4, sigma(phi) = -1/phi, T^4 = id, T^2 = -z^3 conj != id, matrix as stated, averaged positive invariant form; control: any finite-order map has one', ok, 'columns %s' % Mt.T.tolist())
a, b = sp.symbols('a b')
Phi = (1 + sp.sqrt(5)) / 2; Phic = (1 - sp.sqrt(5)) / 2
x_ = a + b * Phi; sx = a + b * Phic
img = sp.expand(Phi * sx)
cA, cB = sp.symbols('cA cB')
img_coeffs = sp.solve([sp.expand(sp.nsimplify(img - (cA + cB * Phi))).coeff(sp.sqrt(5), 0), sp.expand(sp.nsimplify(img - (cA + cB * Phi))).coeff(sp.sqrt(5), 1)], [cA, cB])
J = sp.Matrix([[0, -1], [1, 0]])
ok = img_coeffs == {cA: -b, cB: a}
ok &= all(sp.expand(Npl(list(J * sp.Matrix([p, q]))) + Npl((p, q))) == 0 for p, q in [(a, b)])
check('M5 x -> phi sigma(x) on Z[phi] is (a, b) -> (-b, a) = J; N(Jx) = -N(x)', ok, str(img_coeffs))
print('ALL PASS' if all(res) else 'SOME FAIL')
