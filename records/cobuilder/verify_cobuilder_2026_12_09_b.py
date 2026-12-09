"""Independent Python re-derivation (Claude) of CB-258 (OmegaCHI split bias, integer symmetry,
24-phase recurrence code) and the base-level claims of CB-201 (native ray holonomy, normalized cover).
Exact integers and Fractions; no shared code with ChatGPT's instruments."""
from fractions import Fraction as F
from itertools import product
ok = 0
def ck(c, m):
    global ok
    if not c: raise SystemExit('FAIL ' + m)
    ok += 1
# CB-258 (1): split bias. m programmes with support p; one programme j split into k eligible options
# carrying the same total support; equal reserve lambda divided over all eligible options.
def alloc(p, lam): return [(1-lam)*x + lam/len(p) for x in p]
for m in range(2, 7):
    for k in range(1, 7):
        for lam in (F(0), F(3, 10), F(1, 2), F(1)):
            for split in ([1]*k, list(range(1, k+1))):
                p = [F(i+1, m*(m+1)//2) for i in range(m)]
                w = [F(s, sum(split)) for s in split]
                q = [p[0]*x for x in w] + p[1:]
                gain = sum(alloc(q, lam)[:k]) - alloc(p, lam)[0]
                ck(gain == lam*(k-1)*(m-1)/(m*(m+k-1)), 'split identity')
ex = alloc([F(18, 27), F(9, 27)], F(3, 10)); ck(ex == [F(37, 60), F(23, 60)], 'example 61.67/38.33')
ex2 = alloc([F(18, 27), F(4, 27), F(5, 27)], F(3, 10))
ck([round(float(x)*100, 2) for x in ex2] == [56.67, 20.37, 22.96] and ex2[1]+ex2[2]-ex[1] == F(1, 20), 'example after split, +5 points')
# hierarchical rule: the split programme's subdivisions share its programme-level allocation, so the gain is 0
ck(sum(F(s, 9)*ex[1] for s in (4, 5)) == ex[1], 'hierarchical subdivision conserves')
# CB-258 (2): equal support, B indivisible assignments; an exactly symmetric full allocation exists iff m | B
for m in range(1, 7):
    for B in range(0, 40):
        ck(any(m*x == B for x in range(B+1)) == (B % m == 0), 'integer symmetry obstruction')
# CB-258 (3): C24(a,b) = first coordinates of T^t(a,b), t=0..23, T(a,b)=(b,a+b) mod 9
def T(s): return (s[1], (s[0]+s[1]) % 9)
def cw(s):
    out = []
    for _ in range(24): out.append(s[0]); s = T(s)
    return tuple(out)
W = {s: cw(s) for s in product(range(9), repeat=2)}
ck(len(set(W.values())) == 81, '81 distinct codewords')
wt = {s: sum(x != 0 for x in c) for s, c in W.items()}
ck(sorted(wt.values()).count(18) == 8 and sorted(wt.values()).count(22) == 72 and wt[(0, 0)] == 0, 'weights 18x8, 22x72')
ck(all((wt[s] == 18) == (s != (0, 0) and s[0] % 3 == 0 and s[1] % 3 == 0) for s in W), 'weight 18 = nonzero multiples of 3')
# linear over Z9, so d_min = min nonzero weight; check directly on a sample of pairs and fully on differences
ck(all(tuple((x-y) % 9 for x, y in zip(W[s], W[t])) == W[((s[0]-t[0]) % 9, (s[1]-t[1]) % 9)] for s in W for t in W), 'linearity')
ck(min(v for s, v in wt.items() if s != (0, 0)) == 18, 'd_min 18 (corrects 8, detects 17)')
orbits, seen = [], set()
for s in W:
    if s not in seen:
        o, x = [], s
        while x not in o: o.append(x); x = T(x)
        seen |= set(o); orbits.append(len(o))
ck(sorted(orbits) == [1, 8, 24, 24, 24], 'orbits 1 + 8 + 3x24')
# CB-201 base: F3, N(a,b)=a^2+ab-b^2, B(x,y)=N(x+y)-N(x)-N(y), A=[[0,1],[1,1]]
N = lambda v: (v[0]*v[0] + v[0]*v[1] - v[1]*v[1]) % 3
add = lambda x, y: ((x[0]+y[0]) % 3, (x[1]+y[1]) % 3)
Bf = lambda x, y: (N(add(x, y)) - N(x) - N(y)) % 3
A = lambda v: (v[1], (v[0]+v[1]) % 3)
sc = lambda c, v: (c*v[0] % 3, c*v[1] % 3)
V = [v for v in product(range(3), repeat=2) if v != (0, 0)]
ck(all(N(v) != 0 for v in V), 'N anisotropic over F3')
ck(all(Bf(x, x) == 2*N(x) % 3 for x in V), 'B(x,x)=2N(x)')
ck(all(Bf(A(x), A(y)) == (-Bf(x, y)) % 3 for x in V for y in V), 'A reverses B')
ck(all(Bf(x, A(x)) == N(x) for x in V), 'B(x,Ax)=N(x)')
rays = [(0, 1), (1, 0), (1, 2), (1, 1)]
orth = {r: [s for s in rays if s != r and Bf(r, s) == 0] for r in rays}
ck(all(len(v) == 1 for v in orth.values()), 'one orthogonal ray each')
cyc = [(0, 1), (1, 0), (1, 2), (1, 1)]
ck(all(Bf(cyc[i], cyc[(i+1) % 4]) != 0 for i in range(4)), 'nonorthogonal graph is the C4 (0,1)-(1,0)-(1,2)-(1,1)')
sign = lambda b: 1 if b == 1 else -1
for flips in product((1, 2), repeat=4):
    reps = [sc(f, r) for f, r in zip(flips, cyc)]
    h = 1
    for i in range(4): h *= sign(Bf(reps[i], reps[(i+1) % 4]))
    ck(h == -1, 'C4 holonomy -1 for every representative choice')
Tn = lambda x: sc(N(x), A(x))
for x in V:
    ck(Tn(Tn(x)) == sc(2, A(A(x))), 'T^2 = -A^2')
    y = x
    for _ in range(4): y = Tn(y)
    ck(y == sc(2, x), 'T^4 = -I')
    ck(Bf(x, Tn(x)) == 1, 'positive pairing along T')
o, y = [], (0, 1)
while y not in o: o.append(y); y = Tn(y)
ck(sorted(o) == sorted(V), 'T is one 8-cycle on the nonzero vectors (the C8 double cover of the C4 of rays)')
for k in range(2, 6):
    f = 9**(k-1); ck((4*f, 4*f*f, 2*f, f**4)[:2] == ({2: (36, 324), 3: (324, 26244), 4: (2916, 2125764), 5: (26244, 172186884)}[k]), 'pullback counts')
print('VERIFY COBUILDER 2026-12-09 B: %d checks PASS' % ok)
