"""CB-940: independent check of ChatGPT's planning power (R179, pentome_followup/design.py).
Paired binary outcomes, n pairs; each pair is discordant with probability d, split p10 = (d + delta)/2, p01 = (d - delta)/2.
Conditional exact McNemar (two-sided binomial test of the discordant split at 1/2), level alpha = 0.005 (Holm's first level
for ten primary tests). Unconditional power = sum over the number of discordant pairs. Exact, mpmath-free (fractions avoided:
log-space binomial terms)."""
from math import lgamma, log, exp
def logC(n, k): return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
def pmf(n, k, p): return exp(logC(n, k) + k * log(p) + (n - k) * log(1 - p)) if 0 < p < 1 else float(k == (n if p == 1 else 0))
def reject_set(m, alpha):
    # two-sided exact binomial test at 1/2: reject k when P(|X - m/2| >= |k - m/2|) <= alpha
    tail = [0.0] * (m + 1); pk = [pmf(m, k, .5) for k in range(m + 1)]
    out = set()
    for k in range(m + 1):
        dev = abs(k - m / 2); p = sum(pk[j] for j in range(m + 1) if abs(j - m / 2) >= dev - 1e-12)
        if p <= alpha: out.add(k)
    return out
def power(n, d, delta, alpha=0.005):
    q = (d + delta) / 2 / d   # P(discordant pair favors the first arm)
    tot = 0.0
    for m in range(0, n + 1):
        pm = pmf(n, m, d)
        if pm < 1e-15: continue
        R = reject_set(m, alpha)
        tot += pm * sum(pmf(m, k, q) for k in R)
    return tot
for n in (960, 1152):
    for d in (0.3, 0.4):
        print(n, d, 0.07, round(power(n, d, 0.07), 4))
