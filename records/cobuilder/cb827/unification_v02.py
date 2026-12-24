#!/usr/bin/env python3
"""CB-827: unification model v0.2 computations.
(1) The synchronized (diagonal) sector of two coupled worlds is the OmegaFRONTIER bent universe F_(1,e)(a,b) = (b, a+b+e b^2).
(2) The coupled system is a skew product over the relative state delta = x - y, which moves by the native law A:
    census of the coupled worlds decomposed by the orbit type of delta (mod 9 and mod 27)."""
import itertools, sys
from collections import Counter, defaultdict
def T(x, e, m):
    a, b, c, d = x; h = e * b * d; return (b, (a + b + h) % m, d, (c + d + h) % m)
def F(s, e, m):
    a, b = s; return (b, (a + b + e * b * b) % m)
def cens(states, f):
    seen, out = set(), Counter()
    for s in states:
        if s in seen: continue
        x, n = s, 0
        while x not in seen: seen.add(x); x = f(x); n += 1
        out[n] += 1
    return dict(sorted(out.items()))
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
# (1)
ok = True; rows = []
for m in (3, 9, 27, 81):
    for e in (1, 2, 3):
        diag = cens([(a, b, a, b) for a in range(m) for b in range(m)], lambda x: T(x, e, m))
        sig = cens([(a, b) for a in range(m) for b in range(m)], lambda s: F(s, e, m))
        ok &= diag == sig
        if e == 1: rows.append((m, sum(sig.values()), sig))
check('U1 diagonal sector of the coupled worlds = the bent universe F_(1,e), census identical (m = 3..81, e = 1, 2, 3)', ok, [(r[0], r[1]) for r in rows])
for r in rows: print('    F_(1,1) mod %d: %d orbits %s' % r)
# (2) decomposition by the orbit of delta
def worbit(m):
    lab = {}
    for s in itertools.product(range(m), repeat=2):
        if s in lab: continue
        o = [s]
        while True:
            t = (o[-1][1], (o[-1][0] + o[-1][1]) % m)
            if t == s: break
            o.append(t)
        for t in o: lab[t] = len(o)
    return lab
for m in (9, 27):
    lab = worbit(m)
    for e in (1,):
        seen = set(); dec = defaultdict(Counter)
        for s in itertools.product(range(m), repeat=4):
            if s in seen: continue
            x, n = s, 0
            while x not in seen: seen.add(x); x = T(x, e, m); n += 1
            dlen = lab[((s[0] - s[2]) % m, (s[1] - s[3]) % m)]
            dec[dlen][n] += 1
        okm = all(n % dl == 0 for dl, c in dec.items() for n in c)
        check('U2 mod %d, e = %d: every coupled period is a multiple of the period of the relative state delta' % (m, e), okm)
        for dl in sorted(dec): print('    delta-orbit length %3d: coupled orbits %s' % (dl, dict(sorted(dec[dl].items()))))
print('ALL PASS' if not bad else 'FAILED: %s' % bad); sys.exit(1 if bad else 0)
