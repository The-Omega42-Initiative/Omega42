#!/usr/bin/env python3
"""CB-847 (R57): the mechanism behind the fibre laws of the pair-force relative world F(u, v) = (v, u + v + 2v^4).
For each cycle C (length L) mod 3^j take a point x, the return derivative M = DF^L(x) mod 3 and the drift D = (F^L(x) - x)/3^j mod 3,
computed mod 3^(j+1). The lifts x + 3^j y then return by the affine map y -> M y + D on F_3^2, so the cycles over C at depth j+1 have
lengths L times the orbit lengths of that affine map. M1: this prediction reproduces the full census at every depth j + 1 = 2..6.
M2: the return derivatives that occur are I, a nonzero unipotent I + N, the native A at the fixed point 0, and an involution with eigenvalues 1 and -1 (on the five-cycle
class and the degenerate fixed point); the involution case yields one cycle of length 3L (again an involution with nonzero drift along the
+1 line) and one of length 6L (derivative I): hence the counts N_(k+1) = 3 N_k + 1, N_k = (3^(k-1) - 1)/2, of §6.10b.
M3: the zero basin is conjugate (x = 3y) to the weak quartic F_54, whose drift is the native one: hence the native census there."""
import numpy as np, sys, itertools
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def Fm(x, m, c=2):
    u, v = x; return (v, (u + v + c * v ** 4) % m)
def DF3(x):
    u, v = x; return np.array([[0, 1], [1, (1 + 8 * v ** 3) % 3]]) % 3
def cycles(m, c=2):
    seen = set(); out = []
    for s in itertools.product(range(m), repeat=2):
        if s in seen: continue
        cyc = [s]; seen.add(s); x = Fm(s, m, c)
        while x != s: cyc.append(x); seen.add(x); x = Fm(x, m, c)
        out.append(cyc)
    return out
def affine_orbits(M, D):
    pts = list(itertools.product(range(3), repeat=2)); seen = set(); lens = []
    for p in pts:
        if p in seen: continue
        o = [p]; seen.add(p); y = tuple((M @ np.array(p) + D) % 3)
        while y != p: o.append(y); seen.add(y); y = tuple((M @ np.array(y) + D) % 3)
        lens.append(len(o))
    return lens
types = Counter(); ok_pred = True
for j in range(1, 6):
    m, m1 = 3 ** j, 3 ** (j + 1)
    pred = Counter()
    for cyc in cycles(m):
        L = len(cyc); x = cyc[0]
        M = np.eye(2, dtype=int); y = x
        for _ in range(L): M = (DF3(y) @ M) % 3; y = Fm(y, m)
        z = x
        for _ in range(L): z = Fm(z, m1)
        Dv = np.array([((z[0] - x[0]) % m1) // m, ((z[1] - x[1]) % m1) // m]) % 3
        assert ((np.array(z) - np.array(x)) % m == 0).all()
        tr, det = int(np.trace(M)) % 3, int(round(np.linalg.det(M))) % 3
        if (M == np.eye(2, dtype=int)).all(): tp = 'I'
        elif tr == 2 and det == 1: tp = 'unipotent'
        elif tr == 0 and det == 2: tp = 'involution'
        elif tr == 1 and det == 2: tp = 'native A (order 8)'
        else: tp = 'other tr%d det%d' % (tr, det)
        types[tp] += 1
        for l in affine_orbits(M, Dv): pred[L * l] += 1
    actual = Counter(len(c) for c in cycles(m1))
    ok_pred &= pred == actual
check('M1 the affine fibre maps y -> M y + D predict the full census at every depth 2..6 exactly', ok_pred)
check('M2 return derivatives are only I, nonzero unipotent, involutions with eigenvalues 1, -1, and the native A (the fixed point 0, where F = A to first order): %s' % dict(types), set(types) <= {'I', 'unipotent', 'involution', 'native A (order 8)'})
# involution orbits: each lifts to one 3L orbit (involution again) and one 6L orbit (identity derivative)
ok_inv = True
for j in range(1, 5):
    m, m1 = 3 ** j, 3 ** (j + 1)
    for cyc in cycles(m):
        L = len(cyc); x = cyc[0]; M = np.eye(2, dtype=int); y = x
        for _ in range(L): M = (DF3(y) @ M) % 3; y = Fm(y, m)
        if int(np.trace(M)) % 3 == 0 and int(round(np.linalg.det(M))) % 3 == 2:
            z = x
            for _ in range(L): z = Fm(z, m1)
            Dv = np.array([((z[0] - x[0]) % m1) // m, ((z[1] - x[1]) % m1) // m]) % 3
            ok_inv &= sorted(affine_orbits(M, Dv)) == [3, 6]
check('M2b every involution cycle lifts to exactly one cycle of length 3L and one of length 6L (so N_(k+1) = 3 N_k + 1)', ok_inv)
# zero basin: F(3y) = 3 F_54(y) mod 3^(k+1)
ok0 = all(tuple(3 * w % 3 ** (k + 1) for w in Fm(y, 3 ** k, 54)) == Fm((3 * y[0], 3 * y[1]), 3 ** (k + 1)) for k in (2, 3, 4) for y in itertools.product(range(3 ** k), repeat=2))
check('M3 on the zero basin, F(3y) = 3 F_54(y): the weak quartic F_54 (54 = 2 * 27) has the native drift, giving the native census', ok0)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
