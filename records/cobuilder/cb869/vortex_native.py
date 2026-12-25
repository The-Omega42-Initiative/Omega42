#!/usr/bin/env python3
"""CB-869: is vortex mathematics derivable from the native Fibonacci structure, and what does it buy? (with ChatGPT 0c6c09dc recomputed)
G1 (ChatGPT D1) D = 2I = A^2 - A + I exactly (integers, so at every depth): doubling is a polynomial in the native law, a ring operation.
G2 (ChatGPT D2, k = 1 to 6) A^j is scalar only for j = 0 or P/2 (A^(P/2) = -I); ord(2) = 2 3^(k - 1); <A> and <D> meet in {+-I};
   |<A, D>| = 8 9^(k - 1) = all units of Z[phi]/3^k, acting regularly on primitive states; C = D A^-4 has order 3^(k - 1).
G3 (CB-869) the degree law. For a homogeneous force of degree r (kicks +eps h, -eps h with h(lam x) = lam^r h(x)), the scaling by a scalar
   unit lam conjugates T_eps to T_(eps lam^(r - 1)). So the coupling strengths eps (units mod 9) fall into the cosets of <2^(r - 1)>:
     r = 2, 6 : one class, the full circuit 1-2-4-8-7-5;
     r = 3, 5 : two classes, the family triads {1, 4, 7}, {2, 5, 8};
     r = 4    : three classes, the mirror pairs {1, 8}, {2, 7}, {4, 5};
     r = 7    : six classes.
   Checked: the cycle census of the joint map mod 9 (6561 states) is identical inside each predicted class, for the pair-type forces
   h = (b - d)^r, r = 2 to 7; and recorded whether different classes have different censuses (they may coincide by accident).
G4 mod 27 for r = 2, 3, 4: the predicted classes (cosets of <2^(r - 1)> in the 18 units) have identical censuses.
G5 the Fibonacci clock seen through digital roots (mod 9): period 24; F_(n + 12) = -F_n (the vortex mirror pairs are the native antipode
   A^12 = -I); F_n is a multiple of 3 exactly when 4 divides n, and then lies on the 3-6-9 axis.
G6 the Penrose (Fibonacci chain) inflation matrix of the substitution a -> ab, b -> a is [[1, 1], [1, 0]], conjugate to A by the swap of
   letters: the same native law at the real place, where its eigenvalue phi is the inflation factor."""
import itertools, sys
import numpy as np
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def matmul(X, Y, m): return [[(X[0][0] * Y[0][0] + X[0][1] * Y[1][0]) % m, (X[0][0] * Y[0][1] + X[0][1] * Y[1][1]) % m], [(X[1][0] * Y[0][0] + X[1][1] * Y[1][0]) % m, (X[1][0] * Y[0][1] + X[1][1] * Y[1][1]) % m]]
A = [[0, 1], [1, 1]]
A2 = matmul(A, A, 10 ** 9)
check('G1 A^2 - A + I = 2I over the integers', [[A2[i][j] - A[i][j] + (i == j) for j in range(2)] for i in range(2)] == [[2, 0], [0, 2]])
ok2 = True
for k in range(1, 7):
    m = 3 ** k; P = 8 * 3 ** (k - 1); I = [[1, 0], [0, 1]]; M = I; scal = []
    powers = []
    for j in range(P):
        if M[0][1] == 0 and M[1][0] == 0 and M[0][0] == M[1][1]: scal.append(j)
        powers.append(tuple(map(tuple, M))); M = matmul(M, A, m)
    ok2 &= scal == [0, P // 2] and powers[P // 2] == ((m - 1, 0), (0, m - 1))
    o2 = next(n for n in range(1, m) if pow(2, n, m) == 1); ok2 &= o2 == 2 * 3 ** (k - 1)
    Dpow = {((pow(2, n, m), 0), (0, pow(2, n, m))) for n in range(o2)}
    ok2 &= set(powers) & Dpow == {((1, 0), (0, 1)), ((m - 1, 0), (0, m - 1))}
    if k <= 4:
        group = {p for p in powers}; frontier = list(group)
        Dm = [[2, 0], [0, 2]]
        while frontier:
            g = frontier.pop(); h = tuple(map(tuple, matmul([list(g[0]), list(g[1])], Dm, m)))
            if h not in group: group.add(h); frontier.append(h)
        ok2 &= len(group) == 8 * 9 ** (k - 1)
        orbit = {(g[0][1], g[1][1]) for g in group}  # images of (0, 1)
        ok2 &= len(orbit) == 8 * 9 ** (k - 1)
    Ainv4 = powers[(-4) % P]; Cm = matmul([[2, 0], [0, 2]], [list(Ainv4[0]), list(Ainv4[1])], m); X = Cm; oc = 1
    while X != [[1, 0], [0, 1]]: X = matmul(X, Cm, m); oc += 1
    ok2 &= oc == 3 ** (k - 1)
check('G2 scalar powers only at 0 and P/2; ord 2 = 2 3^(k - 1); <A> meets <D> in +-I; <A, D> = all 8 9^(k - 1) units, regular on primitive states (k <= 4); C = D A^-4 of order 3^(k - 1) (k = 1 to 6)', ok2)
def census(r, eps, m):
    N = m ** 4; s = np.arange(N, dtype=np.int64); a = s // m ** 3; b = (s // m ** 2) % m; c = (s // m) % m; d = s % m
    h = (eps * ((b - d) % m) ** r) % m
    Fi = ((b * m + (a + b + h) % m) * m + d) * m + (c + d - h) % m
    seen = np.zeros(N, dtype=bool); lens = Counter()
    for x0 in range(N):
        if seen[x0]: continue
        x = x0; L = 0
        while not seen[x]: seen[x] = True; x = Fi[x]; L += 1
        lens[L] += 1
    return tuple(sorted(lens.items()))
def cosets(r, m):
    units = [u for u in range(m) if u % 3]; H = {pow(2, (r - 1) * n, m) for n in range(2 * m)}
    out = []
    for u in units:
        cl = frozenset(u * h % m for h in H)
        if cl not in out: out.append(cl)
    return out
ok3 = True; distinct = {}
for r in range(2, 8):
    cl = cosets(r, 9); cen = {e: census(r, e, 9) for e in range(1, 9) if e % 3}
    ok3 &= all(len({cen[e] for e in c}) == 1 for c in cl)
    distinct[r] = (len(cl), len({cen[min(c)] for c in cl}))
    print('   r = %d: predicted classes %s; distinct censuses among them: %d' % (r, [sorted(c) for c in cl], distinct[r][1]))
check('G3 inside every predicted class the census mod 9 is identical (r = 2 to 7)', ok3, distinct)
ok4 = True
for r in (2, 3, 4):
    cl = cosets(r, 27); reps = {}
    for c in cl:
        cs = {census(r, e, 27) for e in sorted(c)[:2]}; ok4 &= len(cs) == 1
    print('   mod 27, r = %d: %d classes of sizes %s' % (r, len(cl), sorted(len(c) for c in cl)))
check('G4 mod 27, r = 2, 3, 4: two members of each predicted class have identical censuses', ok4)
F = [0, 1]
for _ in range(60): F.append((F[-1] + F[-2]) % 9)
ok5 = all(F[n + 24] == F[n] for n in range(30)) and all(F[n + 12] == (-F[n]) % 9 for n in range(30))
ok5 &= all((F[n] % 3 == 0) == (n % 4 == 0) for n in range(48)) and {F[n] for n in range(0, 48, 4)} <= {0, 3, 6}
check('G5 Fibonacci digital roots: period 24, F(n + 12) = -F(n) (mirror pairs = native antipode), multiples of 3 exactly at 4 | n, on the 3-6-9 axis', ok5)
Msub = [[1, 1], [1, 0]]; Sw = [[0, 1], [1, 0]]
check('G6 the Fibonacci-chain inflation matrix [[1,1],[1,0]] is conjugate to A by the letter swap (Sw M Sw = A)', matmul(matmul(Sw, Msub, 10 ** 9), Sw, 10 ** 9) == A)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
