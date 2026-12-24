"""twist_h.py -- degree-3 Birkhoff twist of the symplectic Henon map (adapted from frontier-III twist.py).
Eigen-coordinates x = z1 (1,lam) + z2 (1,mu), mu = 1/lam, beta = lam + 1/lam, c = 1:
  z1' = lam z1 + b^2/(lam-mu),  z2' = mu z2 - b^2/(lam-mu),  b = lam z1 + mu z2.
Normal form N = (lam z1 (1 + tau rho), mu z2 (1 + tau2 rho)) + O(4), rho = z1 z2.
Homological equations: (lam^m - lam_i) phi2 = f2;  g3 = Df2 . phi2;  N3 = resonant part of g3."""
import sympy as sp
lam, z1, z2 = sp.symbols('lam z1 z2')
mu = 1/lam
b = lam*z1 + mu*z2
s = lam - mu
f2 = [sp.expand(b**2/s), sp.expand(-b**2/s)]
lams = [lam, mu]
def coeffs(e):
    return sp.Poly(sp.expand(e), z1, z2).as_dict()
phi2 = []
for i in range(2):
    out = 0
    for (a, bb), co in coeffs(sp.together(f2[i]*s)).items():
        out += co/s/(lam**a*mu**bb - lams[i]) * z1**a * z2**bb
    phi2.append(out)
# g3 = Df2 . phi2
g3 = [sp.expand(sp.diff(f2[i], z1)*phi2[0] + sp.diff(f2[i], z2)*phi2[1]) for i in range(2)]
def coef(e, a, bb):
    e = sp.expand(e)
    return sp.simplify(sp.Poly(sp.together(e).as_numer_denom()[0], z1, z2).coeff_monomial(z1**a*z2**bb) / sp.together(e).as_numer_denom()[1])
t1 = sp.factor(sp.simplify(coef(g3[0], 2, 1)/lam))
t2 = sp.factor(sp.simplify(coef(g3[1], 1, 2)/mu))
print('tau  (z1 component) =', t1)
print('tau2 (z2 component) =', t2)
print('tau + tau2 =', sp.simplify(t1 + t2))
beta = sp.symbols('beta')
# express tau in beta: tau is antisymmetric under lam<->1/lam? print tau*(lam-mu) symmetrised
ts = sp.factor(sp.simplify(t1*s))
print('tau*(lam-mu) =', ts)
ts_beta = sp.simplify(ts.subs(lam, (beta + sp.sqrt(beta**2-4))/2))
print('tau*(lam-mu) in beta =', sp.factor(sp.simplify(ts_beta)))
print('tau^2 * D in beta  =', sp.factor(sp.simplify((t1**2*(s**2)).subs(lam, (beta + sp.sqrt(beta**2-4))/2))))
