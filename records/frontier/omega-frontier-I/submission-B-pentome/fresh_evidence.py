"""fresh_evidence.py -- OmegaANCHOR step: fresh observations at a depth beyond exhaustive reach (depth 14, 9^14 = 2.3e13
states) tested against the law-derived census.  Two tests, typed separately:
  SUPPORT (deductive falsifier): every observed orbit length must be a predicted length.  One miss refutes the census.
  FREQUENCY (PROBABILISTIC): observed counts against the predicted state fractions L * n / 9^K (chi-square).  A pass is
  not a proof; it bounds how far the prediction can be wrong without detection."""
import sys, math
from collections import Counter
import propagate as P
K = int(sys.argv[1]); obs = Counter(int(l) for l in open(sys.argv[2]) if l.strip())
pred = {L: n for L, n in P.census(K).items() if n}
N = sum(obs.values()); tot = 9 ** K
support = [L for L in obs if L not in pred]
print('depth %d: %d fresh samples; %d predicted lengths; observed lengths outside the prediction: %s' % (K, N, len(pred), support or 'none'))
# chi-square over classes with expected >= 5, the rest pooled
exp = {L: N * L * n / tot for L, n in pred.items()}
big = [L for L in exp if exp[L] >= 5]; small = [L for L in exp if exp[L] < 5]
rows = [(str(L), obs.get(L, 0), exp[L]) for L in sorted(big)] + [('pooled', sum(obs.get(L, 0) for L in small), sum(exp[L] for L in small))]
chi = sum((o - e) ** 2 / e for _, o, e in rows if e > 0); df = len(rows) - 1
# upper tail of chi-square via the regularized incomplete gamma (series)
def gammaincc(s, x):
    if x <= 0: return 1.0
    term = summ = 1.0 / s; n = 1
    while term > 1e-15 * summ:
        term *= x / (s + n); summ += term; n += 1
    return 1 - math.exp(-x + s * math.log(x) - math.lgamma(s)) * summ
pval = gammaincc(df / 2, chi / 2)
for name, o, e in rows: print('   %-12s observed %5d expected %8.1f' % (name, o, e))
print('chi-square %.2f on %d degrees of freedom, p = %.3f' % (chi, df, pval))
