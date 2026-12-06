"""Claude's independent checks of ChatGPT's 5 December submissions (second tranche).

Items: quadratic pullback (ΩML structural), fraction/decimal recovery, fractional precision
residual, reversible aperture COR-11. Exact integer/rational arithmetic only.
Run: python3 -I verify_cobuilder_2026_12_05_b.py
"""
from fractions import Fraction
from itertools import product
from math import ceil, log2

results = []


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


# ---------- Q: quadratic pullback ----------
def pullback(q, M):
    u, v, w = q
    (a, b), (c, d) = M
    return (u*a*a + v*a*c + w*c*c, 2*u*a*b + v*(a*d + b*c) + 2*w*c*d, u*b*b + v*b*d + w*d*d)


def qeval(q, x, y):
    u, v, w = q
    return u*x*x + v*x*y + w*y*y


def classify(q, M, m):
    P = [c % m for c in pullback(q, M)]
    inv = P == [c % m for c in q]
    anti = P == [(-c) % m for c in q]
    return "BOTH" if inv and anti else "INVARIANT" if inv else "ANTI_INVARIANT" if anti else "NEITHER"


A = ((0, 1), (1, 1))
record("Q1 pullback formula equals q(Mx) for all integer forms/matrices in a box",
       all(qeval(pullback(q, M), x, y) == qeval(q, M[0][0]*x + M[0][1]*y, M[1][0]*x + M[1][1]*y)
           for q in product(range(-2, 3), repeat=3)
           for M in [((0, 1), (1, 1)), ((2, -1), (3, 1)), ((1, 2), (0, -1))]
           for x in range(-3, 4) for y in range(-3, 4)))
record("Q2 q=(1,1,-1), A: P = (-1,-1,1)", pullback((1, 1, -1), A) == (-1, -1, 1))
A2 = ((1, 1), (1, 2))
record("Q3 A^2 pulls q back to q", pullback((1, 1, -1), A2) == (1, 1, -1))
record("Q4 classes: mod 2 BOTH, mod 9 ANTI_INVARIANT, (1,0,0) mod 9 NEITHER",
       classify((1, 1, -1), A, 2) == "BOTH" and classify((1, 1, -1), A, 9) == "ANTI_INVARIANT"
       and classify((1, 0, 0), A, 9) == "NEITHER")
# Coefficient vs function: a binary quadratic form over Z/m is the zero function iff all
# coefficients are 0 (evaluate at (1,0), (0,1), (1,1)). So coefficient equality == function equality.
ok = True
for m in range(2, 13):
    for q in product(range(m), repeat=3):
        zero_fn = all(qeval(q, x, y) % m == 0 for x in range(m) for y in range(m))
        if zero_fn != (q == (0, 0, 0)):
            ok = False
record("Q5 over Z/m (m=2..12, exhaustive) form-as-function is zero iff coefficients are zero", ok)

# ---------- F: fraction / decimal recovery ----------
hits = [n for n in range(2, 1000000) if 999999 % n == 0 and sorted(str(999999 // n).zfill(6)) == list("124578")]
record("F1 divisors n of 999999 with 1/n repetend digit set {1,2,4,5,7,8}: only n=7", hits == [7])
record("F2 1/7 repetend 142857; 6/7 = 857142", str(10**6 // 7) == "142857" and str(6 * 10**6 // 7) == "857142")
rows = []
r = 1
for _ in range(6):
    rows.append([r, 10*r // 7, 10*r % 7])
    r = 10*r % 7
record("F3 long-division rows match", rows == [[1, 1, 3], [3, 4, 2], [2, 2, 6], [6, 8, 4], [4, 5, 5], [5, 7, 1]])
record("F4 scope counterexamples: 1/99 period 2 '01'; 1/14 = 0.0(714285)",
       10**2 // 99 == 1 and Fraction(1, 14) == Fraction(714285, 999999 * 10))
mults = [m for m in range(1, 7) if sorted(str(m * 10**6 // 7)) == list("124578")]
record("F5 note: every m/7 (m=1..6) has the same digit set, so the uniqueness is about denominators of 1/n only",
       mults == [1, 2, 3, 4, 5, 6])

# ---------- P: precision residual ----------
def rounded(k):  # 1/7 rounded half-up to k places, as integer numerator over 10^k
    return (2 * 10**k + 7) // 14


rk = [pow(10, k, 7) for k in range(6)]
record("P1 truncation residual r_k cycles 1,3,2,6,4,5", rk == [1, 3, 2, 6, 4, 5])
signed = [7 * 10**k * (Fraction(1, 7) - Fraction(rounded(k), 10**k)) for k in range(6)]
record("P2 rounding residual cycles 1,3,2,-1,-3,-2", signed == [1, 3, 2, -1, -3, -2])
err = lambda k: Fraction(1, 7) - Fraction(rounded(k), 10**k)
record("P3 e(k+3) = -e(k)/1000 and e(k+6) = e(k)/10^6 for k=0..40",
       all(err(k + 3) == -err(k) / 1000 and err(k + 6) == err(k) / 10**6 for k in range(41)))
crown = [k for k in range(1, 61)
         if set(str(rounded(k)).zfill(k)) & set("369") and not set(str(10**k // 7).zfill(k)) & set("369")]
record("P4 rounding introduces a 3/6/9 digit exactly when k = 3,4,5 mod 6 (k=1..60)",
       crown == [k for k in range(1, 61) if k % 6 in (3, 4, 5)])
record("P5 listed values 0.1, 0.14, 0.143, 0.1429, 0.14286, 0.142857",
       [rounded(k) for k in range(1, 7)] == [1, 14, 143, 1429, 14286, 142857])

# ---------- R: reversible aperture COR-11 ----------
def first_injective_length(k):
    m = 3**k
    q = m // 3
    codes, vals, L = [0]*m, list(range(m)), 0
    while True:
        codes = [3*c + v // q for c, v in zip(codes, vals)]
        vals = [2*v % m for v in vals]
        L += 1
        if len(set(codes)) == m:
            return L


lengths = [first_injective_length(k) for k in range(1, 11)]
bound = [1 + ceil(log2(3**(k - 1))) if k > 1 else 1 for k in range(1, 11)]
record("R1 first injective itinerary lengths k=1..10 are 1,3,5,6,8,9,11,13,14,16",
       lengths == [1, 3, 5, 6, 8, 9, 11, 13, 14, 16])
record("R2 they equal the bound 1+ceil(log2 q)", lengths == bound)
record("R3 doubling is a permutation of Z/3^k for k=1..10",
       all(len({2*v % 3**k for v in range(3**k)}) == 3**k for k in range(1, 11)))
record("R4 paired count at k=7: 2L=22 readings vs counting lower bound 14",
       2 * lengths[6] == 22 and ceil(log2(3**14) / log2(3)) == 14)

print(f"TOTAL {sum(results)}/{len(results)} PASS")
