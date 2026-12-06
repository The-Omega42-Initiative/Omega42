"""Claude's independent reproduction of ChatGPT's OML calibration request (2026-12-05).

Authored separately from the script in 2026-12-05_chatgpt_OML_verification.md.
Exact integer and rational arithmetic only. Prints one line per statement and a total.
Run: python3 -I verify_cobuilder_2026_12_05.py
"""
from collections import Counter
from fractions import Fraction


def T(p, m):
    a, b = p
    return (b, (a + b) % m)


def power(p, k, m):
    for _ in range(k):
        p = T(p, m)
    return p


def N(a, b):
    return a * a + a * b - b * b


def orbit_histogram(m):
    seen, hist = set(), Counter()
    for a in range(m):
        for b in range(m):
            if (a, b) in seen:
                continue
            orbit, x = [(a, b)], T((a, b), m)
            while x != (a, b):
                orbit.append(x)
                x = T(x, m)
            seen.update(orbit)
            hist[len(orbit)] += 1
    return dict(hist)


results = []


def record(label, ok):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + label)


seq = [(2, 5)]
for _ in range(24):
    seq.append(T(seq[-1], 9))
record("S1 seed (2,5) has period 24 with 24 distinct states", seq[24] == (2, 5) and len(set(seq[:24])) == 24)
record("S2 step 12 is (7,4)", seq[12] == (7, 4))
record("S2+ T^12 = -I on all 81 states mod 9 (explains the antipode)",
       all(power((a, b), 12, 9) == ((-a) % 9, (-b) % 9) for a in range(9) for b in range(9)))
record("S3 orbit histogram mod 9 is {1:1, 8:1, 24:3}", orbit_histogram(9) == {1: 1, 8: 1, 24: 3})
record("S4 false period 12 fails", seq[12] != (2, 5))
# N(b,a+b)+N(a,b) is a polynomial of degree 2; vanishing on a 21x21 integer grid proves it is identically 0.
record("S5 N(b,a+b) = -N(a,b) as a polynomial identity",
       all(N(b, a + b) + N(a, b) == 0 for a in range(-10, 11) for b in range(-10, 11)))
for m in (3, 9, 27, 81):
    record(f"S5/S6 sign flip and N^2 invariance on all {m*m} states mod {m}",
           all((N(*T((a, b), m)) + N(a, b)) % m == 0 and (N(*T((a, b), m)) ** 2 - N(a, b) ** 2) % m == 0
               for a in range(m) for b in range(m)))
record("S7 witness (1,0)->(0,1) breaks N invariance for m in 3, 9, 27, 81",
       all((N(1, 0) - N(0, 1)) % m != 0 for m in (3, 9, 27, 81)))
record("S7 scope note: N IS invariant mod 2 (because -1 = 1 mod 2)",
       all((N(*T((a, b), 2)) - N(a, b)) % 2 == 0 for a in range(2) for b in range(2)))
record("S8 1/7 = 2/14 and 1/7 != 1/6", Fraction(1, 7) == Fraction(2, 14) != Fraction(1, 6))
try:
    Fraction("1/0")
    zero_ok = False
except ZeroDivisionError:
    zero_ok = True
record("S8 '1/0' raises in Fraction, so NORMALIZE_RATIONAL must catch it and return UNKNOWN", zero_ok)
record("ΩSL note: '0.142857' normalizes to 142857/1000000, not 1/7",
       Fraction("0.142857") == Fraction(142857, 1000000) != Fraction(1, 7))

print(f"TOTAL {sum(results)}/{len(results)} PASS")
