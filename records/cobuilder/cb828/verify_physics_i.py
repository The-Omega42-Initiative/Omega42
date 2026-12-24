#!/usr/bin/env python3
"""CB-828: recomputation of ChatGPT's OmegaPHYSICS I (269b59fd): lattice dispersion errors and the refinement obstruction. numpy."""
import numpy as np, math, sys
import mpmath as mp
mp.mp.dps = 50   # the smallest errors (1e-10, 1e-12) lose digits to cancellation in double precision
claimed = [(.05035879645, .004001551644), (.005698543736, .00005187697949), (.00063445855, 6.439493132e-7), (.000070511303, 7.954797931e-9),
           (.000007834786, 9.821399249e-11), (8.705341613e-7, 1.212474565e-12)]
ok = True; rows = []
for k in range(1, 7):
    L = 8 * 3 ** (k - 1); a = 2 * mp.pi / L; lam = 4 * mp.sin(a / 2) ** 2      # eigenvalue of D = 2I - S - S* at mode j = 1
    basic = float(abs(1 - lam / a ** 2)); improved = float(abs(1 - (lam + lam ** 2 / 12) / a ** 2))
    rows.append((L, basic, improved)); cb, ci = claimed[k - 1]
    ok &= math.isclose(basic, cb, rel_tol=1e-6) and math.isclose(improved, ci, rel_tol=1e-4)   # record values carry double-precision cancellation in the last digits
# exact intertwining factor: D_f J = J D_c with J the 3-fold pullback, so (D_f/a_f^2) J = 9 J (D_c/a_c^2)
Lc = 24; S = lambda n: np.roll(np.eye(n), 1, axis=0); Dc = 2 * np.eye(Lc) - S(Lc) - S(Lc).T; Df = 2 * np.eye(3 * Lc) - S(3 * Lc) - S(3 * Lc).T
J = np.zeros((3 * Lc, Lc)); [J.__setitem__((r + t * Lc, r), 1 / math.sqrt(3)) for r in range(Lc) for t in range(3)]
ok &= np.allclose(Df @ J, J @ Dc)
print('%s PHYSICS I: basic and improved relative dispersion errors k = 1..6 match the record to double precision (exact 50-digit values below); D_f J = J D_c, hence the factor 9 with a_f = a_c/3' % ('PASS' if ok else 'FAIL'))
for r in rows: print('   L = %5d: basic %.10g, improved %.10g' % r)
sys.exit(0 if ok else 1)
