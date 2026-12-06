"""Claude's independent check of four ChatGPT proposals of 6 December 2026: the adaptive information law, AT.PLAN,
IE.PLAN (inquiry economics) and KV.RELEVANCE (knowledge valuation). Written without reference to ChatGPT's
certificates; explicit tests, no asserts. Entropies under the uniform prior, compared to 1e-9.
Run: python3 records/cobuilder/verify_cobuilder_2026_12_06_f.py
"""
from collections import Counter
from itertools import product
from math import log2

results = []
close = lambda x, y: abs(x - y) < 1e-9


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


def H(values):
    c = Counter(values); n = sum(c.values())
    return sum(v / n * log2(n / v) for v in c.values())


# ---------- 1. adaptive information law: brute force over all 4096 fixed sequences on the full space ----------
def channels(k):
    m = 3 ** k
    out = [lambda s: s[0] % 3, lambda s: s[1] % 3]
    out += [(lambda r: (lambda s: s[0] if s[0] % 3 == r else m))(r) for r in range(3)]
    out += [(lambda r: (lambda s: s[1] if s[1] % 3 == r else m))(r) for r in range(3)]
    return out


for k in (1, 2, 3):
    m = 3 ** k
    S = [(a, b) for a in range(m) for b in range(m)]
    cols = [[q(s) for s in S] for q in channels(k)]
    best = max(H(zip(*(cols[i] for i in seq))) for seq in product(range(8), repeat=4))
    residual = 2 * log2(m) - best
    record("AI k=%d: best fixed residual entropy %.9f = 2(k-1)log2(3)/3 = %.9f; recovered fraction %.6f = 2/3 + 1/(3k)"
           % (k, residual, 2 * (k - 1) * log2(3) / 3, best / (2 * log2(m))),
           close(residual, 2 * (k - 1) * log2(3) / 3) and close(best / (2 * log2(m)), 2 / 3 + 1 / (3 * k)))


# ---------- 2. AT.PLAN: exact finite-horizon expected entropy, my own dynamic programme ----------
def V(F, qs, d):
    if d == 0 or len(F) == 1:
        return log2(len(F))
    best = None
    for q in qs:
        parts = Counter()
        groups = {}
        for x in F:
            groups.setdefault(q(x), []).append(x)
        v = sum(len(g) / len(F) * V(tuple(g), qs, d - 1) for g in groups.values())
        best = v if best is None else min(best, v)
    return best


W8 = tuple(range(8))
nested = {i: (lambda x, i=i: x < i) for i in (1, 2, 3)}
gain1 = {i: log2(8) - sum(len(g) / 8 * log2(len(g)) for g in ([x for x in W8 if q(x)], [x for x in W8 if not q(x)])) for i, q in nested.items()}
greedy = max(gain1, key=gain1.get)


def two_step_after(first):
    q = nested[first]
    return sum(len(g) / 8 * V(tuple(g), list(nested.values()), 1) for g in ([x for x in W8 if q(x)], [x for x in W8 if not q(x)]))


record("PL greedy picks x<3 (largest one-step gain); two-step optimum picks x<2",
       greedy == 3 and min(nested, key=two_step_after) == 2)
record("PL expected residual after two questions: optimum 1.4512050593, greedy-first 1.7012050593 (a quarter bit)",
       abs(two_step_after(2) - 1.4512050593) < 1e-9 and abs(two_step_after(3) - 1.7012050593) < 1e-9)
S81 = tuple((a, b) for a in range(9) for b in range(9))
Q8 = channels(2)
record("PL 81 states, eight restricted channels: minimal expected residual (4-d)log2(3) for d = 0..4",
       all(close(V(S81, Q8, d), (4 - d) * log2(3)) for d in range(5)))


# ---------- 3. IE.PLAN: every adaptive policy of depth <= 2 on the nested example, unit cost ----------
def policies(F, d):
    """(expected cost, expected residual entropy) of every policy that may stop at any node"""
    out = {(0.0, log2(len(F)))}
    if d == 0 or len(F) == 1:
        return out
    for q in nested.values():
        groups = [g for g in ([x for x in F if q(x)], [x for x in F if not q(x)]) if g]
        if len(groups) < 2:
            continue
        options = [policies(tuple(g), d - 1) for g in groups]
        for combo in product(*options):
            c = 1 + sum(len(g) / len(F) * pc for g, (pc, _) in zip(groups, combo))
            h = sum(len(g) / len(F) * ph for g, (_, ph) in zip(groups, combo))
            out.add((round(c, 12), round(h, 12)))
    return out


pts = policies(W8, 2)
front = sorted(p for p in pts if not any(o != p and o[0] <= p[0] and o[1] <= p[1] for o in pts))
claim = [(0, 3), (1, 2.045565997075035), (1.25, 1.938721875540867), (1.375, 1.7012050593046013), (2, 1.4512050593046013)]
record("IE nondominated (expected cost, residual entropy) points match the five claimed",
       len(front) == 5 and all(close(a[0], b[0]) and close(a[1], b[1]) for a, b in zip(front, claim)))
hull = [claim[0], claim[1], claim[3], claim[4]]
interp = claim[1][1] + (claim[3][1] - claim[1][1]) * (1.25 - 1) / (1.375 - 1)
slopes = [(hull[i][1] - hull[i + 1][1]) / (hull[i + 1][0] - hull[i][0]) for i in range(3)]
record("IE (1.25, 1.93872) lies above the lower convex envelope; transition prices 0.9544340029, 0.9182958341, 0.4",
       claim[2][1] > interp and close(slopes[0], 0.9544340029075) and abs(slopes[1] - 0.918295834) < 1e-9 and close(slopes[2], 0.4))

# ---------- 4. KV.RELEVANCE: I(T;Q)/H(Q) ----------
S = [(a, b) for a in range(9) for b in range(9)]


def rel(t, q):
    h = H([q(x) for x in S]); i = H([t(x) for x in S]) + h - H([(t(x), q(x)) for x in S])
    return h, i, (i / h if h > 1e-12 else None)


t = lambda x: x[0] % 3
cases = [(lambda x: x[1], (log2(9), 0)), (t, (log2(3), log2(3))), (lambda x: x[0], (log2(9), log2(3))),
         (lambda x: sum(x) % 3, (log2(3), 0)), (lambda x: x[0] if x[0] % 3 == 0 else 9, (1.4466166676, 0.9182958341))]
record("KV (H, I) for b, a mod 3, a, (a+b) mod 3 and the targeted readout match",
       all(abs(rel(t, q)[0] - e[0]) < 1e-9 and abs(rel(t, q)[1] - e[1]) < 1e-9 for q, e in cases))
record("KV the constant channel has no defined relevance", rel(t, lambda x: 0)[2] is None)
s = lambda x: sum(x) % 3
record("KV synergy: a mod 3 and b mod 3 each carry 0 bits about (a+b) mod 3; together log2(3)",
       abs(rel(s, lambda x: x[0] % 3)[1]) < 1e-12 and abs(rel(s, lambda x: x[1] % 3)[1]) < 1e-12
       and close(rel(s, lambda x: (x[0] % 3, x[1] % 3))[1], log2(3)))

print("TOTAL %d/%d PASS" % (sum(results), len(results)))
