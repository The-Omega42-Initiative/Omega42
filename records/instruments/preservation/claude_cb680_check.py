#!/usr/bin/env python3
"""CB-680 (Claude): does depth consistency select the rule f of CB-678, and does a free source recoil consistently?
Parts 1 to 3 exact, standard library. Part 4 uses NumPy on the real plane. Run: python3 claude_cb680_check.py"""
import itertools as it


def ring(k):
    m = 3**k
    mul = lambda x, y: ((x[0]*y[0]+x[1]*y[1]) % m, (x[0]*y[1]+x[1]*y[0]+x[1]*y[1]) % m)
    N = lambda x: (x[0]*x[0]+x[0]*x[1]-x[1]*x[1]) % m
    z = 4*3**(k-1); P = [(1, 0)]; g = mul((0, 1), (0, 1))
    for _ in range(z-1): P.append(mul(P[-1], g))
    return m, mul, N, z, P


def depth():
    _, _, _, z1, _ = ring(1); m2, mul, N, z2, P = ring(2)
    cls = lambda n, m: min(n % m, -n % m)
    ok = add = 0; seen = {}
    for f in it.product(range(12), repeat=5):                      # f on the classes 0, 1, 2, 3, 4 of n up to sign
        F = [f[cls(n, 9)] for n in range(9)]
        if all(F[n] % 4 == F[n % 3] % 4 for n in range(9)):
            ok += 1; low = (F[0] % 4, F[1] % 4); seen[low] = seen.get(low, 0) + 1
        if all((F[(a+b) % 9] - F[a] - F[b]) % 12 == 0 for a in range(9) for b in range(9)): add += 1; assert not any(F)
    assert len(seen) == 16 and set(seen.values()) == {3**5}
    print(f"1. even rules at depth 2: {12**5}; consistent with depth 1: {ok} = 16 * 3^5; each depth-1 rule has {3**5} continuations")
    print("   continuations from depth k to k+1: 3^((3^(k+1)+1)/2):", [3**((3**(k+1)+1)//2) for k in (1, 2)], "... the choice grows with depth")
    print(f"   even rules for which the effects of two sources add: {add} (the rule with no effect)")
    homs = [c for c in range(12) if 9*c % 12 == 0]
    print("   additive rules f(n) = c*n from Z/9 to Z/12: c =", homs, "; even among them:", [c for c in homs if all((c*n + c*n) % 12 == 0 for n in range(9))])


def energy():
    """Polynomial energies H(a, b), a = N(x), b = N(y): turns are dH/da and dH/db. The law sends (a, b) to (-a, -b)."""
    out = []
    for d in range(1, 6):
        for i in range(d//2 + 1):
            j = d - i; mono = {(i, j), (j, i)}                     # symmetric monomial a^i b^j + a^j b^i
            turns_even = all((p-1+q) % 2 == 0 for p, q in mono if p) and all((p+q-1) % 2 == 0 for p, q in mono if q)
            assert turns_even == (d % 2 == 1)
            if turns_even and i: out.append((d, f"a^{i} b^{j} + a^{j} b^{i}" if i != j else f"a^{i} b^{j}"))
    print("2. symmetric interaction energies compatible with the one-step law, to degree 5:", out)
    # the degree 3 rule on the native states: turns phi^(8c(2ab + b^2)) and phi^(8c(a^2 + 2ab))
    m, mul, N, z, P = ring(2); R = list(it.product(range(9), repeat=2))
    for c in (1, 2):
        J = lambda x, y: (mul(P[4*c*(2*N(x)*N(y) + N(y)**2) % 12], x), mul(P[4*c*(N(x)**2 + 2*N(x)*N(y)) % 12], y)); im = set(); moved = 0
        for x, y in it.product(R, repeat=2):
            X, Y = J(x, y); im.add((X, Y)); moved += (X, Y) != (x, y)
            assert (N(X), N(Y)) == (N(x), N(y)) and J(mul((0, 1), x), mul((0, 1), y)) == (mul((0, 1), X), mul((0, 1), Y))
            assert all((u - v) % 3 == 0 for u, v in zip(X + Y, x + y))
        assert len(im) == 6561
        print(f"   c = {c}: reversible, keeps both norms, commutes with the law, changes {moved} of 6561 joint states, never visible modulo 3")


def kick():
    """A native momentum label changed by K(N(x), N(y)), opposite for the source: which K commute with the law?"""
    m, mul, N, z, P = ring(2); R = list(it.product(range(9), repeat=2)); good = {}
    Ks = {"constant": lambda a, b: 1, "a + b": lambda a, b: a+b, "a b": lambda a, b: a*b, "a^2 + b^2": lambda a, b: a*a+b*b, "a b (a + b)": lambda a, b: a*b*(a+b)}
    for name, K in Ks.items():
        com = alt = True
        for x, y in it.product(R, repeat=2):
            a, b = N(x), N(y); k0 = K(a, b) % 9; k1 = K(N(mul((0, 1), x)), N(mul((0, 1), y))) % 9
            com &= k0 == k1; alt &= (k0 + k1) % 9 == 0
        good[name] = "same push every step" if com else "push reverses every step" if alt else "neither"
    print("3. push K(a, b) under the one-step law, all 6561 joint states:", good)


def moving():
    import numpy as np
    from math import log, sqrt
    A = np.array([[0., 1.], [1., 1.]]); lam = 2*log((1+sqrt(5))/2)
    G = np.array([[-1., 2.], [2., 1.]])/sqrt(5)                    # A^2 = exp(lam G), G^2 = 1
    turn = lambda s: np.cosh(lam*s)*np.eye(2) + np.sinh(lam*s)*G
    assert np.allclose(turn(1), A@A)
    N = lambda v: v[0]**2 + v[0]*v[1] - v[1]**2
    V, dV = (lambda r: 1/(1+r*r)), (lambda r: -2*r/(1+r*r)**2)
    Ks = {"constant": (lambda a, b: 1., lambda a, b: 0., lambda a, b: 0.), "a b": (lambda a, b: a*b, lambda a, b: b, lambda a, b: a),
          "a b (a + b)": (lambda a, b: a*b*(a+b), lambda a, b: 2*a*b+b*b, lambda a, b: a*a+2*a*b)}
    # N generates turn(s) with the area form, at rate kappa: dx/dt = J grad N
    J = np.array([[0., 1.], [-1., 0.]]); S = np.array([[1., .5], [.5, -1.]]); kap = (2*J@S)[0, 1]/G[0, 1]
    def F(z, K, c):                                                # exact time-one flow of c V(r) K(N(x), N(y))
        x, y, (rx, ry, px, py) = z[:2], z[2:4], z[4:]; a, b, r = N(x), N(y), rx-ry; k, ka, kb = Ks[K]
        s = c*V(r)*kap/lam; imp = -c*dV(r)*k(a, b)
        return np.concatenate([turn(s*ka(a, b))@x, turn(s*kb(a, b))@y, [rx, ry, px+imp, py-imp]])
    law = lambda z: np.concatenate([A@z[:2], A@z[2:4], z[4:]])
    Om = np.zeros((8, 8)); Om[:2, :2] = Om[2:4, 2:4] = J; Om[4, 6] = Om[5, 7] = 1; Om[6, 4] = Om[7, 5] = -1
    rng = np.random.default_rng(679); print("4. real plane, free source: relative area-form error, total-momentum error, mismatch with the law, with the double law, net push over two steps")
    for K in Ks:
        e = [0.]*4; net = []
        for _ in range(50):
            z = rng.uniform(-.7, .7, size=8); h = 1e-6
            D = np.array([(F(z+h*v, K, .3) - F(z-h*v, K, .3))/(2*h) for v in np.eye(8)]).T
            e[0] = max(e[0], abs(D.T@Om@D - Om).max()/max(1, abs(D).max()**2)); w = F(z, K, .3); e[1] = max(e[1], abs(w[6]+w[7]-z[6]-z[7]))
            e[2] = max(e[2], abs(F(law(z), K, .3) - law(w)).max()); e[3] = max(e[3], abs(F(law(law(z)), K, .3) - law(law(w))).max())
            two = F(law(F(z, K, .3)), K, .3); one = w[6]-z[6]; net.append((two[6]-z[6])/one)
        print(f"   {K:12s} {e[0]:.0e} {e[1]:.0e} {e[2]:.1e} {e[3]:.0e}  net push / one push: {min(net):+.3f} to {max(net):+.3f}")
    # negative control: the CB-678 kind of rule, turns b^2 and a^2 with no energy behind them
    worst = 0.
    for _ in range(50):
        z = rng.uniform(-.7, .7, size=4); h = 1e-6; g = lambda z: np.concatenate([turn(.3*N(z[2:])**2)@z[:2], turn(.3*N(z[:2])**2)@z[2:]])
        D = np.array([(g(z+h*v) - g(z-h*v))/(2*h) for v in np.eye(4)]).T; worst = max(worst, abs(D.T@Om[:4, :4]@D - Om[:4, :4]).max()/max(1, abs(D).max()**2))
    print(f"   control, turns b^2 and a^2 (no energy): area-form error {worst:.2f}")
    # with the double step as the unit of time, the energy c V(r) a b gives a steady force; its sign is c's
    for c in (.5, -.5):
        z = np.concatenate([[1., .3], [1., .3], [1.5, -1.5, 0., 0.]]); p0 = z[6]+z[7]
        for _ in range(400):
            z[4:6] += .01*z[6:]/2; z = F(z, "a b", .01*c); z[4:6] += .01*z[6:]/2
        print(f"   double step, equal norms, c = {c:+}: separation 3 -> {z[4]-z[5]:.3f}; total momentum error {abs(z[6]+z[7]-p0):.0e}; center moved {abs(z[4]+z[5]):.0e}")


def apertures():
    for k in (3, 4, 5):
        M = 3**k; row = []
        for c in range(k):
            S = lambda L: len({tuple((n+t) % M // 3**c % 3 for t in range(L)) for n in range(M)})
            row.append((S(M), next(L for L in range(1, M+1) if S(L) == S(M))))
        assert row == [(3**(c+1), 3**c) for c in range(k)]
    print("5. carry clock with 3 to 5 digits: digit i separates 3^(i+1) classes and needs exactly 3^i readings")


if __name__ == "__main__":
    depth(); energy(); kick(); moving(); apertures()
