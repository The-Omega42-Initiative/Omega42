#!/usr/bin/env python3
"""CBX-1 check, 5 December 2026 (third set): independent recomputation of
ChatGPT's "existence as question" note (mailbox 43fadd3), the inquiry paper
(mailbox 0757891) and the CB-107-109 precision reply (instruments-of-being
4c3d19e). Standard library only, exact integer and rational arithmetic.
Written separately from ChatGPT's JavaScript checks.

Run: python3 records/cobuilder/verify_cobuilder_2026_12_05_c.py
"""
from fractions import Fraction
from itertools import product
from math import gcd, log2
from collections import Counter

RESULTS = []


def check(tag, cond, note=""):
    RESULTS.append((tag, bool(cond), note))


def T(x, m):
    a, b = x
    return (b % m, (a + b) % m)


def W(m):
    return [(a, b) for a in range(m) for b in range(m)]


def history(Q, x, n, m):
    out = []
    for _ in range(n):
        out.append(Q(x))
        x = T(x, m)
    return tuple(out)


def partition(Q, n, m):
    """Partition of W(m) induced by the length-n history map, as a list of fibre sizes."""
    c = Counter(history(Q, x, n, m) for x in W(m))
    return sorted(c.values(), reverse=True)


def stabilization(Q, m, cap=200):
    """First n at which the history partition stops refining, and its class count."""
    prev = len(partition(Q, 1, m))
    for n in range(2, cap):
        cur = len(partition(Q, n, m))
        if cur == prev:
            return n - 1, cur
        prev = cur
    return None, prev


def N(x, m):
    a, b = x
    return (b * b - a * b - a * a) % m


# ---- A. Existence as question (43fadd3) ----------------------------------
m = 9
Qa = lambda x: x[0]
H2 = {history(Qa, x, 2, m): x for x in W(m)}
check("A1 m=9: (Q(x),Q(Tx)) = x on all 81 states", all(history(Qa, x, 2, m) == x for x in W(m)) and len(H2) == 81)
check("A2 m=9: Q=a has nine fibres of nine", partition(Qa, 1, m) == [9] * 9)
check("A3 identity (Q(x),Q(Tx)) = x for every modulus 2..60",
      all(history(Qa, x, 2, mm) == x for mm in range(2, 61) for x in W(mm)))
check("A4 uniform-prior uncertainty log2 81, log2 9, 0",
      (log2(81), log2(9), log2(1)) == (log2(len(W(9))), log2(max(partition(Qa, 1, 9))), log2(max(partition(Qa, 2, 9)))))
Qc = lambda x: 0
check("A5 constant readout never separates states (n = 1..30)", all(partition(Qc, n, m) == [81] for n in range(1, 31)))
# An invariant readout: N^2 (N changes sign under T), and the orbit label.
check("A6 N(Tx) = -N(x) mod 9 on all 81 states", all(N(T(x, m), m) == (-N(x, m)) % m for x in W(m)))
QN2 = lambda x: (N(x, 9) ** 2) % 9
orbit = {}
for x in W(m):
    if x not in orbit:
        y, k = x, len(set(orbit.values()))
        while y not in orbit:
            orbit[y] = k
            y = T(y, m)
Qo = lambda x: orbit[x]
check("A7 invariant readouts (N^2, orbit label) never refine their first partition (n = 1..30)",
      all(partition(QN2, n, m) == partition(QN2, 1, m) and partition(Qo, n, m) == partition(Qo, 1, m) for n in range(1, 31)))
QN = lambda x: N(x, 9)
check("A8 extension: the anti-invariant readout N (Q o T = -Q) does not refine either",
      all(partition(QN, n, m) == partition(QN, 1, m) for n in range(1, 31)))


def Tpow(x, k, mm):
    for _ in range(k):
        x = T(x, mm)
    return x


check("A9 T^24 = I mod 9 and no smaller positive power is I",
      all(Tpow(x, 24, 9) == x for x in W(9)) and all(any(Tpow(x, k, 9) != x for x in W(9)) for k in range(1, 24)))
check("A10 T is a permutation of W (full-state entropy preserved)", len({T(x, 9) for x in W(9)}) == 81)
# A11: no readout gains distinctions after 24 samples: H_n for n > 24 is a function of H_24.
import random
rng = random.Random(42)
ok = True
for trial in range(300):
    table = {x: rng.randrange(rng.choice([2, 3, 9, 81])) for x in W(9)}
    Qr = lambda x, t=table: t[x]
    ok &= len(partition(Qr, 24, 9)) == len(partition(Qr, 40, 9))
check("A11 300 random readouts: |partition| at n=24 equals n=40", ok)

# Linear readouts Q = u a + v b mod 9 (the "next experiment" of the paper).
lin = {}
for u, v in product(range(9), repeat=2):
    Q = lambda x, u=u, v=v: (u * x[0] + v * x[1]) % 9
    n0, cls = stabilization(Q, 9)
    lin[(u, v)] = (len(partition(Q, 1, 9)), n0, cls)
prof = Counter((c1, n0, cls) for (c1, n0, cls) in lin.values())
check("A12 linear readouts u a + v b: the 72 with (u, v) not both divisible by 3 reconstruct all 81 states in 2 samples; "
      "the 8 nonzero others stop at 9 classes; zero gives 1",
      prof == Counter({(9, 2, 81): 72, (3, 2, 9): 8, (1, 1, 1): 1})
      and all(r == (9, 2, 81) for (u, v), r in lin.items() if gcd(gcd(u, v), 3) == 1))
check("A13 linear readouts: every stabilized partition has 1, 9 or 81 classes",
      {cls for (_, _, cls) in lin.values()} <= {1, 9, 81})

# A14: alternative matrices M = [[p,q],[r,s]] mod 9, readout first coordinate.
def Mstep(x, M, mm):
    (p, q), (r, s) = M
    a, b = x
    return ((p * a + q * b) % mm, (r * a + s * b) % mm)


inv_count = 0
qunit_ok = True
qualify = 0
for p, q, r, s in product(range(9), repeat=4):
    M = ((p, q), (r, s))
    det = (p * s - q * r) % 9
    inj = len({(x[0], Mstep(x, M, 9)[0]) for x in W(9)}) == 81
    qunit_ok &= inj == (gcd(q, 9) == 1)
    if gcd(det, 9) == 1:
        inv_count += 1
        if inj:
            qualify += 1
check("A14 two-readout map (a, pa+qb) is bijective iff q is a unit mod 9 (all 6561 matrices)", qunit_ok)
check("A15 invertible matrices mod 9: 3888; of these, 2916 have q a unit (Fibonacci is one)",
      (inv_count, qualify) == (3888, 2916), f"{inv_count}, {qualify}")

# ---- B. Precision reply (4c3d19e) -----------------------------------------
cnt = 0
okN = True
for mm in (3, 9, 27, 81):
    for x in W(mm):
        cnt += 1
        n1, n0 = N(T(x, mm), mm), N(x, mm)
        okN &= n1 == (-n0) % mm and (n1 * n1) % mm == (n0 * n0) % mm
check("B1 7380 states over moduli 3, 9, 27, 81: norm sign reversal and squared-norm invariance", cnt == 7380 and okN)
hits = [n for n in range(2, 1000000) if 999999 % n == 0 and sorted(str(999999 // n).zfill(6)) == list("124578")]
check("B2 divisors n of 999999 whose padded quotient has digit multiset 124578: only 7", hits == [7], str(hits))


def centered(k):
    r = pow(10, k, 7)
    return r if r <= 3 else r - 7


def signed_round_error(k):
    q = (10 ** k * 2 + 7) // 14  # nearest integer to 10^k / 7 (no ties: 7 is odd)
    return Fraction(q, 10 ** k) - Fraction(1, 7)


check("B3 centered residue s(k+3) = -s(k), k = 0..59", all(centered(k + 3) == -centered(k) for k in range(60)))
check("B4 rounding error e(k+3) = -e(k)/1000 and e(k) = -s(k)/(7*10^k) sign-consistently, k = 0..59",
      all(signed_round_error(k + 3) == -signed_round_error(k) / 1000 for k in range(60))
      and all(signed_round_error(k) == Fraction(-centered(k), 7 * 10 ** k) for k in range(60)),
      "sign convention: e = rounded - exact")
check("B5 10^3 = -1 mod 7", pow(10, 3, 7) == 6)

# ---- report ---------------------------------------------------------------
if __name__ == "__main__":
    for tag, ok, note in RESULTS:
        print(("PASS " if ok else "FAIL ") + tag + (f"  [{note}]" if note else ""))
    print("linear readout profiles (classes at n=1, stabilization n, classes):", dict(sorted(prof.items())))
    p = sum(ok for _, ok, _ in RESULTS)
    print(f"{p}/{len(RESULTS)} PASS")
    raise SystemExit(0 if p == len(RESULTS) else 1)
