#!/usr/bin/env python3
"""CB-837: two exact facts behind the gauge-group obstruction of P0108 section 11.
(G1) The norm-one torus of Z[phi], N(a + b phi) = a^2 + ab - b^2 = 1, is noncompact at the real place: phi^2 has norm 1 and
     |phi^(2n)| grows without bound (real points ~ SO(1,1) x {+-1}); at the 3-adic place it is compact and profinite, cyclic of order
     4*3^(k-1) modulo 3^k (CB-834 E4). Neither place supplies a compact connected circle U(1).
(G2) For the Eisenstein field Q(sqrt(-3)), where the prime 3 ramifies, the norm form a^2 - ab + b^2 is positive definite: its real
     norm-one points form a compact circle (the complex numbers of modulus 1), the roots of unity w = exp(2 pi i/3) used by every quantum
     construction of the project live there, and its integral units are the six sixth roots of unity."""
import math, itertools, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
phi = (1 + 5 ** 0.5) / 2
N = lambda a, b: a * a + a * b - b * b
check('G1 N(phi^2) = N(1 + phi) = 1, and phi^(2n) = 6.85, 46.98, 322.0 for n = 2, 4, 6: the real norm-one group is unbounded (noncompact)',
      N(1, 1) == 1 and phi ** 12 > 300, [round(phi ** (2 * n), 2) for n in (2, 4, 6)])
E = lambda a, b: a * a - a * b + b * b
pos = all(E(a, b) > 0 for a in range(-20, 21) for b in range(-20, 21) if (a, b) != (0, 0))
units = sorted((a, b) for a in range(-3, 4) for b in range(-3, 4) if E(a, b) == 1)
check('G2 Eisenstein norm a^2 - ab + b^2 positive definite on the integer lattice; exactly 6 integral units (sixth roots of unity); 3 = -w^2 (1 - w)^2 ramifies',
      pos and len(units) == 6 and E(1, -1) == 3, units)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
