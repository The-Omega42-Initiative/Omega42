#!/usr/bin/env python3
"""Reference solutions to the Omega42 AI Discovery Ladder (site/assets/ai-challenges.md).
Python 3, standard library only, under a second. Prints each challenge's computed answer; exits 1 on a mismatch."""
from itertools import combinations
from math import gcd
import sys

def step(s, m):
    return (s[1], (s[0] + s[1]) % m)

def orbits(m, f=step):
    seen, out = set(), []
    for a in range(m):
        for b in range(m):
            if (a, b) in seen:
                continue
            cyc, x = [], (a, b)
            while x not in seen:
                seen.add(x); cyc.append(x); x = f(x, m)
            out.append(cyc)
    return out

bad = []
def report(n, name, got, want):
    ok = got == want
    print('%s C%d %s: %s' % ('PASS' if ok else 'FAIL', n, name, got))
    if not ok: bad.append(n)

# C1 recurrence: classify the 81 states
report(1, 'orbit lengths mod 9', sorted((len(c) for c in orbits(9)), reverse=True), [24, 24, 24, 8, 1])

# C2 depth: orbit census modulo 3^k
cen = {k: sorted({len(c) for c in orbits(3 ** k)}) for k in (1, 2, 3, 4)}
cnt = {k: len(orbits(3 ** k)) for k in (1, 2, 3, 4)}
report(2, 'number of orbits mod 3, 9, 27, 81', [cnt[k] for k in (1, 2, 3, 4)], [2, 5, 14, 41])

# C3 hidden knowledge: which pairs of first-coordinate readings (times i < j < 24) recover every state mod 9?
def first(s, t, m=9):
    for _ in range(t): s = step(s, m)
    return s[0]
good = 0
for i, j in combinations(range(24), 2):
    keys = {(first((a, b), i), first((a, b), j)) for a in range(9) for b in range(9)}
    good += len(keys) == 81
report(3, 'reading pairs (of 276) that identify all 81 states', good, 216)

# C4 resilience: on a 24-cycle, the first coordinates at a set S of phases determine the state iff S meets two classes mod 4;
# hence any 17 erasures are recoverable and 18 are not always
def determines(S):
    keys = {tuple(first((a, b), i) for i in S) for a in range(9) for b in range(9)}
    return len(keys) == 81
pairs_rule = all(determines((i, j)) == (i % 4 != j % 4) for i, j in combinations(range(24), 2))   # every pair
classes_blind = not any(determines(tuple(range(r, 24, 4))) for r in range(4))                    # a whole class of 6 phases never suffices
# Knowing more phases never hurts, so S determines the state iff it contains two phases in different classes mod 4.
# 7 known phases (17 erased) always meet two classes (pigeonhole: a class has 6 phases); 6 known phases in one class do not.
max_erasures = 17 if (pairs_rule and classes_blind) else None
report(4, 'largest number of erasures always recoverable on the 24-cycle', max_erasures, 17)

# C5 structural freedom: matrices mod 9 similar to A (trace 1, determinant -1), and the commutant dimension
sim = sum(1 for a in range(9) for b in range(9) for c in range(9) for d in range(9) if (a + d) % 9 == 1 and (a * d - b * c) % 9 == 8)
L = [len(c) for c in orbits(9)]
report(5, 'similarity class size and commutant dimension at depth 2', (sim, sum(gcd(x, y) for x in L for y in L)), (54, 281))

# C6 new mathematics: the bent law (a,b) -> (b, a + 12b + 7b^2) mod 49 against the straight law
bent = lambda s, m: (s[1], (s[0] + 12 * s[1] + 7 * s[1] ** 2) % m)
straight = lambda s, m: (s[1], (s[0] + 12 * s[1]) % m)
report(6, 'orbits of the bent and straight laws mod 49', (len(orbits(49, bent)), len(orbits(49, straight))), (115, 409))

print('ALL PASS' if not bad else 'FAILED: %s' % bad)
sys.exit(1 if bad else 0)
