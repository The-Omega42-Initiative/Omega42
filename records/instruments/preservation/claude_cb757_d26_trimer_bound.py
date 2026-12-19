#!/usr/bin/env python3
"""CB-757, D26 (taken in CB-755): a rigorous variational upper bound for the ABB trimer in the folded infinite-period
geometry, below the limiting K-K threshold 4 - sqrt(16 + g^2) at g = 4.

The model (ChatGPT's antipodal_trimer_spectrum.py, total momentum 0): particle A has dispersion a_j = k_j (j even), 2 (j odd),
particles B have k_j = 4 sin^2(pi j / L). In real space these are the operators
    A: (1/2) K(T) + (1/2) K(PT),   B: K(T),   K(U) = 2I - U - U^-1,  P = T^(L/2),
so every matrix element is rational. In relative coordinates (x, y) = (B2 - A, B3 - A) on Z_L x Z_L, M = L/2:
    (Hf)(x,y) = 6 f - 1/2 [f(x-1,y-1) + f(x+1,y+1)] - 1/2 [f(x-1-M,y-1-M) + f(x+1+M,y+1+M)]
                    - f(x+1,y) - f(x-1,y) - f(x,y+1) - f(x,y-1) + g V(x,y) f,
    V = D(x) + D(y) + D(x - y),  D(0) = 1, D(M) = -1, else 0.
V = -1 at three points, (M, M), (M, 0) and (0, M), and A's antipodal hop (by M + 1) joins (M, M) with the contact region
(0, 0) and (M, 0) with (0, M). A box around (M, M) alone converges to -1.2833 (the first attempt of this record): the bound
state lives on all four regions. Trial states supported in four boxes of radius R around (M, M), (0, 0), (M, 0), (0, M)
have Rayleigh quotients given by the boxes' own matrix, which is the same for every L > 4R + 4 (the boxes are disjoint,
the hops that join them are the same, and no wrap-around reaches them). So the bound holds at every such period and in
the folded infinite-period limit.
Run: python3 claude_cb757_d26_trimer_bound.py   (NumPy, SciPy for the cross-check; fractions for the exact quotient)
"""
from fractions import Fraction
import math
import sys
import numpy as np

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


def full_matrix(L, g):
    M = L // 2; n = L * L
    idx = lambda x, y: (x % L) * L + (y % L)
    D = lambda x: 1.0 if x % L == 0 else (-1.0 if x % L == M else 0.0)
    H = np.zeros((n, n))
    for x in range(L):
        for y in range(L):
            i = idx(x, y)
            H[i, i] += 6 + g * (D(x) + D(y) + D(x - y))
            for (dx, dy, w) in ((1, 1, .5), (-1, -1, .5), (1 + M, 1 + M, .5), (-1 - M, -1 - M, .5),
                                (1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1)):
                H[i, idx(x + dx, y + dy)] -= w
    return H


# 1. the real-space operator reproduces ChatGPT's FFT energies at L = 24 (and its spectrum is the FFT one)
claimed24 = {1: -0.157465296235, 4: -1.980757313988, 16: -13.276113081559}
for g, E in claimed24.items():
    H = full_matrix(24, g)
    e = np.linalg.eigvalsh(H)[0]
    check('real-space H reproduces the FFT ground energy at L=24, g=%d' % g, abs(e - E) < 1e-9 and np.allclose(H, H.T), '%.12f' % e)


def box(R, g, L):
    """the compression of H to four boxes of radius R around (M,M), (0,0), (M,0), (0,M), with exact rational entries"""
    M = L // 2
    centres = ((M, M), (0, 0), (M, 0), (0, M))   # V = -1 at (M,M), (M,0), (0,M); A's antipodal hop joins (M,M)<->(0,0), (M,0)<->(0,M)
    pts = [((cx + i) % L, (cy + j) % L) for cx, cy in centres for i in range(-R, R + 1) for j in range(-R, R + 1)]
    pos = {p: k for k, p in enumerate(pts)}
    D = lambda x: 1 if x % L == 0 else (-1 if x % L == M else 0)
    ent = {}
    for k, (x, y) in enumerate(pts):
        ent[(k, k)] = Fraction(6) + Fraction(g) * (D(x) + D(y) + D(x - y))
        for (dx, dy, w) in ((1, 1, Fraction(1, 2)), (-1, -1, Fraction(1, 2)), (1 + M, 1 + M, Fraction(1, 2)),
                            (-1 - M, -1 - M, Fraction(1, 2)), (1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1)):
            q = ((x + dx) % L, (y + dy) % L)
            if q in pos:
                ent[(k, pos[q])] = ent.get((k, pos[q]), 0) - w
    return pts, ent


def as_array(n, ent):
    A = np.zeros((n, n))
    for (i, j), v in ent.items():
        A[i, j] = float(v)
    return A


g = 4
thr = 4 - math.sqrt(16 + g * g)                   # the limiting K-K threshold, 4 - sqrt(32) = -1.656854...
# 2. the box matrix is the same at every large period
R = 12
_, e1 = box(R, g, 4 * R + 8)
_, e2 = box(R, g, 216)
_, e3 = box(R, g, 1000)
check('the four-box matrix (R=%d) is identical at L = %d, 216 and 1000' % (R, 4 * R + 8), e1 == e2 == e3)

# 3. the optimal trial in the box, rounded to rationals, and its exact Rayleigh quotient
rows = []
for R in (4, 6, 8, 10, 12):
    pts, ent = box(R, g, 1000)
    n = len(pts); A = as_array(n, ent)
    w, V = np.linalg.eigh(A)
    v = V[:, 0] / np.max(np.abs(V[:, 0]))
    vq = [Fraction(round(c * 10 ** 6), 10 ** 6) for c in v]       # an explicit rational trial state
    num = Fraction(0)
    for (i, j), a in ent.items():
        if vq[i] and vq[j]:
            num += vq[i] * a * vq[j]
    den = sum(c * c for c in vq)
    q = num / den
    below = (4 - q) > 0 and (4 - q) ** 2 > 16 + g * g                # q < 4 - sqrt(16 + g^2), exactly
    rows.append((R, n, float(q), below))
    print('  R=%2d  box %4d states  exact Rayleigh quotient %.9f  below the K-K threshold %.6f: %s' % (R, n, float(q), thr, below))
first = next((r for r in rows if r[3]), None)
check('an explicit rational trial state has energy below 4 - sqrt(32) at g = 4 (exact comparison)', first is not None,
      'first at R=%d: %.9f < %.9f' % (first[0], first[2], thr) if first else 'none')
check('the bound tightens toward the finite-period energy -1.9766 as R grows', rows[-1][2] < rows[0][2] and rows[-1][2] < -1.95,
      'R=12: %.6f' % rows[-1][2])
check('every bound lies above the L=216 ground energy -1.976553995 (a consistency check of the variational principle)',
      all(r[2] >= -1.976553995408 - 1e-9 for r in rows))
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
