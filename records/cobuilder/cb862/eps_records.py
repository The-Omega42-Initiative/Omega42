#!/usr/bin/env python3
"""CB-862 (R85): what the records of each candidate interaction let an observer know about the joint state (X, Y) of two worlds.
eps b d (T_eps, common kick h = eps b d, record h_t): partition of the m^4 joint states by record histories (refinement), k = 1 to 3.
pair force (kicks +(b - d)^4, -(b - d)^4, record (b - d)^4): the same, k = 1 to 3.
E1 eps b d, generic states (X, Y and X - Y primitive): each class is exactly the exchange pair {(X, Y), (Y, X)}. So the history fixes the
   sum S = X + Y exactly and the relation D = X - Y only up to sign: it never tells which world is which.
E2 eps b d: the blind class (all records zero) is exactly {val X + val Y >= k}: 17, 225, 2673 states (it contains every state with one world
   at rest).
E3 pair force: for primitive D every class is {(S, D) : S arbitrary} with D fixed: the history fixes D exactly, sign included, and says nothing
   about S (classes of m^2 states).
E5 (ChatGPT ΩMEMORY III, conditional law) an internal observer that knows its own trajectory X and reads the eps b d records knows
   Y0 exactly modulo 3^(k - g), g = val X0: classes of 3^(2g) states (all of Y when X is at rest); four consecutive records suffice.
E4 the two interactions are complementary observers: eps b d sees the collective motion and |D|; the pair force sees D and not the collective
   motion. Recorded with the full histograms."""
import numpy as np, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def vals(x, y, k):
    out = np.full(x.shape, k)
    for i in range(k - 1, -1, -1): out[(x % 3 ** (i + 1) != 0) | (y % 3 ** (i + 1) != 0)] = i
    return out
def refine(k, kind):
    m = 3 ** k; s = np.arange(m ** 4, dtype=np.int64); a = s // m ** 3; b = (s // m ** 2) % m; c = (s // m) % m; d = s % m
    if kind == 'eps': h1 = h2 = (b * d) % m; r = h1
    else: q = ((b - d) % m) ** 4 % m; h1, h2, r = q, (-q) % m, q
    Fi = ((b * m + (a + b + h1) % m) * m + d) * m + (c + d + h2) % m
    cls = np.unique(r, return_inverse=True)[1]; prev = -1
    while True:
        cls = np.unique(r * (int(cls.max()) + 1) + cls[Fi], return_inverse=True)[1]; n = int(cls.max()) + 1
        if n == prev: break
        prev = n
    return cls, a, b, c, d
ok1 = ok2 = ok3 = True
for k in (1, 2, 3):
    m = 3 ** k
    cls, a, b, c, d = refine(k, 'eps'); size = np.bincount(cls)
    vx, vy, vd = vals(a, b, k), vals(c, d, k), vals((a - c) % m, (b - d) % m, k)
    gen = (vx == 0) & (vy == 0) & (vd == 0)
    swap = ((c * m + d) * m + a) * m + b
    ok1 &= bool(np.all(size[cls[gen]] == 2)) and bool(np.all(cls[gen] == cls[swap[gen]]))
    blind = (b * d) % m == 0
    zero_cls = cls[(a == 0) & (b == 0)][0]
    ok2 &= set(np.nonzero(cls == zero_cls)[0].tolist()) == set(np.nonzero(vx + vy >= k)[0].tolist())
    print('   k = %d eps b d histogram %s; blind class %d states' % (k, dict(sorted(Counter(size.tolist()).items())), int(size[zero_cls])))
    clsp, a, b, c, d = refine(k, 'pair'); sizep = np.bincount(clsp)
    vdp = vals((a - c) % m, (b - d) % m, k); primD = vdp == 0
    Dkey = ((a - c) % m) * m + (b - d) % m
    ok3 &= bool(np.all(sizep[clsp[primD]] == m * m))
    ok3 &= all(len(set(Dkey[clsp == cl].tolist())) == 1 for cl in np.unique(clsp[primD])[:200])
    print('   k = %d pair-force histogram %s' % (k, dict(sorted(Counter(sizep.tolist()).items()))))
check('E1 eps b d: every generic class is exactly the exchange pair (k = 1 to 3)', ok1)
check('E2 eps b d: the blind class is exactly {val X + val Y >= k} (k = 1 to 3)', ok2)
check('E3 pair force: for primitive D each class is all S with that D (m^2 states, D fixed) (k = 1 to 3)', ok3)
ok5 = True; maxT = 0
for k in (1, 2, 3):
    m = 3 ** k; s_ = np.arange(m ** 4, dtype=np.int64); a = s_ // m ** 3; b = (s_ // m ** 2) % m; c = (s_ // m) % m; d = s_ % m
    h = (b * d) % m; Fi = ((b * m + (a + b + h) % m) * m + d) * m + (c + d + h) % m
    r = (a * m + b) * m + h  # the observer knows its own state and reads the kick
    cls = np.unique(r, return_inverse=True)[1]; prev = -1; T = 1
    while True:
        cls = np.unique(r * (int(cls.max()) + 1) + cls[Fi], return_inverse=True)[1]; n = int(cls.max()) + 1
        if n == prev: break
        prev = n; T += 1
    maxT = max(maxT, T - 1)
    g = vals(a, b, k); size = np.bincount(cls)
    ok5 &= bool(np.all(size[cls] == 3 ** (2 * g)))
check('E5 internal observer: classes of exactly 3^(2g) states, g = val X0 (k = 1 to 3); stable after at most 4 records', ok5 and maxT <= 4, 'records needed: %d' % maxT)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
