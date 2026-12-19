#!/usr/bin/env python3
"""CB-766: independent replay of ChatGPT's fibonacci_dirac_limit and binding_gap_mass submissions (19 December 2026).
Builds the cycle operators and the Dirac/Wilson Hamiltonians as matrices and diagonalizes them; checks the binding-gap
formulas, their secular products, weak/strong limits, ordering and the critical coupling, in exact or floating arithmetic.
Run: python3 claude_cb766_check.py   (NumPy, SymPy)"""
import sys
import numpy as np
import sympy as sp
res = []
def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))
sx = np.array([[0, 1], [1, 0]]); sz = np.diag([1, -1])
for k in (1, 2, 3):
    L = 8 * 3 ** (k - 1); a = 2 * np.pi / L
    T = np.roll(np.eye(L), 1, axis=0)
    D = (T - T.T) / (2j * a); K = (2 * np.eye(L) - T - T.T) / 2
    P = np.linalg.matrix_power(T, L // 2)
    p = np.arange(L)
    for m in (0.5, 2.0):
        H = np.kron(D, sx) + m * np.kron(np.eye(L), sz)
        ok_sq = np.allclose(H @ H, np.kron(D @ D, np.eye(2)) + m * m * np.eye(2 * L))
        pred = np.sort(np.concatenate([s * np.sqrt(m * m + np.sin(a * p) ** 2 / a ** 2) for s in (1, -1)]))
        ok_sp = np.allclose(np.sort(np.linalg.eigvalsh(H)), pred)
        HW = np.kron(D, sx) + np.kron(m * np.eye(L) + K / a, sz)
        predW = np.sort(np.concatenate([s * np.sqrt(np.sin(a * p) ** 2 / a ** 2 + (m + (1 - np.cos(a * p)) / a) ** 2) for s in (1, -1)]))
        ok_w = np.allclose(np.sort(np.linalg.eigvalsh(HW)), predW)
        ok_edge = np.isclose(predW.max(), m + 2 / a)
        ok_P = np.allclose(np.kron(P, np.eye(2)) @ H, H @ np.kron(P, np.eye(2)))
        check('L=%d m=%.1f: H^2 = D^2 + m^2, Dirac and Wilson spectra, Wilson edge m + 2/a, P commutes with H' % (L, m),
              ok_sq and ok_sp and ok_w and ok_edge and ok_P)
    check('L=%d: doubler, j = L/2 has the same rest energy as j = 0; L/2 divisible by 4' % L,
          np.isclose(np.sin(a * L / 2), 0, atol=1e-12) and (L // 2) % 4 == 0)
pp, m_, a_ = sp.symbols('p m a', positive=True)
EW = sp.sqrt(sp.sin(a_ * pp) ** 2 / a_ ** 2 + (m_ + (1 - sp.cos(a_ * pp)) / a_) ** 2)
check('Wilson curvature at p = 0 is 1/m + a (symbolic)', sp.simplify(sp.diff(EW, pp, 2).subs(pp, 0) - (1 / m_ + a_)) == 0)
g, X = sp.symbols('g X', positive=True)
AA = sp.sqrt(8 + sp.sqrt(64 + g ** 4)) - 4; AB = sp.sqrt(10 + sp.sqrt(36 + g ** 4)) - 4; BB = sp.sqrt(16 + g ** 2) - 4
check('secular products: AA X^2(X^2-16) = g^4, AB (X^2-4)(X^2-16) = g^4, BB X^2-16 = g^2 at X = 4 + gap',
      all(sp.simplify(e) == 0 for e in (sp.expand(((AA + 4) ** 2) * ((AA + 4) ** 2 - 16)) - g ** 4,
                                         sp.expand(((AB + 4) ** 2 - 4) * ((AB + 4) ** 2 - 16)) - g ** 4,
                                         sp.expand((BB + 4) ** 2 - 16) - g ** 2)))
check('weak limits g^4/128, g^4/96, g^2/8',
      [sp.limit(AA / g ** 4, g, 0), sp.limit(AB / g ** 4, g, 0), sp.limit(BB / g ** 2, g, 0)] == [sp.Rational(1, 128), sp.Rational(1, 96), sp.Rational(1, 8)])
check('strong limits: every gap / g -> 1', all(sp.limit(e / g, g, sp.oo) == 1 for e in (AA, AB, BB)))
gs = np.linspace(0.01, 50, 20000); f = sp.lambdify(g, [AA, AB, BB], 'numpy')
A_, B_, C_ = (np.array(v) for v in f(gs))
check('ordering AA < AB < BB for g in (0, 50] (20000 points)', np.all(A_ < B_) and np.all(B_ < C_))
M0 = sp.symbols('M0', positive=True)
check('critical coupling: AB gap = M0 exactly when g^4 = M0(M0+8)(M0+2)(M0+6)',
      sp.expand(((M0 + 4) ** 2 - 4) * ((M0 + 4) ** 2 - 16) - M0 * (M0 + 8) * (M0 + 2) * (M0 + 6)) == 0)
Hs = np.diag([-1.3, 0.4, 2.0]); Eth = 0.0
for c in (0.0, 5.0):
    Mg = np.diag(np.maximum(Eth + c - np.diag(Hs + c * np.eye(3)), 0))
    if c == 0: M_ref = Mg
check('M_gap = (E_threshold - H)_+ is invariant under a common energy shift and maps continuum states to 0',
      np.allclose(Mg, M_ref) and M_ref[1, 1] == 0 and M_ref[0, 0] == 1.3)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
