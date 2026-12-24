"""omega_resonance.py -- OmegaRESONANCE (proposed extension of OmegaQUALIFY): structural-equivalence report for
F_{beta,p^j} against its linear part A = [[0,1],[1,beta]] at an odd prime p. Every output carries its type.
  exact resonances    D   degrees 5, 9, 13, ... (lam mu = -1); never removable; no analytic conjugacy if the twist != 0
  locus               D   R_n(beta) mod p for n = 2..8 (locus.py): which degree carries a near-resonance
  (d, w)              D   least near-resonant degree and its divisor valuation (predict3.criterion3)
  certified depth V   D   Theorem B: censuses equal for every depth k <= V (certify.py)
  step margins        D   integrality of the normalization through degree DEG (normal9.py); all-depth collapse is
                          CONDITIONAL on these staying >= 1 at every degree (the missing Siegel-type lemma)
  prediction          C   criterion C: first differing depth j(d-1)+1 if j(d-1) < w, else 'equal at every depth'"""
import sys, sympy as sp
from predict3 import criterion3
import certify, normal9, twist
beta_s, lam_s = sp.symbols('beta lam')
_R = {}
def Rn(n):
    if n not in _R:
        g = lam_s ** 2 - beta_s * lam_s - 1; out = sp.Integer(1)
        for a in range(n + 1):
            b = n - a
            if a == b + 1 and b % 2 == 0: continue
            out *= sp.resultant(g, sp.expand(lam_s ** a * (beta_s - lam_s) ** b - lam_s), lam_s)
        _R[n] = sp.Poly(sp.expand(out), beta_s)
    return _R[n]
def report(p, beta, j, DEG=9):
    out = {'p': p, 'beta': beta, 'j': j}
    out['locus (D): least n <= 8 with p | R_n(beta)'] = next((n for n in range(2, 9) if Rn(n).eval(beta) % p == 0), '>8')
    D = (beta * beta + 4) % p
    if beta % p == 0 or D == 0:
        out['regime'] = 'p | beta' if beta % p == 0 else 'ramified (p | beta^2 + 4)'
        out['note'] = 'criterion C and the level-set lemma are stated for unit beta and unit beta^2 + 4 only'
        return out
    d, w = criterion3(p, beta); out['(d, w) (D)'] = (d, w)
    V = certify.certificate(p, beta, j); out['certified equal through depth (D)'] = V if V is not None else 'no certificate'
    f, gens, lam, mu = normal9.run(beta, DEG)
    nu = {n: min((twist.vK(c, p, beta) for comp in gens[n] for c in comp.values()), default=99) for n in gens}
    out['min step margin to degree %d (D)' % DEG] = min(j * (n - 1) + nu[n] for n in nu)
    out['prediction (C)'] = 'first differs at depth %d' % (j * (d - 1) + 1) if j * (d - 1) < w else 'equal at every depth'
    if j * (d - 1) == w: out['boundary'] = 'j(d-1) = w: equal by C and by data; the integrality route gives margin 0 here'
    return out
if __name__ == '__main__':
    for p, b, j in [(7, 12, 1), (7, 12, 2), (3, 5, 1), (3, 1, 1), (11, 1, 1), (19, 1, 1), (7, 2, 1), (17, 3492, 1), (3, 3, 2), (5, 1, 1)]:
        print(report(p, b, j), flush=True)
