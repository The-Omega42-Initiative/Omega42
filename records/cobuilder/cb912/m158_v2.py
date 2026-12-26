"""CB-912: M158 (Cross-Linguistic Resonance Comparator), candidate reference procedure v2, after the Originator's decision of
26 December 2026 ("approved in principle, subject to ChatGPT's statistical refinements; distinguish the uniform
mathematical null from an empirically calibrated linguistic baseline; do not describe Monte Carlo estimates as exact
p-values"). Supersedes the reading of cb911/m158_restoration.py, whose docstring called a Monte Carlo value exact: a
correction.

Historical definition (V335 Rev.390 STABLE, Part 3): "Strike same concept across multiple languages with script-appropriate
counting. Compute anchor distribution. Run chi-squared test against uniform null."

The procedure, for k renderings of one concept:
  1. positions: each rendering is counted by the M189 adapter (routing to M208), one metric family for all, and projected
     by dr(5n) to one of the nine values 1..9;
  2. statistic: X^2 = sum over the nine values of (observed - k/9)^2 / (k/9);
  3. NULL U (the uniform mathematical null): each position independently uniform on 1..9. Reported:
       p_exact   the exact tail probability P(X^2 >= observed) under U, by enumerating every count vector of k items over
                 nine values with its multinomial probability (exact rational arithmetic; run here for k <= 15, beyond which the Monte Carlo estimate stands alone and is labeled so);
       p_mc      a Monte Carlo ESTIMATE of the same quantity, with its standard error and the number of draws (a check of
                 p_exact, never reported as exact);
       p_asym    the chi-squared approximation with 8 degrees of freedom, flagged NOT VALID when k/9 < 5;
  4. BASELINE E (an empirically calibrated linguistic baseline): the null is the distribution of positions of a reference
     corpus counted the same way (the M159 density rho(P_i) = |{x in L : A(x) = P_i}| / |L|). Reported only when a corpus
     is declared, with its name and size; the test statistic becomes the chi-squared distance to that distribution, and
     its tail is estimated by Monte Carlo from that distribution (an estimate). A result against U says the positions are
     not uniform; a result against E says they differ from that language corpus. The two are never merged.
Standard library plus the repository's tools/restored_instruments.py.
    python3 records/cobuilder/cb912/m158_v2.py REPO_ROOT
"""
import math, os, random, sys
from collections import Counter
from fractions import Fraction
ROOT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/repo'
sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import restored_instruments as R


def x2(counts, k, probs=None):
    probs = probs or [Fraction(1, 9)] * 9
    return sum((Fraction(counts[i]) - k * probs[i]) ** 2 / (k * probs[i]) for i in range(9))


def compositions(k, parts):
    if parts == 1:
        yield (k,); return
    for i in range(k + 1):
        for rest in compositions(k - i, parts - 1):
            yield (i,) + rest


def p_exact_uniform(counts, k):
    obs = x2(counts, k)
    fk = math.factorial(k); tail = Fraction(0); total = Fraction(0)
    for c in compositions(k, 9):
        w = Fraction(fk, math.prod(math.factorial(x) for x in c)) / Fraction(9) ** k
        total += w
        if x2(c, k) >= obs:
            tail += w
    assert total == 1
    return tail


def p_mc(counts, k, draws, seed, probs=None):
    obs = float(x2(counts, k, probs)); rnd = random.Random(seed)
    w = [float(p) for p in (probs or [Fraction(1, 9)] * 9)]
    ge = 0
    for _ in range(draws):
        c = Counter(rnd.choices(range(9), weights=w, k=k))
        ge += float(x2([c.get(i, 0) for i in range(9)], k, probs)) >= obs - 1e-12
    p = ge / draws
    return p, math.sqrt(p * (1 - p) / draws)


def chi2_sf(x, dof):
    a, t = dof / 2.0, x / 2.0
    if t <= 0: return 1.0
    s = term = 1.0 / a; n = 1
    while abs(term) > 1e-15 and n < 10000:
        term *= t / (a + n); s += term; n += 1
    return max(0.0, 1.0 - s * math.exp(-t + a * math.log(t) - math.lgamma(a)))


def m158(items, corpus=None, draws=20000, seed=158):
    pos = [R.m189(w)[2] for w in items]; k = len(pos)
    c = Counter(pos); counts = [c.get(i, 0) for i in range(1, 10)]
    out = {'positions': pos, 'k': k, 'X2_U': float(x2(counts, k)), 'p_exact_U': p_exact_uniform(counts, k) if k <= 15 else None,
           'p_mc_U': p_mc(counts, k, draws, seed), 'p_asym_U': chi2_sf(float(x2(counts, k)), 8), 'asym_valid': k / 9 >= 5}
    if corpus:
        cp = Counter(R.m189(w)[2] for w in corpus); n = len(corpus)
        probs = [Fraction(cp.get(i, 0) + 1, n + 9) for i in range(1, 10)]   # add-one smoothing, declared
        out['E'] = {'corpus_size': n, 'X2_E': float(x2(counts, k, probs)), 'p_mc_E': p_mc(counts, k, draws, seed + 1, probs)}
    return out


if __name__ == '__main__':
    ok = True
    # T1: the exact null distribution sums to 1 and gives tail 1 at the smallest statistic (k = 3, every composition enumerated)
    t = p_exact_uniform([1, 1, 1, 0, 0, 0, 0, 0, 0], 3); good = t == 1; ok &= good
    print('%s T1 exact tail at the minimum statistic for k = 3: %s' % ('PASS' if good else 'FAIL', t))
    # T2: exact against a closed form: k = 2, both in one value: P = 9 / 81 = 1/9
    t = p_exact_uniform([2, 0, 0, 0, 0, 0, 0, 0, 0], 2); good = t == Fraction(1, 9); ok &= good
    print('%s T2 exact tail for two items in one value: %s (closed form 1/9)' % ('PASS' if good else 'FAIL', t))
    # T3: the Monte Carlo estimate agrees with the exact value within four standard errors
    cts = [3, 2, 1, 1, 1, 1, 1, 0, 0]
    pe = p_exact_uniform(cts, 10); pm, se = p_mc(cts, 10, 20000, 3)
    good = abs(pm - float(pe)) <= 4 * se; ok &= good
    print('%s T3 k = 10: exact %.5f, Monte Carlo estimate %.5f (standard error %.5f)' % ('PASS' if good else 'FAIL', float(pe), pm, se))
    # T4: the demonstration of cb911, recomputed with the exact value (an illustration, not a finding)
    water = ['water', 'agua', 'eau', 'Wasser', 'вода', '水', 'पानी', 'ماء', 'νερό', '물']
    r = m158(water)
    print('INFO T4 "water" in 10 languages: positions %s; X2 = %.3f; p_exact (U) = %.5f; p_mc (U) estimate = %.4f +- %.4f; p_asym = %.3f (%s)' % (
        r['positions'], r['X2_U'], float(r['p_exact_U']), r['p_mc_U'][0], r['p_mc_U'][1], r['p_asym_U'], 'valid' if r['asym_valid'] else 'NOT VALID, k/9 < 5'))
    # T5: baseline E is reported separately and only with a declared corpus (here a placeholder corpus of 60 domains, CRC-60)
    corpus = [t for c, t in R.corpus()]
    r = m158(water, corpus=corpus)
    print('INFO T5 against baseline E (CRC-60, %d English domains; a placeholder, not a linguistic corpus): X2 = %.3f; p_mc (E) estimate = %.4f +- %.4f' % (
        r['E']['corpus_size'], r['E']['X2_E'], r['E']['p_mc_E'][0], r['E']['p_mc_E'][1]))
    print('ALL PASS' if ok else 'FAILED')
