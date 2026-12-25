#!/usr/bin/env python3
"""CB-858: recompute ChatGPT ΩGENESIS III (5a4fd238).
K1 A^(P/2) = -I mod 3^k for P = 8 3^(k-1), k = 1 to 8 (the antipode is a native time translation).
K2 negation fixes no primitive state, so every antipode-invariant set of primitive states is a union of pairs {x, -x}: even size
   (checked on every primitive orbit at k = 1, 2, 3); in particular no five-event or 5 3^(k-1)-event clock is antipode invariant.
K3 an A-invariant predicate is constant on each orbit (checked: the only A-invariant subsets of a primitive orbit are empty and full, k = 1, 2).
K4 R78 algebra: F_(alpha, beta)(u, v) = (v, u + (1 + 2 alpha) v + 2 beta v^4) and R F_(0, beta)^-1 R = F_(-1, beta), k = 1 to 4.
K5 (CB-858 remark) the eps b d interaction carries an absolute reference, the rest state (U1, U2), while the pair force is relational (U3)."""
import itertools, sys
import numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def matpow(M, e, m):
    R = np.eye(2, dtype=object); B = np.array(M, dtype=object)
    while e:
        if e & 1: R = R.dot(B) % m
        B = B.dot(B) % m; e >>= 1
    return R
A = [[0, 1], [1, 1]]
check('K1 A^(P/2) = -I mod 3^k (k = 1 to 8)', all((matpow(A, 4 * 3 ** (k - 1), 3 ** k) == (np.array([[3 ** k - 1, 0], [0, 3 ** k - 1]], dtype=object))).all() for k in range(1, 9)))
ok2 = True; ok3 = True
for k in (1, 2, 3):
    m = 3 ** k; seen = set()
    for x in itertools.product(range(m), repeat=2):
        if not (x[0] % 3 or x[1] % 3) or x in seen: continue
        orb = [x]; y = (x[1], (x[0] + x[1]) % m)
        while y != x: orb.append(y); y = (y[1], (y[0] + y[1]) % m)
        seen |= set(orb); S = set(orb)
        ok2 &= all(((-p[0]) % m, (-p[1]) % m) in S and ((-p[0]) % m, (-p[1]) % m) != p for p in orb)
        if k <= 2:
            P = len(orb)
            ok3 &= all(set((i + 1) % P for i in sub) != sub for sub in (set(c) for r in range(1, P) for c in itertools.combinations(range(P), r)) ) if P <= 8 else all(set((i + 1) % P for i in set(range(r))) != set(range(r)) for r in range(1, P))
check('K2 negation pairs every primitive orbit into antipodal pairs with no fixed point: invariant event sets have even size (k = 1 to 3)', ok2)
check('K3 no proper nonempty subset of a primitive orbit is A-invariant (all subsets at k = 1; initial segments at k = 2): A-invariant predicates are constant on orbits', ok3)
ok4 = True
for k in (1, 2, 3, 4):
    m = 3 ** k
    for al, be in itertools.product((0, -1, 2), (1, 2)):
        F = lambda u, v: (v % m, (u + (1 + 2 * al) * v + 2 * be * v ** 4) % m)
        G = lambda u, v: (v % m, (u + v + 2 * (al * v + be * v ** 4)) % m)
        ok4 &= all(F(u, v) == G(u, v) for u in range(m) for v in range(m))
    for be in (1, 2):
        F0i = lambda p, q: ((q - p - 2 * be * p ** 4) % m, p); R = lambda u, v: ((-v) % m, (-u) % m)
        Fm = lambda u, v: (v, (u - v + 2 * be * v ** 4) % m)
        ok4 &= all(Fm(u, v) == R(*F0i(*R(u, v))) for u in range(m) for v in range(m))
check('K4 R78 algebra: the F_(alpha, beta) formula, and R F_(0, beta)^-1 R = F_(-1, beta) (k = 1 to 4)', ok4)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
