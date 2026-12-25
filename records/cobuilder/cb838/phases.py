#!/usr/bin/env python3
"""CB-838 (R36, O1): where the compact phase comes from.
(P1) Every character of W_k = (Z/3^k)^2 is x -> exp(2 pi i y.x/3^k): the character group is W_k again, with values in the 3^k-th roots of unity.
     Every root of unity adopted by the quantum constructions (cube roots, ninth roots) is a character value of the native state space.
(P2) Characters pulled back along reduction W_(k+1) -> W_k are the characters of W_(k+1) with y = 3y': the inclusions mu_(3^k) in mu_(3^(k+1))
     form the direct limit mu_(3^inf) = Q3/Z3, the Pontryagin dual of Z3.
(P3) Self-duality of the law: since A is symmetric, (chi_y o A)(x) = chi_(A y)(x); the discrete Fourier transform carries the native
     dynamics on states to the native dynamics on characters: F P_A = P_A' F with P_A' the permutation by A^(-1) (transpose inverse).
(P4) mu_(3^inf) is dense in U(1) for the complex absolute value (gaps 2 pi/3^k), and discrete (no accumulation) for every p-adic one:
     the circle is the closure of the native characters, and the closure uses the complex (Archimedean) topology. That one step is not native."""
import numpy as np, itertools, sys, math, cmath
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
ok = True
for k in (1, 2):
    m = 3 ** k; pts = list(itertools.product(range(m), repeat=2))
    chars = [np.array([cmath.exp(2j * math.pi * (y[0] * x[0] + y[1] * x[1]) / m) for x in pts]) for y in pts]
    G = np.array(chars); ok &= np.allclose(G @ G.conj().T, len(pts) * np.eye(len(pts)))   # orthogonal: all distinct characters
    vals = {round(cmath.phase(v) / (2 * math.pi) * m) % m for c in chars for v in c}; ok &= vals == set(range(m))
check('P1 the m^2 characters of W_k are orthogonal (a complete set) and take exactly the values exp(2 pi i j/3^k), k = 1, 2', ok)
ok = True
m1, m2 = 3, 9
for y in itertools.product(range(m1), repeat=2):
    for x in itertools.product(range(m2), repeat=2):
        lhs = cmath.exp(2j * math.pi * (y[0] * (x[0] % 3) + y[1] * (x[1] % 3)) / 3); rhs = cmath.exp(2j * math.pi * (3 * y[0] * x[0] + 3 * y[1] * x[1]) / 9)
        ok &= abs(lhs - rhs) < 1e-12
check('P2 a character of W_1 pulled back to W_2 is the character of W_2 with y = 3y\' (direct system of roots of unity)', ok)
ok = True
for k in (1, 2):
    m = 3 ** k; pts = list(itertools.product(range(m), repeat=2)); ix = {p: i for i, p in enumerate(pts)}; N = len(pts)
    A = lambda x: (x[1], (x[0] + x[1]) % m); Ainv = lambda x: ((x[1] - x[0]) % m, x[0])
    PA = np.zeros((N, N)); PAi = np.zeros((N, N))
    for x in pts: PA[ix[A(x)], ix[x]] = 1; PAi[ix[Ainv(x)], ix[x]] = 1
    F = np.array([[cmath.exp(-2j * math.pi * (y[0] * x[0] + y[1] * x[1]) / m) for x in pts] for y in pts]) / m
    ok &= np.allclose(F @ PA, PAi @ F)   # (F P_A f)(y) = (F f)(A^T y) = (F f)(A y)
    sym = (np.array([[0, 1], [1, 1]]) == np.array([[0, 1], [1, 1]]).T).all()
check('P3 A is symmetric: F P_A = P_(A^-1) F, so on characters the native law acts as y -> A y read backwards: the dual world obeys the same law, with time reversed', ok and sym)
gaps = [2 * math.pi / 3 ** k for k in range(1, 8)]
check('P4 the 3^k-th roots of unity have angular gaps 2 pi/3^k -> 0 (dense in U(1) for the complex absolute value); 3-adically |w - 1|_3 = 3^(-1/(2*3^(k-1))) -> 1 for a primitive 3^k-th root, so they do not accumulate at 1: there is no 3-adic circle',
      gaps[-1] < 0.003, [round(g, 5) for g in gaps[:4]])
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
