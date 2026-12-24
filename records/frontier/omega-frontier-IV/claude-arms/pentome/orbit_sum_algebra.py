"""orbit_sum_algebra.py -- pure algebra (no point evaluation, no orbit data): the c-expansion
F_c^n(x) = A^n x + c P1_n(x) + c^2 P2_n(x) + O(c^3) of H(a,b) = (b, -a + beta b + c b^2) as integer polynomials in (beta, a, b).
Reports: P1_6 is divisible by (beta-1) [so P1_6 = 0 at beta = 1]; content of P2_6 at beta = 1 (gcd of integer coefficients)
and its resonant structure; P1_3 at beta = -1 mod p (the N = 3 orbit sum, nonzero: mechanism of the N=3 rule)."""
import sympy as sp
beta, a, b = sp.symbols('beta a b')
def expand_iter(n, bet):
    # state: list of (first, second) coordinates for orders c^0, c^1, c^2
    X = [(a, b), (0, 0), (0, 0)]
    for _ in range(n):
        (a0, b0), (a1, b1), (a2, b2) = X
        X = [(b0, sp.expand(-a0 + bet*b0)), (b1, sp.expand(-a1 + bet*b1 + b0**2)), (b2, sp.expand(-a2 + bet*b2 + 2*b0*b1))]
    return X
X6 = expand_iter(6, beta)
P1 = [sp.factor(X6[1][0]), sp.factor(X6[1][1])]
print('P1_6 divisible by (beta-1):', all(sp.rem(sp.Poly(sp.expand(e), beta), sp.Poly(beta - 1, beta)).is_zero for e in X6[1]))
X6b1 = expand_iter(6, 1)
print('beta=1: P1_6 =', X6b1[1])
P2 = X6b1[2]
print('beta=1: P2_6 =', P2)
co = [c for e in P2 for c in sp.Poly(e, a, b).coeffs()]
print('beta=1: content (gcd of coefficients) of P2_6 =', sp.gcd_list(co), ' factorint:', sp.factorint(sp.gcd_list(co)))
for p in (5, 7):
    print('  P2_6 mod %d nonzero as polynomial (degree 3 < p, hence nonzero as function on F_p^2):' % p, any(c % p for c in co))
X3 = expand_iter(3, -1)
print('beta=-1: P1_3 =', X3[1], '(orbit sum of the N=3 near-resonance; nonzero mod p for p != 3)')
