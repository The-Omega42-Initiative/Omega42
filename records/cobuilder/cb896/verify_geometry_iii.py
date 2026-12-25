"""CB-896: recompute ChatGPT ΩGEOMETRY III (8958a80b).
Y1 (D1) opposite kicks: N(X') + N(Y') + N(X) + N(Y) = -h(2u + v + 2h), symbolic for any h; polarization; N(S) flips.
   Modular sample: k = 1..3, h = v^4, all states mod 3 and mod 9, 2000 random mod 27.
Y2 (D2) quadratic anti-invariants Q(T z) = -Q(z) of the pair map T(a, b) = (b, a + b + f(b)), f = c v^r (1, -1), v = b1 - b2:
   solve the linear system on the 10 coefficients of Q for r = 2, 3, 4, 5: the solution space is one-dimensional, spanned by
   N(S), S = X + Y.
Y3 (D3) a state on the contracting eigenline of the collective motion, with zero relative part, tends to the origin
   (exactly s0 phi^-60 after 60 steps, computed in Q(sqrt 5); floating point is unusable here because the expanding direction amplifies rounding), so no continuous conserved E has a strict minimum at the origin.
"""
import itertools, random
import sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
N = lambda a, b: a ** 2 + a * b - b ** 2
a, b, c, d, h = sp.symbols('a b c d h')
u, v = a - c, b - d
lhs = N(b, a + b + h) + N(d, c + d - h) + N(a, b) + N(c, d)
ok = sp.expand(lhs + h * (2 * u + v + 2 * h)) == 0
ok &= sp.expand(N(a, b) + N(c, d) - (N(a + c, b + d) + N(a - c, b - d)) / 2) == 0
ok &= sp.expand(N(b + d, (a + b + h) + (c + d - h)) + N(a + c, b + d)) == 0
cnt = 0; rng = random.Random(3)
def mod_ok(X, Y, m):
    a_, b_ = X; c_, d_ = Y; hh = ((b_ - d_) ** 4) % m
    L = (N(b_, a_ + b_ + hh) + N(d_, c_ + d_ - hh) + N(a_, b_) + N(c_, d_)) % m
    return L == (-hh * (2 * (a_ - c_) + (b_ - d_) + 2 * hh)) % m
for m in (3, 9):
    for X in itertools.product(range(m), repeat=2):
        for Y in itertools.product(range(m), repeat=2): ok &= mod_ok(X, Y, m); cnt += 1
for _ in range(2000):
    ok &= mod_ok((rng.randrange(27), rng.randrange(27)), (rng.randrange(27), rng.randrange(27)), 27); cnt += 1
check('Y1 pair norm defect -h(2u + v + 2h) (symbolic), polarization, N(S) flips; %d modular checks' % cnt, ok)
a1, a2, b1, b2, cc = sp.symbols('a1 a2 b1 b2 cc')
z = [a1, a2, b1, b2]
Ms = sp.symbols('q0:10')
def Q(w):
    k = 0; s = 0
    for i in range(4):
        for j in range(i, 4): s += Ms[k] * w[i] * w[j]; k += 1
    return s
dims = {}
for r in (2, 3, 4, 5):
    f = cc * (b1 - b2) ** r
    Tz = [b1, b2, a1 + b1 + f, a2 + b2 - f]
    expr = sp.expand(Q(Tz) + Q(z))
    eqs = sp.Poly(expr, a1, a2, b1, b2, cc).coeffs()
    sol = sp.linsolve(eqs, Ms)
    sol = list(sol)[0]
    free = sorted(set().union(*[sp.sympify(e).free_symbols for e in sol]) & set(Ms), key=str)
    target = sp.expand(N(a1 + a2, b1 + b2))
    Qs = sp.expand(Q(z).subs(dict(zip(Ms, sol))))
    ratio_ok = len(free) == 1 and sp.simplify(Qs / target).free_symbols <= set(free)
    dims[r] = (len(free), ratio_ok)
ok = all(v_ == (1, True) for v_ in dims.values())
check('Y2 quadratic anti-invariants of the pair map: one-dimensional, spanned by N(S), for r = 2..5', ok, str(dims))
ph = (1 + sp.sqrt(5)) / 2
# collective S evolves by A; contracting eigenvector of A for eigenvalue -1/phi is (1, -1/phi). Exact arithmetic in Q(sqrt 5).
s0 = sp.Rational(1, 1000); X = [s0 / 2, sp.expand(-s0 / (2 * ph))]; Y = list(X)
for t in range(60):
    hh = sp.expand((X[1] - Y[1]) ** 4)
    X = [X[1], sp.expand(X[0] + X[1] + hh)]; Y = [Y[1], sp.expand(Y[0] + Y[1] - hh)]
mag = float(abs(X[0] + Y[0])) + float(abs(X[1] + Y[1]))
ok = X == Y and mag < 1e-12 and sp.simplify((X[0] + Y[0]) - s0 * (-1 / ph) ** 60) == 0
check('Y3 collective contracting eigenline tends to the origin (60 steps, exact in Q(sqrt 5)): |S| = s0 phi^-60', ok, '|S| = %.2e' % mag)
print('ALL PASS' if all(res) else 'SOME FAIL')
