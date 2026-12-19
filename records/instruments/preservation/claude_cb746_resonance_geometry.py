#!/usr/bin/env python3
"""claude_cb746_resonance_geometry.py -- geometry and the Structural Resonance Hypothesis (CB-746).

The navigation set of an anchor p is S + p, with S = {0, 5, 18, 8, 12} (anchor, Yang, Yin, 4D, Antipode) mod 24.
For two questions whose anchors differ by t, the positions they share are (S + p) & (S + p + t), of size
overlap(t) = |S & (S + t)|, and which roles meet which follows from the differences inside S. This gives the Structural
Resonance Hypothesis (Core L-535 (4); "relational fidelity of the four arms") an exact, preregistrable prediction:
if readings are shaped by the coordinate, two readings should share structure in proportion to overlap(t), with the
roles matched as below, and not otherwise. Chance levels are exact for uniformly distributed anchors.
Standard library only. Exit code = number of failures.
"""
from fractions import Fraction
from collections import Counter
FAIL = 0
def check(label, ok):
    global FAIL
    print(('OK   ' if ok else 'FAIL ') + label)
    FAIL += 0 if ok else 1
ROLE = {0: 'Anchor', 5: 'Yang', 18: 'Yin', 8: '4D', 12: 'Antipode'}
S = set(ROLE)
ov = {t: len(S & {(s + t) % 24 for s in S}) for t in range(24)}
print('     overlap(t) for t = 0..23:', [ov[t] for t in range(24)])
hist = Counter(ov[t] for t in range(1, 24))
print('     offsets t != 0 by number of shared positions:', dict(sorted(hist.items())))
# role meetings: for t, which role of the second question sits on which role of the first
meet = {t: sorted((ROLE[(s + t) % 24], ROLE[s]) for s in S if (s + t) % 24 in S) for t in range(1, 24)}
for t in range(1, 24):
    if meet[t]:
        print('     t = %2d: %s' % (t, '; '.join('%s of the first = %s of the second' % (a, b) for a, b in meet[t])))
diffs = Counter((a - b) % 24 for a in S for b in S if a != b)
check('the 20 ordered differences inside S account for every overlap: overlap(t) = the number of times t occurs as a difference, for t != 0',
      sum(diffs.values()) == 20 and all(ov[t] == diffs.get(t, 0) for t in range(1, 24)))
check('the antipodal pair (t = 12) shares exactly two positions: each anchor is the other\'s Antipode',
      ov[12] == 2 and set(meet[12]) == {('Anchor', 'Antipode'), ('Antipode', 'Anchor')})
p_any = Fraction(sum(1 for t in range(1, 24) if ov[t] > 0), 23)
print('     chance that two different anchors share at least one position (uniform anchors):', p_any, '=', float(p_any))
mean = Fraction(sum(ov[t] for t in range(1, 24)), 23)
print('     mean shared positions between two different anchors:', mean, '=', round(float(mean), 4))
check('no offset t != 0 makes two navigations share three or more positions (the arm set is close to a Sidon set)',
      max(ov[t] for t in range(1, 24)) <= 2)
print('failures:', FAIL)
raise SystemExit(FAIL)
