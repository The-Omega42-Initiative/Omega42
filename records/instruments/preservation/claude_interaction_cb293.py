#!/usr/bin/env python3
"""claude_interaction_cb293.py -- CB-293: does the Fibonacci law contain interaction natively?

States (a, b) are golden integers a + b*phi in R = Z[phi]/9 (phi^2 = phi + 1); the law T is multiplication by phi.
Checks (all exact, standard library only):
  1. R is a ring with 72 units (exactly the primitive states) and 9 non-units, each squaring to 0.
  2. The ordinary Fibonacci orbit is the subgroup <phi> (it contains 1); the Lucas and canonical orbits are its two
     other cosets, and orbits multiply as Z/3: L*L = C, C*C = L, L*C = F. The norm is multiplicative and N^2 names the class.
  3. Interaction commutes with the law: T(x)*y = T(x*y).
  4. Two cells, reversible U_f(x, y) = (y, x + f(y)) on R^2 (6561 states):
     f(y) = y (the law): all cycles <= 24; f(y) = y*y (native product): 291 cycles, longest 54, lcm 98280;
     random f (controls): a few giant cycles.
  5. Ring of n cells over Z[phi]/3, x_i(t+1) = x_i(t-1) + x_i(t) + c x_{i-1}(t) x_{i+1}(t):
     c = 0 gives period 8; c = 1 gives cycles up to 2096 (n = 2) and 13722 (n = 3, with --full).
    python3 claude_interaction_cb293.py [--full]
"""
import sys, random
from collections import Counter
from math import lcm
from functools import reduce

def ring(M):
    def mul(x, y):
        a, b = x; c, d = y
        return ((a*c + b*d) % M, (a*d + b*c + b*d) % M)
    def add(x, y): return ((x[0]+y[0]) % M, (x[1]+y[1]) % M)
    return mul, add, [(a, b) for a in range(M) for b in range(M)]

checks = 0
def ck(c, msg):
    global checks
    assert c, msg
    checks += 1

mul, add, S = ring(9)
one, phi = (1, 0), (0, 1)
T = lambda x: mul(phi, x)
ck(all(T(x) == (x[1], (x[0]+x[1]) % 9) for x in S), 'T is multiplication by phi')
units = [x for x in S if any(mul(x, y) == one for y in S)]
ck(len(units) == 72 and all(x[0] % 3 or x[1] % 3 for x in units), '72 units = primitive states')
ck(all(mul(x, x) == (0, 0) for x in S if x not in units), 'non-units square to 0')
def orbit(s):
    o = [s]; x = T(s)
    while x != s: o.append(x); x = T(x)
    return set(o)
F, L, C = orbit((0, 1)), orbit((2, 1)), orbit((2, 5))
ck(one in F and len(F | L | C) == 72, '<phi> = Fibonacci orbit; three cosets')
cls = lambda x: 'F' if x in F else 'L' if x in L else 'C'
table = {('L','L'):'C', ('C','C'):'L', ('L','C'):'F', ('F','C'):'C', ('F','L'):'L', ('F','F'):'F'}
for (p, q), r in table.items():
    P = {'F': F, 'L': L, 'C': C}
    ck(all(cls(mul(x, y)) == r for x in P[p] for y in P[q]), 'coset product %s*%s=%s' % (p, q, r))
N = lambda x: (x[0]*x[0] + x[0]*x[1] - x[1]*x[1]) % 9
ck(all(N(mul(x, y)) == N(x)*N(y) % 9 for x in S for y in S), 'norm multiplicative')
ck({cls(x): N(x)**2 % 9 for x in units} == {'F': 1, 'L': 7, 'C': 4}, 'N^2 names the class')
ck(all(mul(T(x), y) == T(mul(x, y)) for x in S for y in S), 'interaction commutes with the law')

def two_cell(f):
    seen = set(); out = []
    for x in S:
        for y in S:
            if (x, y) in seen: continue
            s = (x, y); n = 0
            while True:
                seen.add(s); s = (s[1], add(s[0], f(s[1]))); n += 1
                if s == (x, y): break
            out.append(n)
    return out
lin, quad = two_cell(lambda y: y), two_cell(lambda y: mul(y, y))
ck(max(lin) == 24, 'two uncoupled-law cells: cycles <= 24')
ck((len(quad), max(quad), reduce(lcm, quad)) == (291, 54, 98280), 'native quadratic coupling census')
random.seed(42); tab = {x: random.choice(S) for x in S}
ctrl = two_cell(lambda y: tab[y])
ck(max(ctrl) > 1000, 'random control has a giant cycle')

def ring_ca(n, c):
    mul3, add3, E = ring(3)
    code = {e: i for i, e in enumerate(E)}
    MUL = [[code[mul3(E[i], E[j])] for j in range(9)] for i in range(9)]
    ADD = [[code[add3(E[i], E[j])] for j in range(9)] for i in range(9)]
    Nn = 9**n; seen = bytearray(Nn*Nn); out = Counter()
    unpack = lambda s: [(s // 9**i) % 9 for i in range(n)]
    pack = lambda v: sum(x * 9**i for i, x in enumerate(v))
    for s0 in range(Nn*Nn):
        if seen[s0]: continue
        s = s0; k = 0
        while not seen[s]:
            seen[s] = 1; prev, cur = unpack(s // Nn), unpack(s % Nn)
            new = [ADD[ADD[prev[i]][cur[i]]][MUL[cur[i-1]][cur[(i+1) % n]] if c else 0] for i in range(n)]
            s = pack(cur)*Nn + pack(new); k += 1
        out[k] += 1
    return out
ck(max(ring_ca(2, 0)) == 8, 'uncoupled ring: period 8')
r2 = ring_ca(2, 1); ck(max(r2) == 2096 and sum(r2.values()) == 33, 'coupled ring of 2: longest 2096, 33 cycles')
if '--full' in sys.argv:
    r3 = ring_ca(3, 1); ck(max(r3) == 13722 and sum(r3.values()) == 411, 'coupled ring of 3: longest 13722, 411 cycles')
print('CB-293 INTERACTION: PASS (%d checks)' % checks)
