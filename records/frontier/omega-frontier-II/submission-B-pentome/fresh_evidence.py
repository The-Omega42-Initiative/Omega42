"""fresh_evidence.py -- OmegaANCHOR evaluation of the pre-registered batches (SAMPLING_PLAN.md) against the
instrument's predictions at the sampled depth (depth30.json holds every depth 2..30).
SUPPORT (deductive falsifier) and FREQUENCY (probabilistic, chi-square, alpha = 0.01) are reported separately."""
import json, math
from collections import Counter
d = json.load(open('depth30.json'))
plan = {'A': (3, 12), 'B': (3, 12), 'C': (5, 8), 'D': (7, 7)}
def gammaincc(s, x):
    if x <= 0: return 1.0
    term = summ = 1.0 / s; n = 1
    while term > 1e-15 * summ:
        term *= x / (s + n); summ += term; n += 1
    return 1 - math.exp(-x + s * math.log(x) - math.lgamma(s)) * summ
for t, (p, K) in plan.items():
    obs = Counter(int(l) for l in open('sample_%s.txt' % t) if l.strip()); N = sum(obs.values())
    pred = {int(L): n for L, n in d[t][str(K)]['dist'].items()}; tot = p ** (2 * K)
    miss = sorted(L for L in obs if L not in pred)
    exp = {L: N * L * n / tot for L, n in pred.items()}
    big = sorted(L for L in exp if exp[L] >= 5); small = [L for L in exp if exp[L] < 5]
    rows = [(str(L), obs.get(L, 0), exp[L]) for L in big] + [('pooled', sum(obs.get(L, 0) for L in small), sum(exp[L] for L in small))]
    rows = [r for r in rows if r[2] > 0]
    chi = sum((o - e) ** 2 / e for _, o, e in rows); df = len(rows) - 1
    pv = gammaincc(df / 2, chi / 2)
    print('%s (p=%d, depth %d, %d samples): SUPPORT %s; FREQUENCY chi-square %.2f on %d df, p = %.3f -> %s'
          % (t, p, K, N, 'PASS (every observed length predicted)' if not miss else 'FAIL %s' % miss[:5], chi, df, pv, 'pass' if pv >= 0.01 else 'REJECT'))
    for name, o, e in rows: print('      %-14s observed %5d expected %8.1f' % (name, o, e))
