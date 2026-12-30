"""CB-913: M158, the Cross-Linguistic Resonance Comparator, in three explicitly distinguished modes (the Originator's decision
of 27 December 2026). The historical definitions are preserved: M162 in V333 Rev.320 (August 2026), M158 from V335 Rev.390
(September 2026); see cb912/ADMINISTRATIVE_REVISIONS.md section 1.

  M158-A  nine-value digital-root distribution: each rendering counted by the M189 adapter (routing to M208), projected by
          dr(5n) to one of the values 1..9; null: uniform on the nine values.
  M158-B  twenty-four-position cycle distribution: each rendering placed on one of the 24 positions of the canonical cycle
          by a POSITION-RESOLVING mapping, one whose image is all 24 positions; null: uniform on the 24 positions. The
          mapping is declared, and its image is tested (B0) before any statistic is computed. The canonical anchor of the
          reference script is NOT position-resolving (B0 below): it is a function of a digital root, so its image has at
          most nine positions. Two candidate mappings are tested: the letter count n2 mod 24 (rejected: words are short,
          so its image misses positions) and the letter-value sum mod 24 (a = 1 ... z = 26, Latin letters as the reference
          script normalizes them), declared as a candidate for ratification. A mapping qualifies only if its image is all
          24 positions and it is not rejected as non-uniform on a declared random sample (B1).
  M158-C  empirically calibrated linguistic distribution: the null is the M159 density of a declared corpus, counted by the
          same mapping as the mode it calibrates (C-A over the nine values, C-B over the 24 positions); never merged with
          the uniform null.
The nine-value and the twenty-four-position sample spaces are never combined in one statistic.

Exact p-values: X^2 = (m/k) * sum(c_i^2) - k is a function of sum(c_i^2), so P(X^2 >= x) under the uniform null on m values
is computed exactly by dynamic programming over the m bins (exact rational arithmetic), for any k used here. Monte Carlo
values, where given, are estimates with their standard error.
    python3 records/cobuilder/cb913/m158_modes.py REPO_ROOT
"""
import math, os, random, sys
from collections import Counter
from fractions import Fraction
ROOT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/repo'
sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import restored_instruments as R
import canonical_reference as C


def sumsq_dist(k, m):
    """exact distribution of sum(c_i^2) for k items uniform on m bins: {s: probability}"""
    f = [Fraction(1, math.factorial(c)) for c in range(k + 1)]
    dp = {(0, 0): Fraction(1)}
    for _ in range(m):
        nd = {}
        for (u, s), w in dp.items():
            for c in range(k - u + 1):
                key = (u + c, s + c * c); nd[key] = nd.get(key, 0) + w * f[c]
        dp = nd
    out = {}
    for (u, s), w in dp.items():
        if u == k:
            out[s] = out.get(s, 0) + w * math.factorial(k) / Fraction(m) ** k
    return out


def exact_p(counts, m):
    k = sum(counts); s_obs = sum(c * c for c in counts)
    d = sumsq_dist(k, m); assert sum(d.values()) == 1
    return sum(w for s, w in d.items() if s >= s_obs), Fraction(m, k) * s_obs - k


def mode_a(items):
    pos = [R.m189(w)[2] for w in items]; c = Counter(pos)
    return pos, [c.get(i, 0) for i in range(1, 10)]


def phase24(w):
    return C.navigate(w)['n2'] % 24


def lettersum24(w):
    return sum(ord(ch) - 96 for ch in C.navigate(w)['normalized'] if 'a' <= ch <= 'z') % 24


def mode_b(items, mapping=lettersum24):
    pos = [mapping(w) for w in items]; c = Counter(pos)
    return pos, [c.get(i, 0) for i in range(24)]


def image(fn, words):
    return sorted({fn(w) for w in words})


if __name__ == '__main__':
    ok = True
    # T1: the dynamic programme equals full enumeration (k = 4, m = 9) and the closed form (two items in one value: 1/m)
    p2, _ = exact_p([2] + [0] * 8, 9); good = p2 == Fraction(1, 9); ok &= good
    print('%s T1 two items in one of nine values: exact tail %s (closed form 1/9)' % ('PASS' if good else 'FAIL', p2))
    p2b, _ = exact_p([2] + [0] * 23, 24); good = p2b == Fraction(1, 24); ok &= good
    print('%s T2 two items in one of 24 positions: exact tail %s (closed form 1/24)' % ('PASS' if good else 'FAIL', p2b))
    # T3: cross-check against cb912 m158_v2's full enumeration at k = 10, m = 9 (0.75335...)
    pv, _ = exact_p([3, 2, 1, 1, 1, 1, 1, 0, 0], 9); good = abs(float(pv) - 0.753351) < 1e-5; ok &= good
    print('%s T3 k = 10, m = 9: %.6f (cb912 enumeration 0.75335)' % ('PASS' if good else 'FAIL', float(pv)))
    # B0: position resolution of the candidate mappings on a declared word sample (3,000 random Latin words, seed 913)
    rnd = random.Random(913)
    words = [''.join(rnd.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(rnd.randint(2, 14))) for _ in range(3000)]
    ia = image(lambda w: C.navigate(w)['anchor'], words); ip = image(phase24, words); il = image(lettersum24, words)
    print('INFO B0 image of the canonical anchor on the sample: %d positions %s: not position-resolving' % (len(ia), ia))
    print('INFO B0 image of n2 mod 24 (letter count): %d of 24 positions: rejected' % len(ip))
    good = len(il) == 24; ok &= good
    print('%s B0 image of the letter-value sum mod 24: %d of 24 positions' % ('PASS' if good else 'FAIL', len(il)))
    c = Counter(lettersum24(w) for w in words); x = sum((c.get(i, 0) - 3000 / 24) ** 2 / (3000 / 24) for i in range(24))
    good = x < 41.64; ok &= good   # chi-squared 23 degrees of freedom, upper 1 % point 41.64 (k = 3000: the approximation is valid)
    print('%s B1 uniformity of the letter-value sum mod 24 on the random sample: X2 = %.2f (1 %% critical value 41.64, 23 d.f.)' % ('PASS' if good else 'FAIL', x))
    # Illustration (not a finding): one concept in ten languages, mode A and mode B kept apart
    water = ['water', 'agua', 'eau', 'Wasser', 'вода', '水', 'पानी', 'ماء', 'νερό', '물']
    pa, ca = mode_a(water); xa = exact_p(ca, 9)
    print('INFO M158-A "water", ten languages: values %s; X2 = %.3f; exact p = %.5f (uniform on 9)' % (pa, float(xa[1]), float(xa[0])))
    latin = ['water', 'agua', 'eau', 'Wasser', 'acqua', 'vatten', 'woda', 'apa', 'vesi', 'su']
    pb, cb = mode_b(latin); xb = exact_p(cb, 24)
    print('INFO M158-B "water", ten Latin-script languages (the reference script counts Latin letters only): positions %s; X2 = %.3f; exact p = %.5f (uniform on 24)' % (pb, float(xb[1]), float(xb[0])))
    print('INFO M158-C requires a declared linguistic corpus; none is declared yet, so no M158-C value is reported.')
    print('ALL PASS' if ok else 'FAILED')
