#!/usr/bin/env python3
"""CB-860: recompute ChatGPT ΩMEMORY II (b73c2160).
P1 q(v) = (v^4, (v + s)^4) is injective on Z/3^k for every unit shift s (s = 1, 2, 4, 5; k = 1 to 10): exactly 3^k distinct pairs.
P2 a nonunit shift s divisible by 3^ceil(k/4) cannot separate v = 0 from v = 3^ceil(k/4) (k = 2 to 10); other nonunit shifts recorded.
P3 two consecutive q records recover the whole relative state: u0 = v1 - v0 - 2 v0^4 (all states, k = 1 to 6); one instant does not
   (more than one state per single q record for k >= 1)."""
import sys, math, itertools
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
ok1 = all(len({(pow(v, 4, 3 ** k), pow(v + s, 4, 3 ** k)) for v in range(3 ** k)}) == 3 ** k for k in range(1, 11) for s in (1, 2, 4, 5))
check('P1 unit shifts s = 1, 2, 4, 5: q injective at k = 1 to 10', ok1)
ok2 = True; notes = []
for k in range(2, 11):
    m = 3 ** k; r = math.ceil(k / 4); e = 3 ** r
    for s in (3, 9, 27):
        s %= m
        if s % e == 0: ok2 &= (pow(0, 4, m), pow(s, 4, m)) == (pow(e, 4, m), pow(e + s, 4, m))
    notes.append((k, len({(pow(v, 4, m), pow(v + 3, 4, m)) for v in range(m)}) == m))
check('P2 a shift divisible by 3^ceil(k/4) confuses v = 0 and v = 3^ceil(k/4) (k = 2 to 10)', ok2, 'shift 3 injective at k: %s' % [k for k, inj in notes if inj])
ok3 = True; amb = True
for k in range(1, 7):
    m = 3 ** k
    q = lambda v: (pow(v, 4, m), pow(v + 1, 4, m))
    seen = {}
    for u, v in itertools.product(range(m), repeat=2):
        v1 = (u + v + 2 * v ** 4) % m
        key = (q(v), q(v1)); ok3 &= key not in seen; seen[key] = (u, v)
        ok3 &= (v1 - v - 2 * v ** 4) % m == u
    amb &= max(Counter(q(v) for u, v in itertools.product(range(m), repeat=2)).values()) == m
check('P3 two consecutive q records recover the whole relative state (k = 1 to 6); one instant leaves u free', ok3 and amb)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
