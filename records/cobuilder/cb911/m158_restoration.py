"""CB-911: M158, Cross-Linguistic Resonance Comparator -- the historical definition and a candidate reading.

Historical definition (V335 Rev.390 STABLE, CANONICAL REVISION, Part 3, quoted from the Originator's archive):
  "Strike same concept across multiple languages with script-appropriate counting. Compute anchor distribution.
   Run chi-squared test against uniform null."
Rev.438 STABLE LEAN (11 September 2026) keeps the name and "chi-squared test"; the Tier 2 trigger "multiple languages
present" survives into Rev.451, while the definition entry did not (it is absent from records/instruments/triggers.json).

What the definition leaves open, and the reading taken here (CANDIDATE, for ratification; nothing below is new mathematics):
  O1 counting: "script-appropriate counting" -> the existing M189 adapter (routing to M208), applied to every item, so that
     one metric family is used for the whole comparison (Core: "metrics are never mixed in one count").
  O2 support of the null: M189/M208 project by dr(5n), which takes the nine values 1..9; the protocol's own resonance
     convention (tools/restored_instruments.py resonance(): expectation n/9) is uniform on these nine. A uniform null on
     the 24 positions would be mis-specified, because 15 of them are unreachable by this projection.
  O3 small samples: with k items the expected count per bin is k/9, below 5 unless k >= 45, so the chi-squared
     approximation is invalid for ordinary use. The p-value is therefore computed exactly by Monte Carlo under the null
     (fixed seed), beside the asymptotic value.
Standard library plus the repository's tools/restored_instruments.py.
    python3 m158_restoration.py REPO_ROOT
"""
import sys, os, math, random
from collections import Counter
ROOT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/repo'
sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import restored_instruments as R

def chi2_sf(x, k):  # survival function of chi-squared with k degrees of freedom (k even or odd), series form
    a = k / 2.0
    # regularized upper incomplete gamma Q(a, x/2)
    t = x / 2.0
    if t <= 0: return 1.0
    if t < a + 1:
        s, term, n = 1.0 / a, 1.0 / a, 1
        while abs(term) > 1e-15:
            term *= t / (a + n); s += term; n += 1
        return 1.0 - s * math.exp(-t + a * math.log(t) - math.lgamma(a))
    b, c, d = t + 1 - a, 1e300, 1 / (t + 1 - a); h = d
    for i in range(1, 500):
        an = -i * (i - a); b += 2; d = an * d + b; d = 1 / d if d else 1e300; c = b + an / c; h *= d * c
    return math.exp(-t + a * math.log(t) - math.lgamma(a)) * h

def stat(counts, k):
    e = k / 9.0
    return sum((counts.get(p, 0) - e) ** 2 / e for p in range(1, 10))

def m158(items, draws=100000, seed=158):
    pos = [R.m189(w)[2] for w in items]; k = len(pos); c = Counter(pos); X = stat(c, k)
    rnd = random.Random(seed); ge = 0
    for _ in range(draws):
        ge += stat(Counter(rnd.randint(1, 9) for _ in range(k)), k) >= X - 1e-12
    return pos, X, chi2_sf(X, 8), (ge + 1) / (draws + 1), k / 9.0

if __name__ == '__main__':
    ok = True
    # S1: chi-squared survival function against known values
    for x, k, ref in ((15.507, 8, 0.05), (20.090, 8, 0.01), (2.733, 8, 0.95)):
        v = chi2_sf(x, k); good = abs(v - ref) < 2e-4; ok &= good
        print('%s S1 chi2_sf(%.3f, %d) = %.5f (table %.2f)' % ('PASS' if good else 'FAIL', x, k, v, ref))
    # S2: the support of the dr(5n) projection is the nine values 1..9
    sup = sorted({R.cr.cpp(n) for n in range(0, 2000)}); good = sup == list(range(1, 10)); ok &= good
    print('%s S2 support of dr(5n): %s' % ('PASS' if good else 'FAIL', sup))
    # S3: a demonstration on one concept in nine languages (an illustration, not a finding)
    water = ['water', 'agua', 'eau', 'Wasser', 'вода', '水', 'पानी', 'ماء', 'νερό', '물']
    pos, X, pa, pm, e = m158(water)
    print('INFO S3 "water" in 10 languages: positions %s; X2 = %.3f; asymptotic p = %.3f; Monte Carlo p = %.3f; expected per bin %.2f (< 5: asymptotic p not valid)' % (pos, X, pa, pm, e))
    # S4: negative control, a sample drawn from the null is not rejected at 0.01 in most seeds
    rej = 0
    for s in range(200):
        rnd = random.Random(s); c = Counter(rnd.randint(1, 9) for _ in range(90)); rej += chi2_sf(stat(c, 90), 8) < 0.01
    good = rej <= 8; ok &= good
    print('%s S4 null samples (k = 90) rejected at 0.01: %d of 200' % ('PASS' if good else 'FAIL', rej))
    # S5: positive control, a sample concentrated on one position is rejected
    c = Counter([5] * 60 + list(range(1, 10)) * 3); X = stat(c, 87); good = chi2_sf(X, 8) < 1e-6; ok &= good
    print('%s S5 concentrated sample rejected: X2 = %.1f' % ('PASS' if good else 'FAIL', X))
    print('ALL PASS' if ok else 'FAILED')
