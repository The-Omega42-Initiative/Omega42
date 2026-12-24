"""normal9.py -- resonant Birkhoff normalization of F_{beta,1} at 0 to degree DEG (default 9), exact over Q(r).
Records for each degree n: nu_step(n) = min p-adic valuation of the step generator h_n (non-resonant terms removed),
kappa(n) = min valuation of the resonant coefficients kept. Also checks the anti-symplectic relation W1 W2 = 1 at
degree 5: the comp-1 coefficient of z1^3 z2^2 over lam plus the comp-2 coefficient of z1^2 z2^3 over mu vanishes.
For c = p^j the step phi_n = id + c^(n-1) h_n is an integral isometry iff j (n - 1) + nu_step(n) >= 1."""
import sys, twist
from twist import K, add, mul, scal, compose
def run(beta, DEG):
    twist.DEG = DEG
    K.D = beta * beta + 4
    lam, mu = K(twist.Fr(beta, 2), twist.Fr(1, 2)), K(twist.Fr(beta, 2), twist.Fr(-1, 2))
    z1, z2 = {(1, 0): K(1)}, {(0, 1): K(1)}
    x1 = add(z1, z2); x2 = add(scal(lam, z1), scal(mu, z2))
    Fx = [x2, add(add(x1, scal(K(beta), x2)), mul(x2, x2))]
    dl = mu - lam
    f = [scal(K(1) / dl, add(scal(mu, Fx[0]), Fx[1], -1)), scal(K(1) / dl, add(Fx[1], scal(lam, Fx[0]), -1))]
    lams = (lam, mu)
    def res(i, m): return (m[0] - m[1] == 1 and m[1] % 2 == 0) if i == 0 else (m[1] - m[0] == 1 and m[0] % 2 == 0)
    gens = {}
    for d in range(2, DEG + 1):
        h = [{}, {}]
        for i in range(2):
            for m, c in f[i].items():
                if sum(m) == d and not res(i, m):
                    h[i][m] = c / (lam ** m[0] * mu ** m[1] - lams[i])
        gens[d] = h
        phi = [add(z1, h[0]), add(z2, h[1])]
        psi = [dict(z1), dict(z2)]
        for _ in range(DEG + 1):
            hp = compose(h, psi); psi = [add(z1, hp[0], -1), add(z2, hp[1], -1)]
        f = compose(psi, compose(f, phi))
    return f, gens, lam, mu
if __name__ == '__main__':
    beta, DEG = int(sys.argv[1]), int(sys.argv[2]); ps = [int(x) for x in sys.argv[3:]]
    f, gens, lam, mu = run(beta, DEG)
    a1 = f[0].get((3, 2), K(0)) / lam; a2 = f[1].get((2, 3), K(0)) / mu
    print('beta=%d: degree-5 twist a1 = %s + %s r, a2 = %s + %s r; a1 + a2 = 0 (W1 W2 = 1 at degree 5): %s'
          % (beta, a1.x, a1.y, a2.x, a2.y, (a1 + a2).iszero()))
    for p in ps:
        nu = {n: min((twist.vK(c, p, beta) for comp in gens[n] for c in comp.values()), default=None) for n in gens}
        kap = {n: min((twist.vK(c, p, beta) for i in range(2) for m, c in f[i].items() if sum(m) == n), default=None) for n in range(2, DEG + 1)}
        marg = {n: (n - 1) + nu[n] for n in nu if nu[n] is not None}
        print('p=%-2d nu_step(n): %s' % (p, nu))
        print('     j=1 margin (n-1)+nu_step(n) (needs >= 1): %s' % marg)
        print('     resonant kept kappa(n): %s' % {n: v for n, v in kap.items() if v is not None})
