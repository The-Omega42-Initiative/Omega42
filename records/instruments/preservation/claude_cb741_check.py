#!/usr/bin/env python3
"""claude_cb741_check.py -- Claude's recomputation of the mathematics in ChatGPT's ΩMEDIA YouTube charter v1.0
(records/cobuilder/proposals/OMEGA42-OMEGAMEDIA-YOUTUBE-CHARTER.md, §11 pilot and §20 trace). Standard library only.
Exit code = number of failures.  Run: python3 records/instruments/preservation/claude_cb741_check.py
"""
import itertools
FAIL = 0
def check(label, ok):
    global FAIL
    print(('OK   ' if ok else 'FAIL ') + label)
    FAIL += 0 if ok else 1

T = lambda x: (x[1], (x[0] + x[1]) % 9)
Tinv = lambda y: ((y[1] - y[0]) % 9, y[0])
S = list(itertools.product(range(9), repeat=2))
check('§20: (u,v) -> (v-u, u) inverts T on all 81 pairs', all(Tinv(T(x)) == x and T(Tinv(x)) == x for x in S))
seen, orbits = set(), []
for x in S:
    if x in seen:
        continue
    o, y = [x], T(x)
    while y != x:
        o.append(y); y = T(y)
    seen.update(o); orbits.append(o)
lens = sorted(len(o) for o in orbits)
check('§20: orbit census one fixed point, one 8-cycle, three 24-cycles (1 + 8 + 72 = 81)', lens == [1, 8, 24, 24, 24])
eight = [o for o in orbits if len(o) == 8][0]
check('§20 (addition): the 8-cycle is exactly the nonzero pairs with both entries divisible by 3',
      set(eight) == {x for x in S if x != (0, 0) and x[0] % 3 == 0 and x[1] % 3 == 0})
orb25 = [o for o in orbits if (2, 5) in o][0]
check('§11 pilot: seed (2,5) returns after exactly 24 steps', len(orb25) == 24)
seq, x = [], (2, 5)
for _ in range(24):
    seq.append(x[0]); x = T(x)
digits = [d if d else 9 for d in seq]
print('     §11 pilot: first coordinates from (2,5), zero shown as 9:', ' '.join(map(str, digits)))
check('§11 pilot: the 24 first coordinates sum to 0 mod 9 (shown with 9 for 0)', sum(seq) % 9 == 0)
arms = lambda p: ((p + 5) % 24, (p - 6) % 24, (p + 8) % 24, (p + 12) % 24)
check('§20: N(p) = (p+5, p-6, p+8, p+12) mod 24 is translation-covariant for all 576 (p, t)',
      all(tuple((a + t) % 24 for a in arms(p)) == arms((p + t) % 24) for p in range(24) for t in range(24)))
print('failures:', FAIL)
raise SystemExit(FAIL)
