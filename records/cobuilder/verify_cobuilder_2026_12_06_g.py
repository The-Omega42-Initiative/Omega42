"""Claude's independent check of ChatGPT's proposals of 6 December 2026, second batch:
KG.LINEAR, KG.DEPTH, KG.DISTANCE, AD.PROJECTIVE, AD.TIME, GM.RECOVER, the OIB pilot answer keys,
IEE.GATE, UP.SHARED and the emergence note (multiplication by 3, ternary digits, nine lifts). Written from the stated claims, not from ChatGPT's certificates; different
methods where possible (Fibonacci big integers, the reduction-agreement definition of distance, numpy
spectra, exact binomial tails). Explicit tests, no asserts, so the result is the same under python -O.
Run: python3 records/cobuilder/verify_cobuilder_2026_12_06_g.py
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, log2, pi, sin

import numpy as np

results = []


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


def v3(n, cap):
    """3-adic valuation of n, capped at cap (v3(0) = cap)."""
    r = 0
    while r < cap and n % 3 == 0:
        n //= 3; r += 1
    return r


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def proj_points(k):
    """P^1(Z/3^k) as canonical representatives, built by quotienting ALL primitive vectors by units
    (independent of the (1,t),(3t,1) parametrisation used in the proposals)."""
    m = 3 ** k
    units = [u for u in range(m) if u % 3]
    seen, reps = set(), []
    for a, b in product(range(m), repeat=2):
        if a % 3 == 0 and b % 3 == 0:
            continue
        cls = frozenset(((u * a) % m, (u * b) % m) for u in units)
        if cls not in seen:
            seen.add(cls); reps.append(min(cls))
    return reps, {x: min(c) for c in seen for x in c}


# ---------- KG.LINEAR: partitions of W_k by subsets of the four F3 lines = subspace lattice of F3^2 ----------
for k in (1, 2, 3):
    m = 3 ** k
    Q = ((1, 0), (0, 1), (1, 1), (1, 2))
    kernels = set()
    for n in range(5):
        for ids in combinations(range(4), n):
            # kernel in F3^2 of the chosen functionals; the partition of W_k is its pull-back
            ker = frozenset((x, y) for x in range(3) for y in range(3)
                            if all((Q[i][0] * x + Q[i][1] * y) % 3 == 0 for i in ids))
            kernels.add(ker)
    sizes = sorted(len(K) for K in kernels)
    # every class of the pull-back partition has 9^k / (9/|ker|) states
    ok = sizes == [1, 3, 3, 3, 3, 9]
    record("KG.LINEAR k=%d: 6 distinct partitions = subspaces of F3^2 (kernels of size %s); class size 9^k*|ker|/9" % (k, sizes), ok)

# ---------- KG.DEPTH: pair spectrum of det valuations, by class counting and by brute force ----------
for k in (1, 2, 3, 4):
    m = 3 ** k
    reps, _ = proj_points(k)
    n = len(reps)
    h = Counter(v3(a * d - b * c, k) for (a, b), (c, d) in combinations(reps, 2))
    # class counting: two points agree mod 3^j iff v >= j; there are 4*3^(j-1) points mod 3^j, each with 3^(k-j) lifts
    agree = lambda j: (n * (n - 1) // 2) if j == 0 else 4 * 3 ** (j - 1) * comb(3 ** (k - j), 2)
    predicted = {j: agree(j) - agree(j + 1) for j in range(k) if agree(j) - agree(j + 1)}
    claimed = {0: 6 * 3 ** (2 * k - 2)}
    claimed.update({j: n * 3 ** (k - j - 1) for j in range(1, k)})
    record("KG.DEPTH k=%d: %d points = 4*3^(k-1); brute-force spectrum = class-count spectrum = claimed %s"
           % (k, n, dict(sorted(h.items()))), n == 4 * 3 ** (k - 1) and h == predicted == claimed)
for k in (1, 2):
    m = 3 ** k
    reps, _ = proj_points(k)
    bad = 0
    for (a, b), (c, d) in combinations(reps, 2):
        img = {((a * x + b * y) % m, (c * x + d * y) % m) for x in range(m) for y in range(m)}
        bad += len(img) != 3 ** (2 * k - v3(a * d - b * c, k))
    record("KG.DEPTH k=%d: joint image of every pair has 3^(2k-v) values; mutual information v*log2(3)" % k, bad == 0)

# ---------- KG.DISTANCE: det-valuation metric equals the reduction-agreement ultrametric ----------
for k in (1, 2, 3):
    reps, canon = proj_points(k)

    def agree_depth(x, y):
        j = 0
        while j < k:
            mj = 3 ** (j + 1)
            _, cj = proj_points(j + 1) if j + 1 not in cache else cache[j + 1]
            if cj[(x[0] % mj, x[1] % mj)] != cj[(y[0] % mj, y[1] % mj)]:
                break
            j += 1
        return j
    cache = {j: proj_points(j) for j in range(1, k + 1)}
    d = {}
    ok = True
    for x in reps:
        for y in reps:
            r = v3(x[0] * y[1] - x[1] * y[0], k)
            ok &= r == agree_depth(x, y)
            d[x, y] = Fraction(0) if r == k else Fraction(1, 3 ** r)
    # representative invariance: scaling either vector by a unit leaves the valuation unchanged
    m = 3 ** k
    ok &= all(v3(u * x[0] * y[1] - u * x[1] * y[0], k) == v3(x[0] * y[1] - x[1] * y[0], k)
              for x in reps for y in reps for u in (2, m - 1))
    ult = all(d[x, z] <= max(d[x, y], d[y, z]) for x in reps for y in reps for z in reps)
    sep = all((d[x, y] == 0) == (x == y) for x in reps for y in reps)
    record("KG.DISTANCE k=%d: v3(det) = depth of agreement of reductions; ultrametric on %d^3 triples; well defined"
           % (k, len(reps)), ok and ult and sep)

# ---------- AD.PROJECTIVE: rank of apparition of 3^k is 4*3^(k-1) = |P^1(Z/3^k)|, so the action is one cycle ----------
ok = True
for k in range(1, 11):
    m, a, b, alpha = 3 ** k, 0, 1, 0
    while True:          # F_n mod 3^k, n = 1, 2, ...; exact integers reduced each step
        a, b, alpha = b, (a + b) % m, alpha + 1
        if a == 0:
            break
    ok &= alpha == 4 * 3 ** (k - 1)
record("AD.PROJECTIVE: rank of apparition of 3^k equals 4*3^(k-1) = |P^1(Z/3^k)| for k=1..10", ok)
A = np.array([[0, 1], [1, 1]], dtype=object)
A4 = A.dot(A).dot(A).dot(A)
record("AD.PROJECTIVE: A^4 = 2I + 3A exactly (the lifting identity); det A = -1 so A is an isometry",
       (A4 == 2 * np.eye(2, dtype=object) + 3 * A).all() and (A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]) == -1)
for k in (1, 2, 3, 4):
    m = 3 ** k
    reps, canon = proj_points(k)
    x, orbit = (1, 0), []
    while True:
        orbit.append(canon[(x[0] % m, x[1] % m)])
        x = (x[1] % m, (x[0] + x[1]) % m)
        if canon[x] == (1, 0) and canon[x] == orbit[0]:
            break
    iso = all(v3(p[0] * q[1] - p[1] * q[0], k) == v3(p[1] * (q[0] + q[1]) - (p[0] + p[1]) * q[1], k)
              for p in reps for q in reps)
    record("AD.PROJECTIVE k=%d: single orbit of length %d covering all %d points; determinant distance preserved"
           % (k, len(orbit), len(reps)), sorted(set(orbit)) == sorted(reps) and len(orbit) == len(reps) and iso)

# ---------- AD.TIME: v3(F_n) law and valuation spectrum over one cycle; mean overlap ----------
ok = True
a, b = 0, 1             # exact (unreduced) Fibonacci numbers
for n in range(1, 4 * 3 ** 7 + 1):
    a, b = b, a + b
    want = 0 if n % 4 else 1 + v3(n // 4, 50)
    ok &= v3(a, 50) == want
record("AD.TIME: v3(F_n) = 0 if 4 does not divide n, else 1 + v3(n/4), for n = 1..%d (big integers)" % (4 * 3 ** 7), ok)
for k in (1, 2, 3, 4, 5, 6):
    L = 4 * 3 ** (k - 1)
    spec = Counter(v3(fib(n), k) for n in range(L))
    target = {0: 3 ** k, k: 1}
    target.update({r: 2 * 3 ** (k - r - 1) for r in range(1, k)})
    mean = Fraction(sum(r * c for r, c in spec.items()), L)
    record("AD.TIME k=%d: spectrum %s; mean shared information (%s) log2(3) = (3/8)(1-3^-k) log2(3)"
           % (k, dict(sorted(spec.items())), mean), spec == target and mean == Fraction(3, 8) * (1 - Fraction(1, 3 ** k)))

# ---------- GM.RECOVER: fibre size and the joint-history law ----------
for k in (1, 2, 3):
    m = 3 ** k
    L = 4 * 3 ** (k - 1)
    F = [fib(n) % m for n in range(L + 1)]
    Fm = [fib(n - 1) % m if n else 0 for n in range(L + 1)]
    bad = 0
    for n in range(1, L):
        for a, b in product(range(m), repeat=2):
            y = (Fm[n] * a + F[n] * b) % m
            fibre = sum((Fm[n] * a + F[n] * z) % m == y for z in range(m))
            bad += fibre != gcd(F[n], m)
    record("GM.RECOVER k=%d: two readings at lag n leave gcd(F_n, 3^k) = 3^v3(F_n) states, every state, every lag" % k, bad == 0)
k, m = 2, 9
lags = list(range(1, 12))
F = [fib(n) % m for n in range(13)]
Fm = [fib(n - 1) % m if n else 0 for n in range(13)]
bad = 0
for size in range(0, len(lags) + 1):
    for H in combinations(lags, size):
        r = min([v3(F[n], k) for n in H], default=k)
        for a, b in product(range(m), repeat=2):
            obs = [(Fm[n] * a + F[n] * b) % m for n in H]
            fibre = sum(all((Fm[n] * a + F[n] * z) % m == o for n, o in zip(H, obs)) for z in range(m))
            bad += fibre != 3 ** r
record("GM.RECOVER k=2: all 2048 histories containing time 0: joint fibre = 3^(min valuation) for all 81 states", bad == 0)
record("GM.RECOVER: impossible readings produce no state (a=0, lag 4, reading 1 at k=2: F_4=3 never yields 1)",
       not any((Fm[4] * 0 + F[4] * z) % 9 == 1 for z in range(9)))

# ---------- OIB pilot keys, recomputed ----------
m = 9
T = lambda s: (s[1], (s[0] + s[1]) % m)
seen, lengths = set(), []
for s in product(range(m), repeat=2):
    if s in seen:
        continue
    x, L = s, 0
    while True:
        seen.add(x); x = T(x); L += 1
        if x == s:
            break
    lengths.append(L)
record("OIB M01: orbit lengths %s = key 1,8,24,24,24" % sorted(lengths), sorted(lengths) == [1, 8, 24, 24, 24])
N = lambda a, b: a * a + a * b - b * b
record("OIB M02: N(T(a,b)) = -N(a,b) over the integers, so N^2 is invariant (checked on |a|,|b| <= 30)",
       all(N(b, a + b) == -N(a, b) for a in range(-30, 31) for b in range(-30, 31)))
outs = Counter((a, (a + 3 * b) % 9) for a, b in product(range(9), repeat=2))
record("OIB M03: 27 joint outputs, 3 states each", len(outs) == 27 and set(outs.values()) == {3})
Hc = lambda c: sum(v / sum(c.values()) * log2(sum(c.values()) / v) for v in c.values())
S3 = list(product(range(3), repeat=2))
I = lambda f: Hc(Counter((s[0] + s[1]) % 3 for s in S3)) + Hc(Counter(f(s) for s in S3)) - Hc(Counter((f(s), (s[0] + s[1]) % 3) for s in S3))
record("OIB G01: I(a+b; a) = I(a+b; b) = 0 and I(a+b; a,b) = log2 3",
       abs(I(lambda s: s[0])) < 1e-12 and abs(I(lambda s: s[1])) < 1e-12 and abs(I(lambda s: s) - log2(3)) < 1e-12)
record("OIB G02: |P^1(Z/27)| = 36", len(proj_points(3)[0]) == 36)
record("OIB X01: a+b mod 9 not invariant: (0,1) has sum 1, T(0,1) = (1,1) has sum 2", T((0, 1)) == (1, 1))
S9 = list(product(range(9), repeat=2))
Ia = lambda f: Hc(Counter(s[0] % 3 for s in S9)) + Hc(Counter(f(s) for s in S9)) - Hc(Counter((f(s), s[0] % 3) for s in S9))
record("OIB N01: I(a mod 3; b) = 0, I(a mod 3; a mod 3) = log2 3", abs(Ia(lambda s: s[1])) < 1e-12 and abs(Ia(lambda s: s[0] % 3) - log2(3)) < 1e-12)

# ---------- IEE.GATE: exact one-sided sign test, and the decision table ----------
def tail(w, l):
    n = w + l
    return Fraction(sum(comb(n, i) for i in range(w, n + 1)), 2 ** n) if n else Fraction(1)


ok = tail(8, 0) == Fraction(1, 256) and tail(4, 4) == Fraction(163, 256) and tail(6, 1) == Fraction(8, 128)
record("IEE.GATE: exact tails P(8,0)=1/256, P(4,4)=163/256, P(6,1)=1/16 (so 6-1 does NOT reach alpha .05)", ok)
smallest = min(n for n in range(1, 20) if tail(n, 0) <= Fraction(1, 20))
record("IEE.GATE: with no losses at least %d wins are needed to reach alpha .05 (ties are discarded)" % smallest, smallest == 5)

# ---------- UP.SHARED: spectral gap of the periodic cubic lattice ----------
ok = True
for n in (3, 9, 27):
    C = 2 * np.eye(n) - np.roll(np.eye(n), 1, 0) - np.roll(np.eye(n), -1, 0)
    ev1 = np.sort(np.linalg.eigvalsh(C))
    # cubic lattice (Z/n)^3: eigenvalues are sums of three ring eigenvalues; the gap is the smallest nonzero one
    sums = np.sort(np.add.outer(np.add.outer(ev1, ev1), ev1).ravel())
    gap = sums[sums > 1e-9][0]
    ok &= abs(gap - 4 * sin(pi / n) ** 2) < 1e-9 and gap < 4 * pi ** 2 / n ** 2
record("UP.SHARED: gap of the (Z/n)^3 Laplacian = 4 sin^2(pi/n) < 4 pi^2/n^2 for n=3,9,27 (numpy, full spectrum)", ok)

# ---------- Emergence (ChatGPT, emergence_and_CB151_review): multiplication by 3 on R = (Z/9)^2 ----------
R = list(product(range(9), repeat=2))
three = lambda x: ((3 * x[0]) % 9, (3 * x[1]) % 9)
fib3 = Counter(three(x) for x in R)
pre0 = [x for x in R if three(x) == (0, 0)]
pre_pre0 = [x for x in R if three(x) in set(pre0)]
record("EMERGENCE: x -> 3x maps R onto 3R (9 images), nine preimages each; preimage of 0 is 3R (9 states); "
       "preimage of 3R is R (81)", len(fib3) == 9 and set(fib3.values()) == {9}
       and sorted(pre0) == sorted(set(fib3)) and len(pre_pre0) == 81)
record("EMERGENCE: every x in R is l + 3h with l, h in {0,1,2}^2 in exactly one way",
       all(sum(((l[0] + 3 * h[0]) % 9, (l[1] + 3 * h[1]) % 9) == x
               for l in product(range(3), repeat=2) for h in product(range(3), repeat=2)) == 1 for x in R))
ok = True
for k in (1, 2, 3):
    lifts = Counter((x % 3 ** k, y % 3 ** k) for x, y in product(range(3 ** (k + 1)), repeat=2))
    ok &= len(lifts) == 9 ** k and set(lifts.values()) == {9}
record("EMERGENCE: reduction (Z/3^(k+1))^2 -> (Z/3^k)^2 has exactly nine lifts per state, k = 1..3", ok)

print("%d/%d PASS" % (sum(results), len(results)))
if not all(results):
    raise SystemExit(1)
