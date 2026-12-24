#!/usr/bin/env python3
"""CB-833: exact checks for the conversion of physical equations into their Omega42 counterparts (P0112).
K1  Newton: the leapfrog (symplectic Euler) step of H = p^2/2 - kappa q^2/2 with dt = 1 is [[1+kappa,1],[kappa,1]]; at kappa = 1 it is A^2
    (conjugate to [[1,1],[1,2]]); the even Fibonacci numbers obey the discrete Newton law x_(t+1) - 2x_t + x_(t-1) = x_t.
K2  The native law A is a Newton step composed with a reflection: det A = -1, A = A^2 * A^(-1) with A^(-1) antisymplectic.
K3  Conservation: the norm form Q(a,b) = b^2 - ab - a^2 satisfies Q(Av) = -Q(v), Q(A^2 v) = Q(v) (energy of the inverted oscillator).
K4  Two places: Q is isotropic over the reals (light cone, slopes phi and -1/phi) and anisotropic at 3: Q = 0 mod 3^k has exactly 9^floor(k/2) solutions.
K5  The 3-adic place turns the inverted oscillator into a harmonic one: A^2 has order 4*3^(k-1) mod 3^k, and A^(L/2) = -I (Euler: phi^(L/2) = -1).
K6  Classification of x'' = kappa x (discrete, dt = 1) at the two places for kappa = -4..5: real elliptic iff -4 < kappa < 0;
    3-adic elliptic (characteristic polynomial irreducible mod 3, no invariant line, one orbit size on primitive vectors) iff kappa = 1 mod 3.
K7  Noether counterpart: the invariant functions of the native law on W_k are the functions constant on orbits; their number is (3^k+1)/2.
K8  Wave equation: lattice d'Alembert at Courant number 1, u(t+1,x) = u(t,x+1) + u(t,x-1) - u(t-1,x) on Z/L with integer data mod 3^k,
    is solved exactly by f(x+t) + g(x-t) and recurs with period L.
K9  Uncertainty (Donoho-Stark) on Z/9: |supp f| |supp f^| >= 9, equality for the subgroup 3Z/9 and its cosets; Weyl relation ZX = w XZ."""
import numpy as np, itertools, sys, math, sympy as sp
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
# K1
kap = sp.symbols('kappa'); q, p = sp.symbols('q p')
p1 = p + kap * q; q1 = q + p1
M = sp.Matrix([[sp.diff(q1, q), sp.diff(q1, p)], [sp.diff(p1, q), sp.diff(p1, p)]])
A = sp.Matrix([[0, 1], [1, 1]]); A2 = A * A
S = sp.Matrix([[0, 1], [1, 0]])
fib = [0, 1]
for _ in range(40): fib.append(fib[-1] + fib[-2])
ev = [fib[2 * n] for n in range(20)]
newton = all(ev[t + 1] - 2 * ev[t] + ev[t - 1] == ev[t] for t in range(1, 19))
check('K1 leapfrog of H = p^2/2 - kappa q^2/2, dt = 1, is [[1+kappa,1],[kappa,1]]; kappa = 1 gives [[2,1],[1,1]] = S A^2 S; even Fibonacci numbers obey x(t+1) - 2x(t) + x(t-1) = x(t)',
      M == sp.Matrix([[1 + kap, 1], [kap, 1]]) and M.subs(kap, 1) == S * A2 * S and M.det() == 1 and newton, M.tolist())
# K2
check('K2 det A = -1, det A^2 = 1: A is antisymplectic, A^2 symplectic', A.det() == -1 and A2.det() == 1)
# K3
a, b = sp.symbols('a b'); Qf = lambda v: v[1] ** 2 - v[0] * v[1] - v[0] ** 2
v = sp.Matrix([a, b])
check('K3 Q(Av) = -Q(v) and Q(A^2 v) = Q(v) identically', sp.expand(Qf(A * v) + Qf(v)) == 0 and sp.expand(Qf(A2 * v) - Qf(v)) == 0)
# K4
okc = True; counts = []
for k in range(1, 7):
    m = 3 ** k; x = np.arange(m, dtype=np.int64)
    aa, bb = np.meshgrid(x, x, indexing='ij'); c = int(((bb * bb - aa * bb - aa * aa) % m == 0).sum()); counts.append(c); okc &= c == 9 ** (k // 2)
check('K4 Q isotropic over R (roots of t^2 - t - 1: phi, -1/phi); Q = 0 mod 3^k has exactly 9^floor(k/2) solutions (anisotropic at 3), k = 1..6',
      okc and sp.discriminant(sp.Symbol('t') ** 2 - sp.Symbol('t') - 1) == 5, counts)
# K5
def mat_order(Mx, m, cap=10 ** 6):
    P = np.eye(2, dtype=np.int64); Mx = np.array(Mx, dtype=np.int64)
    for n in range(1, cap):
        P = (P @ Mx) % m
        if (P == np.eye(2, dtype=np.int64)).all(): return n
ok5 = True
An = np.array([[0, 1], [1, 1]], dtype=np.int64)
for k in range(1, 7):
    m = 3 ** k; L = 8 * 3 ** (k - 1)
    half = np.linalg.matrix_power(An, L // 2) % m if k < 4 else None
    if half is None:
        P = np.eye(2, dtype=np.int64)
        for _ in range(L // 2): P = (P @ An) % m
        half = P
    ok5 &= mat_order(An @ An, m) == 4 * 3 ** (k - 1) and (half == (m - 1) * np.eye(2, dtype=np.int64)).all()
check('K5 A^2 (the inverted oscillator) has order 4*3^(k-1) mod 3^k, and A^(L/2) = -I: phi^(L/2) = -1 in Z[phi]/3^k, k = 1..6', ok5)
# K6
rows = []; ok6 = True
for kv in range(-4, 6):
    Mk = np.array([[1 + kv, 1], [kv, 1]], dtype=np.int64)
    tau = 2 + kv; real_ell = abs(tau) < 2
    disc = tau * tau - 4
    irr3 = all((x * x - tau * x + 1) % 3 for x in range(3))
    # orbit sizes of primitive vectors mod 9
    m = 9; sizes = set()
    for x0 in itertools.product(range(m), repeat=2):
        if x0[0] % 3 == 0 and x0[1] % 3 == 0: continue
        x = np.array(x0); n = 0
        while True:
            x = (Mk @ x) % m; n += 1
            if tuple(x) == x0: break
        sizes.add(n)
    rows.append((kv, 'real elliptic' if real_ell else ('real parabolic' if abs(tau) == 2 else 'real hyperbolic'), 'irreducible mod 3' if irr3 else 'reducible mod 3', sorted(sizes)))
    ok6 &= real_ell == (-4 < kv < 0) and irr3 == (kv % 3 == 1) and ((len(sizes) == 1) if irr3 else True)
for r in rows: print('   kappa', r)
check('K6 x\'\' = kappa x at the two places: real elliptic iff -4 < kappa < 0; irreducible mod 3 iff kappa = 1 mod 3, and then all primitive vectors mod 9 share one orbit size', ok6)
# K7
ok7 = True
for k in range(1, 6):
    m = 3 ** k; seen = set(); n = 0
    for s in itertools.product(range(m), repeat=2):
        if s in seen: continue
        n += 1; x = s
        while x not in seen: seen.add(x); x = (x[1], (x[0] + x[1]) % m)
    ok7 &= n == (3 ** k + 1) // 2
check('K7 invariant functions of the native law on W_k (constant on orbits): (3^k+1)/2 of them, k = 1..5', ok7)
# K8
rng = np.random.default_rng(5); ok8 = True
for k in (2, 3):
    m = 3 ** k; L = 8 * 3 ** (k - 1)
    f = rng.integers(0, m, L); g = rng.integers(0, m, L)
    xs = np.arange(L)
    u = lambda t: (f[(xs + t) % L] + g[(xs - t) % L]) % m
    um, u0 = u(-1), u(0)
    for t in range(0, 2 * L):
        up = (np.roll(u0, -1) + np.roll(u0, 1) - um) % m
        ok8 &= (up == u(t + 1)).all(); um, u0 = u0, up
    ok8 &= (u(L) == u(0)).all()
check('K8 lattice d\'Alembert at Courant number 1 on Z/L, data mod 3^k: exact solution f(x+t) + g(x-t), recurrence after L steps (k = 2, 3)', ok8)
# K9
N = 9; F = np.exp(-2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N)
okd = True; eq = None
for _ in range(3000):
    sz = rng.integers(1, N + 1); supp = rng.choice(N, sz, replace=False)
    fv = np.zeros(N, complex); fv[supp] = rng.normal(size=sz) + 1j * rng.normal(size=sz)
    fh = F @ fv; okd &= sz * int((np.abs(fh) > 1e-9).sum()) >= N
ind = np.zeros(N); ind[::3] = 1; eq = int((ind != 0).sum()) * int((np.abs(F @ ind) > 1e-9).sum())
w = np.exp(2j * np.pi / N); X = np.roll(np.eye(N), 1, axis=0); Z = np.diag(w ** np.arange(N))
check('K9 Donoho-Stark |supp f||supp f^| >= 9 on Z/9 (3000 random f); equality 3 x 3 for 3Z/9; Weyl ZX = w XZ', okd and eq == 9 and np.allclose(Z @ X, w * X @ Z), eq)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
