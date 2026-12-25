#!/usr/bin/env python3
"""CB-855 (R57, R60): the fibre laws of the pair force at every depth. F(u, v) = (v, u + v + 2 v^4) on (Z/3^k)^2 (the relative world).
For a cycle of length L at depth j and a representative x, write M = DF^L(x) mod 3 and D = (F^L(x) - x)/3^j mod 3; the lifts x + 3^j y
return by y -> M y + D (lifting lemma, CB-847).
Lemma T (D, j >= 2). If M = I and D != 0, the cycle lifts to three cycles of length 3L, and each again has M = I and the same drift D.
  Proof: G = F^(3L). DG = product of three factors I + 3N_i, so DG = I mod 3. G(x~) - x~ is the sum over the three points z_i = x + 3^j y_i of
  F^L(z_i) - z_i = 3^j D_full + 3^j (M_full - I) y_i + 3^(2j) Q(y_i) + ..., with M_full - I = 3N. Divided by 3^(j+1): D_full + N sum y_i +
  3^(j-1) sum Q(y_i). Since y_i = y_0 + i D mod 3, sum y_i = 0 mod 3, and for j >= 2 the last term is 0 mod 3: the new drift is D mod 3.
Lemma V (D, j >= 2). If M is an involution with eigenvalues 1, -1 and the drift along the +1 line, pi D (pi the left 1-eigenvector), is
  nonzero, the cycle lifts to one cycle of length 3L of the same kind with the same pi D, and one cycle of length 6L with M = I and drift
  D6 with pi D6 = 2 pi D != 0. Proof: the affine map in eigencoordinates translates y+ by pi D and reflects y-. Points at the fixed y- form
  the 3L cycle, the other six the 6L cycle. pi (M_full - I) = 3 rho, and the sums of the y_i over the cycle vanish mod 3 in both coordinates
  (the + coordinates run through a full progression; the - coordinates sum to 3 y- or 3 d-), so pi times the new drift equals pi D_full
  (3L) or 2 pi D_full (6L) mod 3 when j >= 2. (pi D does not depend on the representative, since pi (M - I) = 0 mod 3.)
Zero basin (D). F(3^n y) = 3^n F_c(y) with c = 2 3^(3n), and F_c = A mod 27 for n >= 1, so the base data of F_c at depth 2 are those of A.
B1 (X, finite) at depth 2 every cycle of F outside the zero basin is of type T or V; the primitive depth-2 cycles of F_54 are of type T.
B2 (X) the invariants of the lemmas hold at every depth j = 2 to 5 for every cycle (a direct check of the induction).
C1 (D, from B1 and the lemmas) the census at every depth k >= 2, with t = 3^(k-1):
   zero basin: native census; 2-cycle class: t orbits of period 2t; five-cycle class: 1 of 5t and (t - 1)/2 of 10t;
   degenerate fixed point (1, 1): 1 of t and (t - 1)/2 of 2t.  Checked by brute force for k = 2 to 6."""
import sys, itertools
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def Fc(c):
    return lambda u, v, m: (v % m, (u + v + c * v ** 4) % m)
def DF(c, v):  # derivative mod 3
    return ((0, 1), (1, (1 + 4 * c * v ** 3) % 3))
def mul(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 3 for j in range(2)) for i in range(2))
def cycles(f, m):
    seen = set(); out = []
    for x in itertools.product(range(m), repeat=2):
        if x in seen: continue
        cyc = [x]; seen.add(x); y = f(*x, m)
        while y != x: cyc.append(y); seen.add(y); y = f(*y, m)
        out.append(cyc)
    return out
def classify(c, cyc, j):
    m = 3 ** j; M = ((1, 0), (0, 1))
    for (u, v) in cyc: M = mul(DF(c, v), M)
    f = Fc(c); x = cyc[0]; z = x
    for _ in range(len(cyc)): z = f(*z, 3 ** (j + 1))
    D = tuple(((z[i] - x[i]) % 3 ** (j + 1)) // m % 3 for i in range(2))
    I = ((1, 0), (0, 1))
    if M == I: return ('T', D != (0, 0))
    M2 = mul(M, M); tr = (M[0][0] + M[1][1]) % 3; det = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % 3
    if M2 == I and tr == 0 and det == 2:  # eigenvalues 1 and -1
        pis = [p for p in itertools.product(range(3), repeat=2) if p != (0, 0) and all((p[0] * M[0][jj] + p[1] * M[1][jj] - p[jj]) % 3 == 0 for jj in range(2))]
        return ('V', all((p[0] * D[0] + p[1] * D[1]) % 3 for p in pis))
    return ('other', False)
c0 = 2
def outside(cyc): return cyc[0][0] % 3 or cyc[0][1] % 3
B1 = [classify(c0, cy, 2) for cy in cycles(Fc(c0), 9) if outside(cy)]
B1b = [classify(54, cy, 2) for cy in cycles(Fc(54), 9) if outside(cy)]
print('   depth 2, F, cycles outside the zero basin: %s' % Counter(B1))
print('   depth 2, F_54, primitive cycles: %s' % Counter(B1b))
check('B1 at depth 2 every non-basin cycle of F is of type T or V with the required nonzero drift; F_54 primitive cycles are type T',
      all(k in ('T', 'V') and ok for k, ok in B1) and all(k == 'T' and ok for k, ok in B1b))
ok2 = True
for j in range(2, 6):
    cl = [classify(c0, cy, j) for cy in cycles(Fc(c0), 3 ** j) if outside(cy)]
    ok2 &= all(k in ('T', 'V') and ok for k, ok in cl)
    print('   depth %d: %s' % (j, Counter(cl)))
check('B2 the invariants of Lemmas T and V hold for every non-basin cycle at depths 2 to 5', ok2)
ok3 = all(Fc(2)(3 ** n * u, 3 ** n * v, 3 ** 12) == tuple(3 ** n * w % 3 ** 12 for w in Fc(2 * 3 ** (3 * n))(u, v, 3 ** 12)) for n in (1, 2, 3) for u in range(9) for v in range(9))
check('B3 F(3^n y) = 3^n F_c(y) with c = 2 3^(3n) (n = 1, 2, 3), and c = 0 mod 27', ok3 and all(2 * 3 ** (3 * n) % 27 == 0 for n in (1, 2, 3)))
def census(k):
    m = 3 ** k; out = {}
    for cy in cycles(Fc(2), m):
        r = (cy[0][0] % 3, cy[0][1] % 3)
        cls = 'zero' if r == (0, 0) else ('degenerate' if r == (1, 1) else None)
        if cls is None:
            orb = [r]; z = Fc(2)(*r, 3)
            while z != r: orb.append(z); z = Fc(2)(*z, 3)
            cls = {2: 'two', 5: 'five'}.get(len(orb), 'len%d' % len(orb))
        out.setdefault(cls, Counter())[len(cy)] += 1
    return out
ok4 = True
for k in range(2, 7):
    t = 3 ** (k - 1); C = census(k)
    want = {'zero': Counter({1: 1, **{8 * 3 ** jj: 3 ** jj for jj in range(k - 1)}}), 'two': Counter({2 * t: t}),
            'five': Counter({5 * t: 1, 10 * t: (t - 1) // 2}), 'degenerate': Counter({t: 1, 2 * t: (t - 1) // 2})}
    ok4 &= C == want
    print('   k = %d: %s' % (k, {kk: dict(v) for kk, v in sorted(C.items())}))
check('C1 the census formulas hold at k = 2 to 6 (brute force); with B1, B3 and Lemmas T and V they hold at every depth', ok4)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
