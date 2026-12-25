#!/usr/bin/env python3
"""CB-863: recompute ChatGPT ΩAGENCY I (fea09a37).
G1 activation under the pair force (kicks +(b - d)^4, -(b - d)^4): X nonprimitive, Y primitive -> both primitive within two steps; cases
   8, 648, 52488 at m = 3, 9, 27; one step suffices in 6, 486, 39366.
G2 two nonprimitive worlds stay nonprimitive under either force (m = 3, 9, 27).
G3 under eps b d each world's valuation is invariant (X' = M_d X with M_d invertible), m = 3, 9, 27.
G4 ChatGPT's proof of the blind class: two primitive A-orbits mod 3 always share a phase where both second coordinates are nonzero (each
   vanishes at exactly 2 of 8 phases); blind-count formula sum over g + l >= k of n_g n_l, n_g = 8 9^(k - g - 1), n_k = 1: 17, 225, 2673, 29889."""
import itertools, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
prim = lambda x: x[0] % 3 or x[1] % 3
def pair_step(X, Y, m):
    a, b = X; c, d = Y; h = (b - d) ** 4 % m
    return (b, (a + b + h) % m), (d, (c + d - h) % m)
def eps_step(X, Y, m):
    a, b = X; c, d = Y; h = b * d % m
    return (b, (a + b + h) % m), (d, (c + d + h) % m)
ok1 = True; cases = []; one = []
for k in (1, 2, 3):
    m = 3 ** k; n = n1 = 0
    W = list(itertools.product(range(m), repeat=2))
    for X in W:
        if prim(X): continue
        for Y in W:
            if not prim(Y): continue
            n += 1; X1, Y1 = pair_step(X, Y, m)
            if prim(X1) and prim(Y1): n1 += 1
            else:
                X2, Y2 = pair_step(X1, Y1, m); ok1 &= bool(prim(X2) and prim(Y2))
    cases.append(n); one.append(n1)
check('G1 activation within two steps; cases 8, 648, 52488; one step in 6, 486, 39366', ok1 and cases == [8, 648, 52488] and one == [6, 486, 39366], (cases, one))
ok2 = ok3 = True
for k in (1, 2, 3):
    m = 3 ** k; W = list(itertools.product(range(m), repeat=2))
    def val(x):
        for i in range(k):
            if x[0] % 3 ** (i + 1) or x[1] % 3 ** (i + 1): return i
        return k
    for X in W:
        for Y in W:
            if not prim(X) and not prim(Y):
                for st in (pair_step, eps_step):
                    X1, Y1 = st(X, Y, m); ok2 &= not prim(X1) and not prim(Y1)
            X1, Y1 = eps_step(X, Y, m); ok3 &= val(X1) == val(X) and val(Y1) == val(Y)
check('G2 two nonprimitive worlds stay nonprimitive under both forces (m = 3, 9, 27)', ok2)
check('G3 under eps b d each world keeps its valuation (m = 3, 9, 27)', ok3)
def orb(x):
    out = [x]
    for _ in range(7): out.append((out[-1][1], (out[-1][0] + out[-1][1]) % 3))
    return out
P = [x for x in itertools.product(range(3), repeat=2) if prim(x)]
ok4 = all(sum(1 for p in orb(x) if p[1] == 0) == 2 for x in P) and all(any(p[1] and q[1] for p, q in zip(orb(x), orb(y))) for x in P for y in P)
def blind(k):
    n = lambda g: 8 * 9 ** (k - g - 1) if g < k else 1
    return sum(n(g) * n(l) for g in range(k + 1) for l in range(k + 1) if g + l >= k)
ok4 &= [blind(k) for k in (1, 2, 3, 4)] == [17, 225, 2673, 29889]
check('G4 two primitive A-orbits share a phase with both second coordinates nonzero; blind counts 17, 225, 2673, 29889', ok4)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
