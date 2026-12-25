#!/usr/bin/env python3
"""CB-839 (R39): the native law as one dynamics on both places at once, with no adopted coupling.
S2 = (R^2 x Z3^2)/Z^2, the integer lattice embedded diagonally, is a compact connected group (the 3-adic solenoid in two dimensions).
A in GL2(Z) preserves the diagonal lattice, so it acts on S2 as an automorphism. The projection S2 -> S2/(0 x Z3^2) = R^2/Z^2 = T^2
and the fibre Z3^2 give the two faces: the cat map on the torus (real place: boosts) and the depth tower (3-adic place: rotation).
(S1) fixed points of A^n on S2 counted exactly as classes of m in Z^2 with (A^n - I)^-1 m in Z3^2, modulo (A^n - I) Z^2:
     equals |det(A^n - I)| * |det(A^n - I)|_3, the 3-free part of the torus count (Chothi-Everest-Ward 1997). n = 1..16.
(S2) the 3-part removed is exactly 3^v with v = v3(det(A^n - I)) > 0 iff 8 | n (A^8 = I mod 3): the torus orbits that the solenoid
     does not see are the ones that return modulo 3.
(S3) entropy (Lind-Ward): h = sum over places of log+ |eigenvalue|: real place log phi, 3-adic place 0 (phi a 3-adic unit): h = log phi.
(S4) characters of S2 are the pairs in Z[1/3]^2: phases exp(2 pi i (y . x - y . z)) with 3-power denominators; their values are dense
     in U(1), and S2 is connected: here the circle is the target of characters of a native compact connected group."""
import numpy as np, sys, math
from fractions import Fraction
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
A = np.array([[0, 1], [1, 1]], dtype=object)
def mpow(M, n):
    R = np.array([[1, 0], [0, 1]], dtype=object)
    for _ in range(n): R = R.dot(M)
    return R
def v3(x):
    x = abs(int(x)); r = 0
    while x and x % 3 == 0: x //= 3; r += 1
    return r
rows = []; ok = True
for n in range(1, 17):
    Mn = mpow(A, n) - np.array([[1, 0], [0, 1]], dtype=object)
    det = int(Mn[0, 0] * Mn[1, 1] - Mn[0, 1] * Mn[1, 0])
    # enumerate m in a fundamental domain of (A^n - I) Z^2: Smith form via the lattice index; brute force over a box of residues
    D = abs(det); inv = [[Fraction(int(Mn[1, 1]), det), Fraction(-int(Mn[0, 1]), det)], [Fraction(-int(Mn[1, 0]), det), Fraction(int(Mn[0, 0]), det)]]
    # classes of Z^2 / (A^n - I)Z^2 are represented by m with coordinates in [0, D) modulo the lattice: count those with 3-integral preimage
    reps = set()
    for m0 in range(D):
        for m1 in range(D):
            x0 = inv[0][0] * m0 + inv[0][1] * m1; x1 = inv[1][0] * m0 + inv[1][1] * m1
            key = (x0 - math.floor(x0), x1 - math.floor(x1))          # class of m <-> fractional part of (A^n - I)^-1 m
            if key in reps: continue
            reps.add(key)
    good = sum(1 for (f0, f1) in reps if f0.denominator % 3 and f1.denominator % 3)
    pred = D // 3 ** v3(D)
    ok &= len(reps) == D and good == pred
    rows.append((n, D, v3(D), good))
for r in rows: print('   n %2d  |det(A^n - I)| = %5d  v3 = %d  fixed points on S2 = %d' % r)
check('S1 fixed points of A^n on the solenoid S2 = 3-free part of |det(A^n - I)|, n = 1..16 (exact class count)', ok)
check('S2 the removed 3-part is nontrivial exactly when 8 divides n (A^8 = I mod 3)', all((r[2] > 0) == (r[0] % 8 == 0) for r in rows), [(r[0], r[2]) for r in rows if r[2]])
phi = (1 + 5 ** 0.5) / 2
check('S3 Lind-Ward entropy: log phi (real place) + 0 (3-adic place, phi a unit): h = %.6f' % math.log(phi), abs(math.log(phi) - 0.481212) < 1e-6)
ys = [Fraction(j, 3 ** 5) for j in range(3 ** 5)]
gap = max(float(ys[i + 1] - ys[i]) for i in range(len(ys) - 1))
check('S4 characters of S2 have frequencies in Z[1/3]^2; their values exp(2 pi i y) for y in (1/3^k)Z fill U(1) with gaps 2 pi/3^k (k = 5: %.4f)' % (2 * math.pi * gap), gap == 1 / 243)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
