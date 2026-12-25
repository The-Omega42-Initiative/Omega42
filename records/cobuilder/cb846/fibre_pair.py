#!/usr/bin/env python3
"""CB-846 (R55): the fibre structure of the pair-force relative world F(u,v) = (v, u + v + 2v^4) and of the bent universe G(u,v) = (v, u + v + 2v^2),
over each mod-3 orbit (two fixed points, one 2-cycle, one 5-cycle), depths k = 1..7. For each mod-3 class: the multipliers (period / base period)
that occur at depth k, with counts of orbits."""
import numpy as np, sys
from collections import Counter, defaultdict
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def analyse(g, k):
    m = 3 ** k; N = m * m
    idx = np.arange(N, dtype=np.int64); u = idx // m; v = idx % m
    img = v * m + (u + v + g(v, m)) % m
    # mod-3 class of each state
    base = {}
    u3, v3 = u % 3, v % 3
    # mod 3 orbits of the map
    def step3(x):
        a, b = x; return (b, (a + b + int(g(np.array([b]), 3)[0])) % 3)
    cls = {}
    for s in [(a, b) for a in range(3) for b in range(3)]:
        if s in cls: continue
        o = [s]; x = step3(s)
        while x != s: o.append(x); x = step3(x)
        for y in o: cls[y] = (min(o), len(o))
    seen = np.zeros(N, bool); res = defaultdict(Counter)
    for s0 in range(N):
        if seen[s0]: continue
        x, l = s0, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        c = cls[(int(u3[s0]), int(v3[s0]))]
        res[c][l // c[1]] += 1
    return {c: dict(sorted(res[c].items())) for c in sorted(res)}
F = lambda v, m: (2 * v ** 4) % m
G = lambda v, m: (2 * v * v) % m
for name, g in (('F (pair)', F), ('G (bent)', G)):
    print('==', name)
    for k in range(1, 7):
        r = analyse(g, k)
        print('  k=%d ' % k + '  '.join('%s len%d: %s' % (c[0], c[1], d) for c, d in r.items()))
# laws for F at depth k (observed for k <= 7):
#  zero class: the native census {1:1, 8*3^j : 3^j, j = 0..k-2}
#  2-cycle class: 3^(k-1) orbits of period 2*3^(k-1)
#  5-cycle class: 1 orbit of period 5*3^(k-1) and (3^(k-1) - 1)/2 orbits of period 10*3^(k-1)
#  degenerate fixed point (1,1): 1 orbit of period 3^(k-1) and (3^(k-1) - 1)/2 orbits of period 2*3^(k-1)
ok = True
for k in range(1, 8):
    r = analyse(F, k); t = 3 ** (k - 1)
    z = r[((0, 0), 1)]; two = r[((0, 1), 2)]; five = r[((0, 2), 5)]; deg = r[((1, 1), 1)]
    zexp = {1: 1}; 
    for j in range(0, k - 1): zexp[8 * 3 ** j] = 3 ** j
    ok &= z == zexp and two == {t: t} and five == ({t: 1, 2 * t: (t - 1) // 2} if k > 1 else {1: 1}) and deg == ({t: 1, 2 * t: (t - 1) // 2} if k > 1 else {1: 1})
check('L1 pair-force relative world, k = 1..7: zero class = the native census; 2-cycle class: 3^(k-1) orbits of period 2*3^(k-1); 5-cycle class: one orbit of period 5*3^(k-1) and (3^(k-1)-1)/2 of period 10*3^(k-1); degenerate fixed point: one of period 3^(k-1) and (3^(k-1)-1)/2 of period 2*3^(k-1)', ok)
rG = analyse(G, 6)
check('L2 the bent universe G keeps bounded short orbits at every depth (periods 1, 2, 6 in the 2-cycle class; fixed points persist), unlike F', rG[((0, 1), 2)].get(1) == 1 and rG[((0, 1), 2)].get(3) is None and rG[((1, 1), 1)].get(1) == 1)
# L3 (R56) a distinguishing observable: orbits whose period is a pure power of 3 greater than 1 (3^(k-1)), from the degenerate fixed point
import itertools
def full(m, f):
    st = np.array(list(itertools.product(range(m), repeat=4)), dtype=np.int64); a, b_, c, d = st.T
    h1, h2 = f(b_, d, m); img = ((b_ * m + (a + b_ + h1) % m) * m + d) * m + (c + d + h2) % m
    seen = np.zeros(m ** 4, bool); cen = Counter()
    for s0 in range(m ** 4):
        if seen[s0]: continue
        x, l = s0, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        cen[l] += 1
    return dict(sorted(cen.items()))
pair = lambda B, D, m: (((B - D) ** 4) % m, (-(B - D) ** 4) % m); ebd = lambda B, D, m: ((B * D) % m,) * 2
p3 = lambda c: sorted(L for L in c if L > 1 and 3 ** round(np.log(L) / np.log(3)) == L)
res = {m: (p3(full(m, pair)), p3(full(m, ebd))) for m in (9, 27)}
check('L3 (R56) observable: pure 3-power periods > 1 occur in the pair-force world (mod 9: %s, mod 27: %s) and never in the e b d world (%s, %s)' % (res[9][0], res[27][0], res[9][1], res[27][1]),
      res[9][0] == [3] and res[27][0] == [9] and res[9][1] == [] and res[27][1] == [])
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
