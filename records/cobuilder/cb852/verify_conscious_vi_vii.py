#!/usr/bin/env python3
"""CB-852: recompute ChatGPT ΩCONSCIOUS VI (a4bae230, §10.11) and VII (fe3eea75, §10.12) of P0108.
A1 target Z = N^2 mod m, N = a^2 + ab - b^2, x uniform on W_k, m = 3, 9, 27, 81 (7380 states in all): H(Z) and I(Z; a) = I(Z; b).
A2 N and Z each give the full target entropy; the raw coordinate entropy k log2 3 exceeds H(Z) (raw ranking fails the target).
A3 an A-invariant label is constant on orbits (checked: N^2 is A-invariant, N changes sign under A).
A4 the R67 asymptotics: H(V) -> log2(3/2) + (1/2) log2 3, E[V] = 1/2, J_pair = (k - 3) log2 3 + H(V) + o(1) (against CB-851 pair_access).
B1 classification payoff 1 if the action equals N mod 3: optimal success for q = a, b, N, Z, N mod 3 is 2/3, 2/3, 1, 5/9, 1, and 4/9 with
   no observation, at m = 3, 9, 27, 81. B2 the mod-3 norm counts are (1, 4, 4)."""
import math, sys
from collections import Counter, defaultdict
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def H(c): n = sum(c.values()); return -sum(v / n * math.log2(v / n) for v in c.values())
wantH = [0.503258335, 1.912113891, 3.320969447, 4.729825003]; wantI = [0.197159723, 0.296787721, 0.365447451, 0.424911042]
ok1 = ok2 = ok3 = True; ok_b = True; states = 0
for k, m in enumerate((3, 9, 27, 81), 1):
    X = [(a, b) for a in range(m) for b in range(m)]; states += len(X)
    N = {x: (x[0] ** 2 + x[0] * x[1] - x[1] ** 2) % m for x in X}; Z = {x: N[x] ** 2 % m for x in X}
    HZ = H(Counter(Z.values()))
    I = lambda q: HZ + H(Counter(q(x) for x in X)) - H(Counter((q(x), Z[x]) for x in X))
    Ia, Ib, IN = I(lambda x: x[0]), I(lambda x: x[1]), I(lambda x: N[x])
    print('   m %2d H(Z) %.9f I(Z;a) %.9f I(Z;b) %.9f I(Z;N) %.9f raw coordinate entropy %.6f' % (m, HZ, Ia, Ib, IN, k * math.log2(3)))
    ok1 &= abs(HZ - wantH[k - 1]) < 1e-9 and abs(Ia - wantI[k - 1]) < 1e-9 and abs(Ib - wantI[k - 1]) < 1e-9
    ok2 &= abs(IN - HZ) < 1e-12 and k * math.log2(3) > HZ
    A = lambda x: (x[1], (x[0] + x[1]) % m)
    ok3 &= all(Z[A(x)] == Z[x] and N[A(x)] == (-N[x]) % m for x in X)
    lab = {x: N[x] % 3 for x in X}
    def succ(q):
        f = defaultdict(Counter)
        for x in X: f[q(x)][lab[x]] += 1
        return sum(max(c.values()) for c in f.values()) / len(X)
    S = [succ(lambda x: x[0]), succ(lambda x: x[1]), succ(lambda x: N[x]), succ(lambda x: Z[x]), succ(lambda x: N[x] % 3), succ(lambda x: 0)]
    ok_b &= all(abs(s - w) < 1e-12 for s, w in zip(S, (2 / 3, 2 / 3, 1, 5 / 9, 1, 4 / 9)))
check('A1 H(Z) and I(Z; a) = I(Z; b) at m = 3, 9, 27, 81 (%d states)' % states, ok1 and states == 7380)
check('A2 N carries the full target entropy; raw coordinate entropy exceeds H(Z)', ok2)
check('A3 Z = N^2 is A-invariant and N changes sign under A', ok3)
L3 = math.log2(3)
def Jpair(k):
    vs = [v for v in range(k) if 4 * v < k]; P = [2 / 3 * 3 ** -v for v in vs]; pz = 1 - sum(P)
    return -sum(p * math.log2(p) for p in P + [pz] if p > 0) + sum(p * (k - 4 * v - 1) * L3 for p, v in zip(P, vs))
HV = math.log2(1.5) + 0.5 * L3; EV = sum(v * 2 / 3 * 3 ** -v for v in range(400))
check('A4 E[V] = 1/2 and J_pair(k) - (k - 3) log2 3 -> H(V) = log2(3/2) + (1/2) log2 3',
      abs(EV - 0.5) < 1e-12 and abs(Jpair(800) - (800 - 3) * L3 - HV) < 1e-9, '%.9f against %.9f' % (Jpair(800) - 797 * L3, HV))
check('B1 optimal success 2/3, 2/3, 1, 5/9, 1 and 4/9 without observation, at every depth tested', ok_b)
c3 = Counter((a * a + a * b - b * b) % 3 for a in range(3) for b in range(3))
check('B2 the mod-3 norm counts are (1, 4, 4)', (c3[0], c3[1], c3[2]) == (1, 4, 4))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
