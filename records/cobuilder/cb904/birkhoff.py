"""CB-904, R143: exact Birkhoff normal form of F^2 at the period-2 vacuum of the pair force F(u, v) = (v, u + v + 2 eps v^r).
For r = 2 (eps = 1/2, vacuum (0, -1) <-> (-1, 0)) and r = 3 (eps = -1/2, vacuum (0, 1) <-> (1, 0)):
  1 expand F^2 about the vacuum to third order, exactly;
  2 pass to the complex eigen-coordinate zeta of the linear part (eigenvalue lambda = e^(i pi/3) for r = 2, i for r = 3);
  3 remove the quadratic terms by the near-identity change zeta = eta + h(eta, conj eta), h_jk = g_jk / (lambda^j conj(lambda)^k - lambda);
  4 read the cubic normal form eta' = lambda eta + c21 eta^2 conj(eta) [+ c03 conj(eta)^3 when lambda^4 = 1].
The twist coefficient is beta = Im(c21 / lambda) (Re(c21 / lambda) = 0 for an area-preserving map, checked). Moser's twist
theorem: for lambda^k != 1, k = 1..4, and beta != 0, the fixed point is Lyapunov stable. For the 1:4 resonance (r = 3) the
classical criterion (Moser; see e.g. Arnold, Geometrical Methods, section on resonances) compares |beta| with |c03|:
stable if |beta| > |c03|, unstable if |beta| < |c03|.
Checks: Re(c21 / lambda) = 0 exactly; beta against a direct numerical rotation-number measurement in the eta coordinate.
"""
import math, cmath, numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
x, y, ze, w, et, om = sp.symbols('x y zeta w eta omega')
def trunc(expr, vars_, order):
    p = sp.Poly(sp.expand(expr), *vars_)
    return sum(c * sp.prod([v ** e for v, e in zip(vars_, m)]) for m, c in p.terms() if sum(m) <= order)
def normal_form(r, eps, s):
    F = lambda u, v: (v, u + v + 2 * eps * v ** r)
    z0 = (sp.Integer(0), sp.Integer(s))
    u1, v1 = F(z0[0] + x, z0[1] + y); u2, v2 = F(u1, v1)
    G = (sp.expand(u2 - z0[0]), sp.expand(v2 - z0[1]))
    M = sp.Matrix([[sp.Poly(G[i], x, y).coeff_monomial(m) for m in (x, y)] for i in range(2)])
    lam = sp.nsimplify(sp.exp(sp.I * sp.acos(M.trace() / 2)).rewrite(sp.sqrt)) if False else None
    ev = M.eigenvals(); lam = [l for l in ev if sp.im(sp.simplify(l)) > 0][0]; lam = sp.simplify(lam)
    vec = (M - lam * sp.eye(2)).nullspace()[0]; vec = sp.simplify(vec / vec[1])
    lvec = (M.T - lam * sp.eye(2)).nullspace()[0]; lvec = sp.simplify(lvec / (lvec.dot(vec)))
    vbar = vec.applyfunc(sp.conjugate)
    assert sp.simplify(lvec.dot(vbar)) == 0
    zsub = {x: ze * vec[0] + w * vbar[0], y: ze * vec[1] + w * vbar[1]}
    f = sp.expand(lvec[0] * G[0].subs(zsub, simultaneous=True) + lvec[1] * G[1].subs(zsub, simultaneous=True))
    f = trunc(f, (ze, w), 3)
    P = sp.Poly(f, ze, w)
    g = {(i, j): sp.simplify(P.coeff_monomial(ze ** i * w ** j)) for i in range(4) for j in range(4) if 1 <= i + j <= 3}
    assert sp.simplify(g[(1, 0)] - lam) == 0 and sp.simplify(g[(0, 1)]) == 0
    lb = sp.conjugate(lam)
    h = {k: sp.simplify(g[k] / (lam ** k[0] * lb ** k[1] - lam)) for k in ((2, 0), (1, 1), (0, 2))}
    H = sum(h[k] * et ** k[0] * om ** k[1] for k in h)
    Hb = sum(sp.conjugate(h[k]) * om ** k[0] * et ** k[1] for k in h)
    fb_poly = sum(sp.conjugate(g[k]) * w ** k[0] * ze ** k[1] for k in g)   # conj of f: swap roles
    Z = et + H; Zb = om + Hb
    fz = trunc(sp.expand(f.subs({ze: Z, w: Zb}, simultaneous=True)), (et, om), 3)
    fzb = trunc(sp.expand(fb_poly.subs({ze: Z, w: Zb}, simultaneous=True)), (et, om), 3)
    # inverse of Phi to third order: eta = zeta - H(zeta) + DH(zeta) . (H(zeta), Hb(zeta))
    Hz = H.subs({et: ze, om: w}, simultaneous=True); Hbz = Hb.subs({et: ze, om: w}, simultaneous=True)
    inv = ze - Hz + sp.diff(Hz, ze) * Hz + sp.diff(Hz, w) * Hbz
    new = trunc(sp.expand(inv.subs({ze: fz, w: fzb}, simultaneous=True)), (et, om), 3)
    NP = sp.Poly(new, et, om)
    c = {m: sp.nsimplify(sp.simplify(NP.coeff_monomial(et ** m[0] * om ** m[1]))) for m in ((1, 0), (2, 0), (1, 1), (0, 2), (2, 1), (3, 0), (1, 2), (0, 3))}
    return lam, M, c, vec, lvec
out = {}
for r, eps, s in ((2, sp.Rational(1, 2), -1), (3, sp.Rational(-1, 2), 1)):
    lam, M, c, vec, lvec = normal_form(r, eps, s)
    q = sp.simplify(sp.expand_complex(c[(2, 1)] / lam))
    beta = sp.simplify(sp.im(q)); real = sp.simplify(sp.re(q))
    out[r] = (lam, M, c, beta, real, vec, lvec)
    print('   r = %d: M = %s, lambda = %s; quadratic terms removed: %s; c21 = %s; c21/lambda = %s; beta = %s (%.6f); c03 = %s' % (
        r, M.tolist(), lam, all(sp.simplify(c[m]) == 0 for m in ((2, 0), (1, 1), (0, 2))), sp.simplify(c[(2, 1)]), q, beta, float(beta), sp.simplify(c[(0, 3)])), flush=True)
lam2, M2, c2, beta2, real2, vec2, lvec2 = out[2]
ok = real2 == 0 and beta2 != 0 and all(sp.simplify(c2[m]) == 0 for m in ((2, 0), (1, 1), (0, 2)))
ok &= all(sp.simplify(lam2 ** k - 1) != 0 for k in range(1, 5))
check('R143 r = 2: lambda = e^(i pi/3) (lambda^k != 1 for k <= 4), Re(c21/lambda) = 0, twist beta = %s != 0: Moser\'s theorem applies, the vacuum of F^2 is Lyapunov stable' % beta2, ok)
# numerical confirmation of beta in the eta coordinate
lamf = complex(lam2); vecf = np.array([complex(vec2[0]), complex(vec2[1])]); lvecf = np.array([complex(lvec2[0]), complex(lvec2[1])])
def F2num(u, v):
    for _ in range(2): u, v = v, u + v + v * v
    return u, v
rows = []
for amp in (2e-3, 3e-3, 4e-3):
    eta0 = amp; z = 2 * (eta0 * vecf).real; u, v = z[0], -1 + z[1]
    prev = cmath.phase(lvecf @ np.array([u, v + 1])); tot = 0.0; N = 40000; mag = 0.0
    for n in range(N):
        u, v = F2num(u, v); e_ = lvecf @ np.array([u, v + 1]); a = cmath.phase(e_)
        tot += (a - prev + math.pi) % (2 * math.pi) - math.pi; prev = a; mag += abs(e_) ** 2
    rows.append((mag / N, tot / N - math.pi / 3))
X = np.array([m for m, _ in rows]); Yv = np.array([d for _, d in rows]); slope = float(np.polyfit(X, Yv, 1)[0])
ok = abs(slope - float(beta2)) / abs(float(beta2)) < 0.03
check('beta confirmed numerically: angle increment - pi/3 against |eta|^2 has slope %.4f (exact %.4f)' % (slope, float(beta2)), ok)
lam3, M3, c3, beta3, real3, *_ = out[3]
a03 = sp.Abs(sp.simplify(c3[(0, 3)]))
crit = 'stable (|beta| > |c03|)' if abs(float(beta3)) > float(a03) else 'unstable (|beta| < |c03|)'
check('r = 3: lambda = i (1:4 resonance); beta = %s, |c03| = %s; by the 1:4 criterion: %s' % (beta3, sp.nsimplify(a03), crit), real3 == 0)
print('ALL PASS' if all(res) else 'SOME FAIL')
