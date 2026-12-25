#!/usr/bin/env python3
"""CB-861 (R83): the law of record histories of the relative pair world F(u, v) = (v, u + v + 2 v^4), record v^4 mod 3^k, proved at
every depth, with the full class histogram predicted and checked by partition refinement for k = 1 to 7.
Theorem (D, given the finite checks L1-L3). Let D = 3^j D' with D' primitive.
 (i) j = 0: D is alone in its class (CB-860 M2).
 (ii) 1 <= j, 4j < k: the class of D has 3^(6j) states times 2 if k <= 7j, and 3^(6j) states if k > 7j.
 (iii) 4j >= k (the silent set, 3^(2(k - ceil(k/4))) states): one class.
Proof. The minimal record valuation over time is 4j (some v'_t is a unit), so strata are separated. Within stratum j, D' moves by
F_c, c = 2 3^(3j), and the records 3^(4j) (v'^4 mod 3^n), n = k - 4j, depend only on D' mod 3^n: the factor 3^(6j). Modulo 3^n:
 - for levels up to 3j, F_c = A is linear and odd and the record is even, so D' and -D' agree; with L1 (depth-1 classes of A are {D, -D})
   and L2 (the linear map E -> (v_t (A^t E)_2)_t has rank 2 for every primitive residue) the classes are exactly {D', -D'} by lifting;
 - at level 3j + 1 (if n > 3j): writing D'' = -D' + 3^(3j) E, the records agree iff v_t (delta_t + A^t E)_2 = 0 for all t, where
   delta_(t+1) = A delta_t + 4 v_t^4 e2, delta_0 = 0, is the digit-3j drift between F_c^t(-D') and -F_c^t(D'); L3: this system has no
   solution for any primitive residue, so the sign is resolved, and L2 lifts the singletons to every higher level.
L1 to L3 are checked over 24 steps (three periods of A mod 3) for all eight primitive residues."""
import numpy as np, itertools, math, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def A3(x): return (x[1] % 3, (x[0] + x[1]) % 3)
prim = [D for D in itertools.product(range(3), repeat=2) if D != (0, 0)]
def orbit(D, T):
    out = [D]
    for _ in range(T - 1): out.append(A3(out[-1]))
    return out
def rank3(M):
    M = [list(r) for r in M]; rk = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][col] % 3), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = 1 if M[rk][col] % 3 == 1 else 2; M[rk] = [x * inv % 3 for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] % 3: f = M[i][col]; M[i] = [(x - f * y) % 3 for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
T = 24
recs = {D: tuple(pow(x[1], 4, 3) for x in orbit(D, T)) for D in prim}
check('L1 depth-1 record classes of A are exactly the pairs {D, -D}', sorted(Counter(recs.values()).values()) == [2, 2, 2, 2] and all(recs[D] == recs[((-D[0]) % 3, (-D[1]) % 3)] for D in prim))
ok2 = ok3 = True; Am = np.array([[0, 1], [1, 1]])
for D in prim:
    orb = orbit(D, T); P = np.eye(2, dtype=int); rows = []; delta = np.zeros(2, dtype=int); rhs = []
    for t in range(T):
        v = orb[t][1]; rows.append([int(v * P[1][0] % 3), int(v * P[1][1] % 3)]); rhs.append(int((-v * delta[1]) % 3))
        delta = (Am @ delta + np.array([0, 4 * pow(v, 4)])) % 3; P = (Am @ P) % 3
    ok2 &= rank3(rows) == 2; ok3 &= rank3([r + [b] for r, b in zip(rows, rhs)]) == 3
check('L2 rank of E -> (v_t (A^t E)_2)_t is 2 for every primitive residue', ok2)
check('L3 the sign-breaking system v_t (delta_t + A^t E)_2 = 0 has no solution for any primitive residue (augmented rank 3)', ok3)
def predicted(k):
    h = Counter(); h[1] += 9 ** k * 8 // 9
    for j in range(1, k):
        if 4 * j >= k: break
        S = 9 ** (k - j) * 8 // 9; c = 3 ** (6 * j) * (2 if k <= 7 * j else 1); h[c] += S // c
    r = math.ceil(k / 4); h[9 ** (k - r)] += 1
    return dict(sorted(h.items()))
def direct(k):
    m = 3 ** k; u, v = np.divmod(np.arange(m * m, dtype=np.int64), m)
    Fi = v * m + ((u + v + 2 * (v ** 4 % m)) % m); r = (v ** 4) % m
    cls = np.unique(r, return_inverse=True)[1]; prev = -1
    while True:
        cls = np.unique(r * (int(cls.max()) + 1) + cls[Fi], return_inverse=True)[1]; n = int(cls.max()) + 1
        if n == prev: break
        prev = n
    return dict(sorted(Counter(np.bincount(cls).tolist()).items()))
ok4 = True
for k in range(1, 8):
    p, d = predicted(k), direct(k); ok4 &= p == d
    print('   k = %d: predicted %s | direct %s' % (k, p, d), flush=True)
check('L4 the predicted class histogram equals partition refinement at k = 1 to 7', ok4)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
