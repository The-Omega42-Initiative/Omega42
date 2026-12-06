"""Claude's independent check of ChatGPT's depth-tower adaptive aperture theorem (6 December 2026).

ChatGPT's certificate computes the fixed optimum as a product of per-coordinate optima over distinct channels, which
assumes (a) a fixed policy is best split between the coordinates and (b) a repeated question adds nothing. This check
assumes neither: it enumerates every one of the 8^4 = 4096 fixed question sequences on the full space (Z/3^k)^2, and
computes the adaptive optimum by exact recursion over fibres. Explicit tests, no asserts.
Run: python3 records/cobuilder/verify_cobuilder_2026_12_06_e.py
"""
from itertools import product

results = []


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


def channels(k):
    m = 3 ** k
    out = [lambda s: s[0] % 3, lambda s: s[1] % 3]
    out += [(lambda r: (lambda s: s[0] if s[0] % 3 == r else m))(r) for r in range(3)]
    out += [(lambda r: (lambda s: s[1] if s[1] % 3 == r else m))(r) for r in range(3)]
    return out


def fixed_optimum(k):
    m = 3 ** k
    S = [(a, b) for a in range(m) for b in range(m)]
    Q = channels(k)
    cols = [[q(s) for s in S] for q in Q]           # precomputed readouts
    best = 0
    for seq in product(range(8), repeat=4):
        best = max(best, len(set(zip(*(cols[i] for i in seq)))))
    return best


def adaptive_optimum(k, depth=4):
    m = 3 ** k
    S = tuple((a, b) for a in range(m) for b in range(m))
    Q = channels(k)
    memo = {}

    def best(F, d):
        if d == 0 or len(F) == 1:
            return 1
        key = (F, d)
        if key not in memo:
            v = 0
            for q in Q:
                parts = {}
                for s in F:
                    parts.setdefault(q(s), []).append(s)
                v = max(v, sum(best(tuple(G), d - 1) for G in parts.values()))
            memo[key] = v
        return memo[key]
    return best(S, depth)


for k in (1, 2, 3):
    s = 3 ** (k - 1)
    f, a = fixed_optimum(k), adaptive_optimum(k)
    record("k=%d: brute-force fixed optimum %d = (2s+1)^2 = %d; adaptive optimum %d = 9^k = %d" % (k, f, (2 * s + 1) ** 2, a, 9 ** k),
           f == (2 * s + 1) ** 2 if k > 1 else f == 9)
    record("k=%d: adaptive optimum equals 9^k (every state identified)" % k, a == 9 ** k)
    record("k=%d: %s" % (k, "strict adaptive advantage" if k > 1 else "negative control: no advantage at k=1"), (a > f) if k > 1 else (a == f))
f4 = fixed_optimum(4)
record("k=4: brute-force fixed optimum %d = (2*27+1)^2 = 3025" % f4, f4 == 3025)
record("algebra: (2s+1)^2 - (s+1)(3s) = s^2 + s + 1 and (2s+1)^2 / 9^k -> 4/9",
       all((2 * s + 1) ** 2 - (s + 1) * 3 * s == s * s + s + 1 for s in range(3, 200))
       and abs((2 * 3 ** 9 + 1) ** 2 / 9 ** 10 - 4 / 9) < 1e-4)

print("TOTAL %d/%d PASS" % (sum(results), len(results)))
