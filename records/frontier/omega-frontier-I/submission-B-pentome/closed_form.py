"""closed_form.py -- the census at depth K >= 5 written entirely in closed form (Section 2), checked against the
exhaustive census at depths 5-10 and against the propagator up to depth 40."""
import propagate as P
from collections import Counter
def closed(K):
    c = Counter({1: 2, 2: 1, 4: 1})
    for i in range(0, K - 1): c[8 * 3 ** i] += 2 * 3 ** i
    c[12] += P.c12(K)
    for i in range(1, K - 1): c[12 * 3 ** i] += P.g12(K - i) * 3 ** i
    c[15 * 3 ** (K - 4)] += 9
    c[90 * 3 ** (K - 4)] += 9 * 3 ** (K - 3)
    c[90 * 3 ** (K - 5)] += 9 * (3 ** (K - 4) - 1) // 2 + 36 * 3 ** (K - 4)
    return {L: n for L, n in sorted(c.items()) if n}
def ex(k):
    lines = open('census%d.txt' % k).read().split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in lines[1:] if l.strip())}
ok = all(closed(k) == ex(k) for k in range(5, 11)) and all(closed(K) == {L: n for L, n in P.census(K).items() if n} for K in range(5, 41))
print('closed form = exhaustive census (5..10) and = propagator (5..40):', ok)
print('depth 20 orbits (closed form):', sum(closed(20).values()))
