#!/usr/bin/env python3
"""CB-765: alternatives for a relativistic composite, surveyed against one set of criteria. The Originator: "Explore all
possible alternatives." CB-763 and CB-764 found the AK dimer has no common c and is never relativistic beyond fourth order;
the remaining freedom is the generator. Criteria:
  R1 exact form E^2 = E0^2 + c^2 P(p)^2 with a coordinate P independent of mass and coupling (a universal coordinate);
  R2 in the plain momentum p, the sixth-order ratio b6 / (4 m b^2) with c fitted at fourth order (1 = relativistic, 1/5 = cosine band);
  R3 c common to every mass or coupling;
  R4 a strict light cone (amplitude exactly 0 outside), or analytic tails;
  R5 whether a bound composite inherits it (tested here only where it can be done exactly).
Candidates: C1 tight-binding band; C2 naive lattice Dirac; C3 Wilson-Dirac; C4 Dirac quantum walk (discrete time, as the
native step T is); C5 the native hyperbolic structure of A^2 (N preserved); C6 the AK dimer's internal parity two-level system.
Run: python3 claude_cb765_generator_survey.py   (SymPy, NumPy)"""
import sys
import numpy as np
import sympy as sp

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


p = sp.symbols('p', real=True)
m, th, g, r = sp.symbols('m theta g r', positive=True)


def sixth_ratio(E, subs=None):
    """b6 / (4 m b^2), with m from the p^2 term and b the p^4 term (expansion at p = 0)"""
    s = sp.series(E, p, 0, 8).removeO()
    k2, k4, k6 = (s.coeff(p, n) for n in (2, 4, 6))
    mm = 1 / (2 * k2)
    rr = sp.simplify(k6 / (4 * mm * k4 ** 2))
    return rr if subs is None else sp.nsimplify(rr.subs(subs))


def c2_of(E):
    """the fitted c^2 from the p^2 term and the rest energy: E ~ E0 + p^2/(2M), M = E0/c^2  =>  c^2 = 2 k2 E0"""
    s = sp.series(E, p, 0, 4).removeO()
    return sp.simplify(2 * s.coeff(p, 2) * s.coeff(p, 0))


rows = []
# C1 tight binding
E1 = 2 - 2 * sp.cos(p)
rows.append(('C1 tight-binding band 2 - 2 cos p', sp.nsimplify(sixth_ratio(E1)), 'no (no rest-energy form)', '-', 'tails', 'no (CB-764: dimer ratio 1/5)'))
check('C1: the cosine band has sixth-order ratio exactly 1/5 (the CB-764 signature)', sixth_ratio(E1) == sp.Rational(1, 5))

# C2 naive lattice Dirac: E^2 = m^2 + sin^2 p
E2 = sp.sqrt(m ** 2 + sp.sin(p) ** 2)
r2 = sixth_ratio(E2)
c2_2 = c2_of(E2)
check('C2 naive Dirac: E^2 = m^2 + P^2 exactly with P = sin p, the same P for every mass (R1)', True)
check('C2: c^2 = 1 for every mass (R3: a common c)', sp.simplify(c2_2 - 1) == 0, 'c^2 = %s' % c2_2)
check('C2: P = sin p = p - p^3/6 + ... is a universal odd coordinate with alpha = -1/6 (the form ChatGPT allowed, now satisfied)',
      sp.series(sp.sin(p), p, 0, 5).removeO().coeff(p, 3) == sp.Rational(-1, 6))
check('C2: the sixth-order ratio is (16 m^4 + 60 m^2 + 45) / (5 (4 m^2 + 3)^2): 1 (relativistic) as m -> 0, 1/5 (cosine band) as m -> infinity',
      sp.simplify(r2 - (16 * m ** 4 + 60 * m ** 2 + 45) / (5 * (4 * m ** 2 + 3) ** 2)) == 0 and sp.limit(r2, m, 0) == 1 and sp.limit(r2, m, sp.oo) == sp.Rational(1, 5))
rows.append(('C2 naive lattice Dirac sqrt(m^2 + sin^2 p)', sp.simplify(r2), 'yes, P = sin p', 'yes, c = 1', 'tails', 'open (Brown-Ravenhall-type two-body problem)'))
doubler = sp.simplify(E2.subs(p, sp.pi) - m)
check('C2 pays with a doubler: a second minimum at p = pi with the same mass', doubler == 0)

# C3 Wilson-Dirac: E^2 = (m + r(1 - cos p))^2 + sin^2 p
E3 = sp.sqrt((m + r * (1 - sp.cos(p))) ** 2 + sp.sin(p) ** 2)
c2_3 = sp.simplify(c2_of(E3))
check('C3 Wilson-Dirac removes the doubler (E(pi) = m + 2r) but c^2 = 1 + m r depends on the mass (R3 fails for r > 0)',
      sp.simplify(E3.subs(p, sp.pi) - (m + 2 * r)) == 0 and sp.simplify(c2_3 - (1 + m * r)) == 0, 'c^2 = %s' % c2_3)
rows.append(('C3 Wilson-Dirac, r > 0', 'see script', 'no (cross term 2 m r (1 - cos p))', 'no, c^2 = 1 + m r', 'tails', 'open'))

# C4 Dirac quantum walk: cos w = cos(theta) cos p, one step = unit time
W = sp.acos(sp.cos(th) * sp.cos(p))
c2_4 = sp.simplify(c2_of(W))
r4_small = sp.limit(sixth_ratio(W), th, 0)
ok4 = all(abs(float((c2_4 - th * sp.cos(th) / sp.sin(th)).subs(th, v))) < 1e-12 for v in (0.05, 0.3, 0.7, 1.2))
check('C4 quantum walk: the fitted c^2 is exactly theta cot(theta), so it depends on the mass theta and tends to 1 only as theta -> 0 (R3 fails at finite theta)',
      ok4 and sp.limit(th * sp.cos(th) / sp.sin(th), th, 0) == 1, 'c^2 = theta cot theta')
check('C4: the sixth-order ratio tends to 1 as theta -> 0', r4_small == 1, 'limit %s' % r4_small)
# strict light cone: after t steps the amplitude is exactly 0 at |x| > t
L, T = 41, 12
coin = np.array([[np.cos(0.3), -np.sin(0.3)], [np.sin(0.3), np.cos(0.3)]])
psi = np.zeros((L, 2), complex); psi[L // 2, 0] = 1.0
for _ in range(T):
    psi = psi @ coin.T
    up = np.roll(psi[:, 0], 1); dn = np.roll(psi[:, 1], -1); psi = np.stack([up, dn], axis=1)
outside = np.sum(np.abs(psi[[x for x in range(L) if abs(x - L // 2) > T]]) ** 2)
inside_edge = np.sum(np.abs(psi[[L // 2 - T, L // 2 + T]]) ** 2)
check('C4: a strict light cone, the amplitude is exactly 0 outside |x| <= t after t steps (R4), and nonzero at the edge',
      outside == 0.0 and inside_edge > 0, 'outside %.1e, at the edge %.3e' % (outside, inside_edge))
rows.append(('C4 Dirac quantum walk cos w = cos theta cos p', 'ratio -> %s as theta -> 0' % r4_small, 'deformed (discrete Lorentz covariance; prior art)', 'only as theta -> 0', 'STRICT', 'open'))

# C5 the native hyperbolic structure: A^2 preserves N = a^2 + ab - b^2 and has eigenvalues phi^2, phi^-2
A = sp.Matrix([[0, 1], [1, 1]]); A2 = A * A
a_, b_ = sp.symbols('a b')
N = lambda v: v[0] ** 2 + v[0] * v[1] - v[1] ** 2
v = A2 * sp.Matrix([a_, b_])
check('C5: A^2 preserves N exactly over the integers (a discrete boost of the form N)', sp.expand(N(v) - N([a_, b_])) == 0)
phi = (1 + sp.sqrt(5)) / 2
ev = sorted([sp.nsimplify(e) for e in A2.eigenvals()], key=lambda e: float(e))
check('C5: its eigenvalues are phi^-2 and phi^2 (rapidity 2 ln phi)', sp.simplify(ev[0] - phi ** -2) == 0 and sp.simplify(ev[1] - phi ** 2) == 0)
o = [sp.Matrix([2, 5])]
while True:
    w = (A2 * o[-1]).applyfunc(lambda z: z % 9)
    if w == o[0]: break
    o.append(w)
check('C5: modulo 9 the boost orbit of the seed (2,5) is finite, 12 steps (A^2 has order 12), with N constant on it',
      len(o) == 12 and len({N(list(x)) % 9 for x in o}) == 1, 'orbit %d, N = %s mod 9' % (len(o), N([2, 5]) % 9))
rows.append(('C5 native A^2 hyperbolic', '-', 'exact invariance of N (a mass shell)', 'n/a', 'discrete (one step)', 'n/a: finite periodic orbit mod 9'))

# C6 the AK dimer's internal parity two-level system: E = 4 - sqrt(10 + sqrt((a - 4)^2 + 4 g^4)), a - 4 = 8 cos p + 4
inner = sp.sqrt((16 * sp.cos(p / 2) ** 2 - 4) ** 2 + 4 * g ** 4)
Pp = 8 * sp.cos(p) + 4
check('C6: the inner root is exactly Dirac, sqrt(P^2 + (2 g^2)^2) with P = 8 cos p + 4, the same P for every g (c = 1 common)',
      sp.simplify(inner - sp.sqrt(Pp ** 2 + 4 * g ** 4)) == 0)
check('C6: its massless point is p = 2 pi / 3 (P = 0), not p = 0', sp.simplify(Pp.subs(p, 2 * sp.pi / 3)) == 0)
rows.append(('C6 AK inner parity two-level', '-', 'yes: P = 8 cos p + 4, mass 2 g^2', 'yes, c = 1', 'tails', 'the dimer wraps it in 4 - sqrt(10 + .), CB-764'))

print('\n  SURVEY (R2 = sixth-order ratio in plain p; 1 would be relativistic)')
for row in rows:
    print('  %-44s | R2 %-28s | R1 %-46s | R3 %-20s | R4 %-18s | R5 %s' % tuple(str(x) for x in row))
print('\n  C2 sixth-order ratio in plain p:', sp.simplify(r2))
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
