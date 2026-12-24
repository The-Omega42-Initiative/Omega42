"""theorem_TA.py -- the one-dimensional resonance of system A (p = 3, beta = 2, c = 1) at the exact 2-cycle
p0 = (0, -2), p1 = (-2, 0). Exact integer Taylor expansion of H = F^4 - id at p0 (sympy), then reduction to a
one-variable equation and its 3-adic Newton polygon."""
import sympy as sp
s, t, u, v = sp.symbols('s t u v')
def F(X): a, b = X; return (b, sp.expand(a + 2*b + b**2))
X = (s, t - 2)
for _ in range(4): X = F(X)
H = [sp.expand(X[0] - s), sp.expand(X[1] - (t - 2))]
P1, P2 = sp.Poly(H[0], s, t), sp.Poly(H[1], s, t)
lin = [[P.coeff_monomial(s), P.coeff_monomial(t)] for P in (P1, P2)]
print('linear part of H at p0:', lin)
print('constant terms:', P1.coeff_monomial(1), P2.coeff_monomial(1))
# coordinates: u = s - t, v = t  (s = u + v)
def trunc(expr, n):
    P = sp.Poly(sp.expand(expr), u, v)
    return sum(c * u**i * v**j for (i, j), c in P.terms() if i + j <= n)
H1 = trunc(H[0].subs({s: u + v, t: v}, simultaneous=True), 8); H2 = trunc(H[1].subs({s: u + v, t: v}, simultaneous=True), 8)
D = sp.expand(H1 - H2)
print('H1 - H2 has linear part:', sp.Poly(D, u, v).coeff_monomial(u), sp.Poly(D, u, v).coeff_monomial(v))
# solve H1 = 0 for u as a power series in v: H1 = -4u + (higher); implicit function, coefficients in Z[1/4] ~ Z_3
N = 6
g = 0
for _ in range(N + 1):
    rest = sp.expand(H1 + 4*u)                 # H1 = -4u + rest(u, v)
    g_new = sp.expand(rest.subs(u, g) / 4)
    g = sum(sp.Poly(g_new, v).coeff_monomial(v**i) * v**i for i in range(1, N + 1)) if g_new != 0 else sp.Integer(0)
phi = sp.expand(D.subs(u, g)); phi = sum(sp.Poly(phi, v).coeff_monomial(v**i) * v**i for i in range(0, N + 1))
coeffs = [sp.nsimplify(sp.Poly(phi, v).coeff_monomial(v**i)) for i in range(0, N + 1)]
def v3(q):
    q = sp.Rational(q)
    if q == 0: return None
    n, d = q.p, q.q; r = 0
    while n % 3 == 0: n //= 3; r += 1
    while d % 3 == 0: d //= 3; r -= 1
    return r
print('u = g(v) to order v^%d:' % N, g if len(str(g)) < 300 else '(long)')
print('phi(v) = (H1 - H2)(g(v), v), coefficients v^0..v^%d:' % N, coeffs)
print('3-adic valuations:', [v3(c) for c in coeffs])
print('H1 linear in u coefficient -4 is a 3-adic unit: True; denominators of g are powers of 2:',
      all(sp.Rational(sp.Poly(g, v).coeff_monomial(v**i)).q & (sp.Rational(sp.Poly(g, v).coeff_monomial(v**i)).q - 1) == 0
          for i in range(1, N + 1)))
