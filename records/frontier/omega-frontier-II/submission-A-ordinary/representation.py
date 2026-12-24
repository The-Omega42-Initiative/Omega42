"""representation.py -- Challenge 6: equal censuses do not imply equal representations.
For systems with identical orbit-length censuses, compare the lifting representation: the multiset of
(length L, monodromy class of J mod p as (trace, det, J == I), lifting type) over all depth-k cycles."""
import gcp, subprocess
from collections import Counter
def census(p, k, beta):
    out = subprocess.run(['./census', str(p), str(k), str(beta), '1'], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
def rep(p, beta, k):
    S = gcp.System(p, beta, 1); T = Counter()
    for o in gcp.cycles(S, k):
        J, t = gcp.fibre_data(S, o[0], len(o), k)
        ty = gcp.classify(S, J, t)
        a, b, c, d = J
        tr, de = (a + d) % p, (a * d - b * c) % p
        inv = (tr * pow(de, -1, p) % p, pow(de, -1, p))          # (trace, det) of J^-1: orbit records of F and F^-1 agree up to this
        T[(len(o), (tr, de) if not INVARIANT else min((tr, de), inv), (a, b, c, d) == (1, 0, 0, 1), ty[0], (t == (0, 0)) if (a, b, c, d) == (1, 0, 0, 1) else None)] += 1   # t is intrinsic only when J = I
    return T
INVARIANT = False
pairs = [(7, 3, 4), (7, 3, -3), (5, 1, -1), (3, 2, -2), (11, 3, 8)]
for p, b1, b2 in pairs:
    for k in (2, 3):
        c_eq = census(p, k, b1) == census(p, k, b2)
        r1, r2 = rep(p, b1, k), rep(p, b2, k)
        diff = sum(((r1 - r2) + (r2 - r1)).values())
        print('p=%d beta %d vs %d, depth %d: censuses equal %s; lifting representations equal %s (%d differing cycle records)'
              % (p, b1, b2, k, c_eq, r1 == r2, diff))
INVARIANT = True
print('-- records made invariant under J -> J^-1 (the reversal symmetry F_beta ~ (F_-beta)^-1):')
for p, b1, b2 in pairs:
    for k in (2, 3):
        r1, r2 = rep(p, b1, k), rep(p, b2, k)
        print('p=%d beta %d vs %d, depth %d: inversion-invariant lifting representations equal %s (%d differing)' % (p, b1, b2, k, r1 == r2, sum(((r1 - r2) + (r2 - r1)).values())))
print('-- p=7, beta 3 vs 4: family-free propagator (exact at every depth) to depth 30:')
h3 = gcp.propagate(gcp.System(7, 3, 1), 2, 30, []); h4 = gcp.propagate(gcp.System(7, 4, 1), 2, 30, [])
same = [k for k in range(2, 31) if {L: n for L, n in h3[k][0].items() if n} == {L: n for L, n in h4[k][0].items() if n}]
print('   depths 2..30 with identical length distributions: %d of 29; depth-30 orbits %d / %d'
      % (len(same), sum(h3[30][0].values()), sum(h4[30][0].values())))
