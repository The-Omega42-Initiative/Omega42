"""transfer_sigma.py -- PenTOME transfer of the C law (T_C) from p = 5 to every prime p = 2 mod 3 (inert in Z[omega]).
Assumption checks (OmegaQUALIFY) for prime p: (q1) Q = s^2 - st + t^2 anisotropic mod p; (q2) det(I - 2J) = 3 is a unit
mod p; the jet identity (no terms of degree <= 2, cubic part 4Q(I-2J)w) is an identity over Z (theorem_TC.py), so it
holds at every p. If q1 and q2 pass, v(H(w)) = 3 v(w) and the twelve-family count per neighborhood is p^(2(k - m_k)),
m_k = max(1, ceil(k/3)); the leave lemma (J = I exactly) is p-independent. Prediction tested on Sigma at p = 11
against exhaustive censuses (census20/, k <= 4), then carried to depth 30."""
import json, os, gcp
from resonance import Fam, cdiv
def famInert(p):
    m = lambda k: max(1, cdiv(k, 3))
    c12 = lambda k: (p ** (2 * (k - m(k))) - 1) // 6
    i12 = lambda k: (p ** (2 * (k - m(k + 1))) - 1) // 6
    leave = lambda k: [(12 * p, p * (c12(k) - i12(k)))]
    return Fam(p, 12, [(0, -1), (-1, 0)], c12, i12, leave)
def qualify(p):
    q1 = all((s * s - s * t + t * t) % p for s in range(p) for t in range(p) if (s, t) != (0, 0))
    q2 = 3 % p != 0
    return q1, q2
def ex(p, k):
    f = 'census20/p%d_b1_k%d.txt' % (p, k)
    lines = open(f).read().split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in lines[1:] if l.strip())}
for p in (5, 11, 17, 7, 13):
    q1, q2 = qualify(p)
    print('p=%-2d (p mod 3 = %d): Q anisotropic mod p %s, det(I-2J)=3 unit %s -> T_C transfer %s'
          % (p, p % 3, q1, q2, 'QUALIFIED' if q1 and q2 else 'NOT QUALIFIED (split prime: needs the T_D route)'))
p = 11; S = gcp.System(p, 1, 1)
h = gcp.propagate(S, 2, 30, [famInert(p)])
for k in range(2, 5):
    pred = {L: n for L, n in h[k][0].items() if n}
    print('Sigma p=11 k=%d: propagator + transferred T_C: %d orbits; exhaustive census %d; full distributions equal: %s; explicit set %d'
          % (k, sum(pred.values()), sum(ex(p, k).values()), pred == ex(p, k), h[k][1]))
d30 = {L: n for L, n in h[30][0].items() if n}
assert sum(L * n for L, n in d30.items()) == p ** 60
print('Sigma p=11 depth 30: %d orbits, %d distinct lengths, explicit set %d (sum L*n = 11^60)' % (sum(d30.values()), len(d30), h[30][1]))
json.dump({str(L): n for L, n in sorted(d30.items())}, open('sigma_p11_depth30.json', 'w'), indent=1)
