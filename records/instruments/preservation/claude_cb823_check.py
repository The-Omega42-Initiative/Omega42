#!/usr/bin/env python3
"""CB-823 -- Claude's recomputation of the mathematical anchors in ChatGPT's
philosophy synthesis (1d5f5ecc) and in the two essays of PR #95 (215dd620).

Pure Python, standard library only. Exhaustive where the space is finite.
Each check prints its result; the script exits 1 if any check fails.

Anchors checked (numbering follows the CB-823 record):
 A1  W_2 = (Z/9)^2 under A(a,b) = (b, a+b): three 24-cycles, one 8-cycle, one fixed point.
 A2  N(a,b) = a^2 + ab - b^2 changes sign under A, so N^2 is invariant (k = 1..4, exhaustive).
 A3  observation rows e1^T A^i, e1^T A^j: det = (-1)^i F_(j-i) (0 <= i < j <= 80), and
     F_n is a unit mod 3 iff n is not 0 mod 4.
 A4  recovery on the 24-cycle (k = 2): a set of known phases determines the state iff it meets
     two classes mod 4 (all pairs, all full classes, exhaustive over 81 states); hence any 17
     erasures are recoverable and 18 is sharp. L = 8 mask census 243 of 256 (all 256 masks).
 A5  success probability with independent availability p: closed form
     1 - 4(1-p)^(3L/4) + 3(1-p)^L against exact enumeration of the failing survivor sets
     (L = 8: all 256 masks; L = 24: the 253 failing sets), and the value at L = 24, p = 1/4 (98.05%; ChatGPT's 97.95% DIFFERS).
 A6  lifts: the fibre of W_k -> W_m has 9^(k-m) points; no nonzero x in W_m has a lift of the
     same period (k <= 3, all m < k, exhaustive), so no deterministic equivariant section.
 A7  12.83%: (fixed - discounted) / fixed on the deposited totals of 2ff14010 (arithmetic only;
     the totals were replayed in CB-821).
 A8  commutant dimension = number of pair orbits of the diagonal action = sum over cycle pairs
     of gcd(l, m), against (5*27^k + 8)/13 (k = 1..4 from the cycle census; k = 1 also by direct
     enumeration of pair orbits).
"""
from fractions import Fraction
from itertools import combinations
from math import gcd
import sys

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" -- " + detail) if detail else ""))
    if not ok:
        FAIL.append(name)


def A(s, q):
    a, b = s
    return (b, (a + b) % q)


def cycles(q):
    seen, out = set(), []
    for a in range(q):
        for b in range(q):
            s = (a, b)
            if s in seen:
                continue
            c, t = [], s
            while t not in seen:
                seen.add(t)
                c.append(t)
                t = A(t, q)
            out.append(c)
    return out


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# A1
lens = sorted(len(c) for c in cycles(9))
check("A1 W_2 cycle structure", lens == [1, 8, 24, 24, 24], str(lens))

# A2
ok = True
for k in range(1, 5):
    q = 3 ** k
    for a in range(q):
        for b in range(q):
            N = (a * a + a * b - b * b) % q
            a2, b2 = A((a, b), q)
            N2 = (a2 * a2 + a2 * b2 - b2 * b2) % q
            if (N2 + N) % q != 0 or (N2 * N2 - N * N) % q != 0:
                ok = False
check("A2 N(Ax) = -N(x) and N^2 invariant, k = 1..4", ok)

# A3  A^i = [[F_(i-1), F_i], [F_i, F_(i+1)]]; first row (F_(i-1), F_i)
ok = True
for i in range(1, 81):
    for j in range(i + 1, 81):
        det = fib(i - 1) * fib(j) - fib(i) * fib(j - 1)
        if det != (-1) ** i * fib(j - i):
            ok = False
check("A3a det of rows i, j = (-1)^i F_(j-i), 1 <= i < j <= 80", ok)
ok = all((fib(n) % 3 != 0) == (n % 4 != 0) for n in range(0, 400))
check("A3b F_n unit mod 3 iff n not 0 mod 4, n < 400", ok)


def readings(s, q, L):
    out, t = [], s
    for _ in range(L):
        out.append(t[0])
        t = A(t, q)
    return out


def determines(S, q, L):
    seen = set()
    for a in range(q):
        for b in range(q):
            r = readings((a, b), q, L)
            key = tuple(r[i] for i in S)
            if key in seen:
                return False
            seen.add(key)
    return True


# A4  L = 24, q = 9
q, L = 9, 24
pairs_ok = all(determines((i, j), q, L) == ((j - i) % 4 != 0) for i, j in combinations(range(L), 2))
check("A4a pair {i, j} determines the state iff j - i not 0 mod 4 (all 276 pairs, 81 states)", pairs_ok)
classes = [tuple(range(c, L, 4)) for c in range(4)]
full_class_fails = all(not determines(C, q, L) for C in classes)
check("A4b a full phase class (6 phases) does not determine the state (4 classes)", full_class_fails)
# Monotonicity gives: S determines iff S meets two classes. 7 survivors meet two classes.
check("A4c 17 erasures always recoverable (7 survivors > class size 6); 18 sharp", L - L // 4 - 1 == 17 and full_class_fails)
# L = 8 census over all masks, direct determination test
q8, L8 = 3, 8
ok_masks = sum(1 for m in range(256) if determines([i for i in range(L8) if m >> i & 1], q8, L8))
check("A4d L = 8 survivor masks that determine the state", ok_masks == 243, f"{ok_masks} of 256")


def closed(p, L):
    return 1 - 4 * (1 - p) ** (3 * L // 4) + 3 * (1 - p) ** L


def enumerated(p, L):
    fail_sets = set()
    for c in range(4):
        C = list(range(c, L, 4))
        for r in range(len(C) + 1):
            for sub in combinations(C, r):
                fail_sets.add(sub)
    pf = sum(p ** len(S) * (1 - p) ** (L - len(S)) for S in fail_sets)
    return 1 - pf, len(fail_sets)


p = Fraction(1, 4)
# L = 8: every mask, with the direct determination test
pf8 = sum(p ** bin(m).count("1") * (1 - p) ** (8 - bin(m).count("1"))
          for m in range(256) if not determines([i for i in range(8) if m >> i & 1], 3, 8))
check("A5a L = 8: closed form equals full mask enumeration (p = 1/4)", 1 - pf8 == closed(p, 8), str(float(1 - pf8)))
s24, n24 = enumerated(p, 24)
check("A5b L = 24: closed form equals enumeration of failing sets (p = 1/4)", s24 == closed(p, 24), f"{n24} failing sets")
val = float(closed(p, 24))
check("A5c L = 24, p = 1/4 success value is 98.05% (exact enumeration)", f"{100 * val:.2f}" == "98.05", f"{100 * val:.4f}%")
# ChatGPT 1d5f5ecc states the same expression as "about 97.95%, not 97.78%": both decimals differ.
check("A5d the stated 97.95% does not equal the expression's value (recorded DIFFERS)", f"{100 * val:.2f}" not in ("97.95", "97.78"),
      f"1 - 4(3/4)^18 alone = {100 * float(1 - 4 * Fraction(3, 4) ** 18):.4f}%")

# A6
ok = True
for k in (2, 3):
    qk = 3 ** k
    for m in range(1, k):
        qm = 3 ** m

        def period(s, qq):
            t, n = A(s, qq), 1
            while t != s:
                t, n = A(t, qq), n + 1
            return n
        fibre = qk * qk // (qm * qm)
        if fibre != 9 ** (k - m):
            ok = False
        lifts = {}
        for a in range(qk):
            for b in range(qk):
                lifts.setdefault((a % qm, b % qm), []).append((a, b))
        for x, ls in lifts.items():
            if len(ls) != fibre:
                ok = False
            if x == (0, 0):
                continue
            px = period(x, qm)
            if any(period(y, qk) == px for y in ls):
                ok = False
check("A6 fibre 9^(k-m); no nonzero orbit has a same-period lift (k <= 3)", ok)

# A7
fixed, disc = 599208, 522332
sav = (fixed - disc) / fixed
check("A7 savings of discounted over fixed", f"{100 * sav:.2f}" == "12.83", f"{100 * sav:.4f}%")

# A8
ok = True
for k in range(1, 5):
    ls = [len(c) for c in cycles(3 ** k)]
    D = sum(gcd(a, b) for a in ls for b in ls)
    if D * 13 != 5 * 27 ** k + 8:
        ok = False
check("A8a sum of gcd over cycle pairs = (5*27^k+8)/13, k = 1..4", ok)
# k = 1 direct pair-orbit count
seen, orbits = set(), 0
for a in range(3):
    for b in range(3):
        for c in range(3):
            for d in range(3):
                pr = ((a, b), (c, d))
                if pr in seen:
                    continue
                orbits += 1
                t = pr
                while t not in seen:
                    seen.add(t)
                    t = (A(t[0], 3), A(t[1], 3))
check("A8b k = 1 diagonal pair orbits = 11", orbits == 11, str(orbits))

print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
