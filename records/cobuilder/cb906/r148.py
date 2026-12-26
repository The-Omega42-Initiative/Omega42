"""CB-906, R148 answered: the unit one-world quadratic force is the degree-2 pair law already studied (CB-904).
The CB-905 Dynamical Primacy audit (item 7) listed the one-world force f(q) = c q^2, with potential c q^3 / 3, as a construction
"never studied as a law of its own". In the reversible form used throughout P0108 a one-world kick is
    G_c(u, v) = (v, u + v + c v^2),
and the pair force of degree r = 2 evolves the difference D = b - d of two worlds by F(u, v) = (v, u + v + 2 eps v^2). So
G_c = F with c = 2 eps: the one-world quadratic law and the relative motion of the readmitted r = 2 pair law are one map.
Checks:
  Q1 identity: G_c equals the r = 2 relative map with eps = c / 2, over Z and mod 3^k (k = 1..3), for every unit c mod 9
  Q2 the CB-904 results carry over: G_c is a bijection mod 3^k (k = 1..4), and for real c its period-2 vacuum (0, -1/c) <->
     (-1/c, 0) has monodromy trace 1 (elliptic; R143's twist applies)
  Q3 visibility: the cycle census of G_c mod 9 differs from the uncoupled law's (5 orbits: 24, 24, 24, 8, 1), so the force is
     visible at depth 2
So item 7 is not a new open construction: it is the r = 2 law, readmitted under the revised N2 and studied in CB-904
(C1, C2, R143). The DP audit is corrected accordingly; no other item changes.
"""
from fractions import Fraction
res = []
def check(name, ok, note=''):
    res.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
G = lambda u, v, c, m=None: (v, (u + v + c * v * v) % m) if m else (v, u + v + c * v * v)
F = lambda u, v, eps, m=None: (v, (u + v + 2 * eps * v * v) % m) if m else (v, u + v + 2 * eps * v * v)
ok = all(G(u, v, c) == F(u, v, Fraction(c, 2)) for c in (-3, -1, 1, 2, 5) for u in range(-6, 7) for v in range(-6, 7))
for k in (1, 2, 3):
    m = 3 ** k
    for c in range(1, m):
        if c % 3 == 0: continue
        e = (c * pow(2, -1, m)) % m
        ok &= all(G(u, v, c, m) == F(u, v, e, m) for u in range(m) for v in range(m))
check('Q1 G_c = F with eps = c/2, over Z and mod 3, 9, 27 for every unit c', ok)
def census(c, m):
    seen = set(); lens = {}
    for u in range(m):
        for v in range(m):
            if (u, v) in seen: continue
            x, L = (u, v), 0
            while True:
                seen.add(x); x = G(x[0], x[1], c, m); L += 1
                if x == (u, v) or L > m * m: break
            lens[L] = lens.get(L, 0) + 1
    return dict(sorted(lens.items()))
bij = all(len({G(u, v, c, 3 ** k) for u in range(3 ** k) for v in range(3 ** k)}) == 9 ** k for k in (1, 2, 3, 4) for c in (1, 2, 4, 5))
c = Fraction(1); s = -1 / c
x = (Fraction(0), s); y = G(*x, c); z = G(*y, c)
import sympy as sp
u_, v_ = sp.symbols('u v'); g = lambda a, b: (b, a + b + b ** 2)
a1, b1 = g(u_, v_); a2, b2 = g(a1, b1)
J = sp.Matrix([[sp.diff(a2, u_), sp.diff(a2, v_)], [sp.diff(b2, u_), sp.diff(b2, v_)]]).subs({u_: 0, v_: -1})
check('Q2 G_c is a bijection mod 3^k (k = 1..4, c = 1, 2, 4, 5); its vacuum (0, -1/c) has period 2 and monodromy trace %s' % J.trace(), bij and z == x and y != x and J.trace() == 1 and J.det() == 1)
cs = {cc: census(cc, 9) for cc in (1, 2, 4)}
check('Q3 the census mod 9 of G_c differs from the uncoupled law (24, 24, 24, 8, 1): %s' % cs, all(v != {1: 1, 8: 1, 24: 3} for v in cs.values()))
print('ALL PASS' if all(res) else 'SOME FAIL')
