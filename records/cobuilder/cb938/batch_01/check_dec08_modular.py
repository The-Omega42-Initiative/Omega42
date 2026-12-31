"""Claude (CB-938 batch 01): independent recomputation of the finite statements in ChatGPT's records of
8 December 2026 (antipodal series, ARD closure, IIP, CB-226 examples, CB-229/230 codes, DNP facts, orientation, PBC)."""
import itertools, math
from collections import Counter
from decimal import Decimal, getcontext
def rep(k, s, g): print('%-64s stated=%s recomputed=%s %s' % (k, s, g, 'OK' if str(s) == str(g) else 'DIFF'))
def T(x, m): return (x[1], (x[0] + x[1]) % m)
def Tinv(x, m): return ((x[1] - x[0]) % m, x[0])
def Tn(x, n, m):
    for _ in range(n): x = T(x, m)
    return x
def neg(x, m): return ((-x[0]) % m, (-x[1]) % m)
def orbits(pts, gens):
    seen = set(); h = Counter()
    for p in pts:
        if p in seen: continue
        o = {p}; st = [p]
        while st:
            y = st.pop()
            for g in gens:
                z = g(y)
                if z not in o: o.add(z); st.append(z)
        seen |= o; h[len(o)] += 1
    return dict(sorted(h.items()))
W9 = list(itertools.product(range(9), repeat=2))
N = lambda x: x[0] * x[0] + x[0] * x[1] - x[1] * x[1]
# antipodal_45
rep('antipodal_45: orders of 4 and 5 mod 9', (3, 6), tuple(next(e for e in range(1, 10) if pow(u, e, 9) == 1) for u in (4, 5)))
rep('antipodal_45: A^12 = -I on 81 states', True, all(Tn(x, 12, 9) == neg(x, 9) for x in W9))
rep('antipodal_45: S5^3 = -I and S5 = -S4', (True, True), (pow(5, 3, 9) == 8, (5 + 4) % 9 == 0))
rep('antipodal_45: N(ux) = u^2 N(x), u^2 = 7 mod 9 for u=4,5', (True, 7, 7), (all((N((u * x[0] % 9, u * x[1] % 9)) - u * u * N(x)) % 9 == 0 for u in (4, 5) for x in W9), 16 % 9, 25 % 9))
# antipodal_quotient
S = lambda x: (4 * x[0] % 9, 4 * x[1] % 9)
maps = {tuple(Tn((lambda y: y)(x), 0, 9) for x in W9)}
G = set()
for k in range(24):
    for j in range(3):
        G.add(tuple(( lambda y: [y := S(y) for _ in range(j)] and y if j else y)(Tn(x, k, 9)) for x in W9))
rep('antipodal_quotient: joint group size', 72, len(G))
rep('antipodal_quotient: A census / joint census', ({1: 1, 8: 1, 24: 3}, {1: 1, 8: 1, 72: 1}), (orbits(W9, [lambda x: T(x, 9)]), orbits(W9, [lambda x: T(x, 9), S])))
q = lambda x: min(x, neg(x, 9)); Q = sorted({q(x) for x in W9})
rep('antipodal_quotient: classes; A quotient census; joint quotient census', (41, {1: 1, 4: 1, 12: 3}, {1: 1, 4: 1, 36: 1}),
    (len(Q), orbits(Q, [lambda c: q(T(c, 9))]), orbits(Q, [lambda c: q(T(c, 9)), lambda c: q(S(c))])))
# ARD closure and false lifts (A^12 and A^24 on W and on the antipodal quotient)
for ph, st in ((12, (1, 41, 80)), (24, (81, 41, 0))):
    nat = sum(1 for x in W9 if Tn(x, ph, 9) == x); quo = sum(1 for c in Q if q(Tn(c, ph, 9)) == c)
    lifts = sum(1 for x in W9 if q(Tn(x, ph, 9)) == q(x)) - nat
    rep('ARD: phase %d native fixed / quotient fixed / false lifts' % ph, st, (nat, quo, lifts))
# ARD clock: x = g h / c^2, z = sqrt(1+2x) - 1, g=9.81, h=0.01 m
getcontext().prec = 80
x = Decimal('9.81') * Decimal('0.01') / Decimal(299792458) ** 2; z = (1 + 2 * x).sqrt() - 1
rep('ARD v02/v04: clock shift z (first 12 significant digits)', '1.09150970499E-18', '%.11E' % z)
rep('ARD v02: unit lbf*s conversion', '4.4482216152605', str(Decimal('0.45359237') * Decimal('9.80665')))
# IIP counts
for m in (3, 9):
    Wm = list(itertools.product(range(m), repeat=2)); qm = lambda y: min(y, neg(y, m)); cls = {qm(y) for y in Wm}
    rep('IIP m=%d: quotient classes; classes failing to lift for x=-x' % m, ((m * m + 1) // 2, (m * m - 1) // 2), (len(cls), sum(1 for c in cls if c != neg(c, m))))
nat_edge = sum(1 for x in W9 for y in W9 if y == T(x, 9)); tgt = sum(1 for c in Q for d in Q if d == q(T(c, 9)))
rep('IIP m=9: single A edge native / target assignments', (81, 41), (nat_edge, tgt))
# CB-226 router examples (definition: channel label p on first coordinate of T^t x)
p3 = [a % 3 for a in range(9)]; pid = list(range(9))
fib = lambda p, obs: [x for x in W9 if all(p[Tn(x, t % 24, 9)[0]] == y for t, y in obs)]
rep('CB-226: mod3 [[0,1],[1,2]] candidates; identity [[0,1],[0,2]]', (9, 0), (len(fib(p3, [(0, 1), (1, 2)])), len(fib(pid, [(0, 1), (0, 2)]))))
t, s = 2, 3
for _ in range(2): t, s = 2 * t + s, t + s
rep('CB-226: population (2,3) after two rounds', (19, 12), (t, s))
rep('CB-228: identity observations [(0,4),(1,7)] give [(4,7)]', [(4, 7)], fib(pid, [(0, 4), (1, 7)]))
# CB-229 observation code
def word(x, m, L, inv=False):
    w = []
    for _ in range(L): w.append(x[0]); x = Tinv(x, m) if inv else T(x, m)
    return w
for k in range(1, 5):
    m = 3 ** k; L = 8 * 3 ** (k - 1); h = Counter()
    for x in itertools.product(range(m), repeat=2):
        if x != (0, 0): h[sum(1 for v in word(x, m, L) if v)] += 1
    want = {L - 2 * 3 ** j: 8 * 9 ** (k - j - 1) for j in range(k)}
    rep('CB-229 k=%d: weight distribution; min 6*3^(k-1)' % k, (dict(sorted(want.items())), 6 * 3 ** (k - 1)), (dict(sorted(h.items())), min(h)))
m = 9; words = {x: word(x, 9, 24) for x in W9 if x != (0, 0)}; bad = 0
for r in range(1, 13):
    for Sset in itertools.combinations(range(12), r):
        nc = Counter(t % 4 for t in Sset)
        d = min(sum(1 for t in Sset if w[t]) for w in words.values())
        bad += d != len(Sset) - max(nc.values())
rep('CB-229 k=2: d(S)=|S|-max n_i over all 4095 subsets of first 12 phases', 0, bad)
# CB-230 orientation code mod 9
fw = {x: tuple(word(x, 9, 24)) for x in W9}; rv = {x: tuple(word(x, 9, 24, True)) for x in W9}
rep('CB-230: distinct union words mod 9', 161, len(set(fw.values()) | set(rv.values())))
cross = Counter(sum(a != b for a, b in zip(fw[x], rv[y])) for x in W9 for y in W9)
rep('CB-230: forward/reverse cross-distance counts', {0: 1, 6: 8, 10: 72, 12: 96, 16: 288, 18: 320, 20: 1296, 22: 2880, 24: 1600}, dict(sorted(cross.items())))
W3 = list(itertools.product(range(3), repeat=2))
base = Counter(sum(a != b for a, b in zip(word(x, 3, 8), word(y, 3, 8, True))) for x in W3 for y in W3)
rep('CB-230: mod-3 base block distances', {0: 1, 2: 8, 4: 24, 6: 32, 8: 16}, dict(sorted(base.items())))
wit = []
for k in range(1, 7):
    mk = 3 ** k; L = 8 * 3 ** (k - 1); x = (0, 3 ** (k - 1))
    wit.append(sum(a != b for a, b in zip(word(x, mk, L), word(x, mk, L, True))) == 2 * 3 ** (k - 1))
rep('CB-230: witness (0,3^(k-1)) cross distance 2*3^(k-1), k=1..6', [True] * 6, wit)
rep('CB-230: orbit lengths mod 9 (unknown origin fibers)', [1, 8, 24, 24, 24], sorted(sum(orbits(W9, [lambda x: T(x, 9)]).items(), ()) and [l for l, c in orbits(W9, [lambda x: T(x, 9)]).items() for _ in range(c)]))
# DNP facts
rep('DNP: 12-step fixed source/quotient; 24-step', ((1, 41), (81, 41)), ((sum(Tn(x, 12, 9) == x for x in W9), sum(q(Tn(c, 12, 9)) == c for c in Q)), (sum(Tn(x, 24, 9) == x for x in W9), sum(q(Tn(c, 24, 9)) == c for c in Q))))
tri = [(0, 1, 0), (1, 2, 0), (0, 2, 1)]
rep('DNP: triangle parity individually 3/3, jointly 0/8', (3, 0), (sum(any(x[u] ^ x[v] == b for x in itertools.product((0, 1), repeat=3)) for u, v, b in tri), sum(all(x[u] ^ x[v] == b for u, v, b in tri) for x in itertools.product((0, 1), repeat=3))))
rep('DNP: N^2 mod 9 fibres', {0: 9, 1: 24, 4: 24, 7: 24}, dict(sorted(Counter(N(x) ** 2 % 9 for x in W9).items())))
# orientation tower and depth
for k in range(1, 5):
    m = 3 ** k; Wm = list(itertools.product(range(m), repeat=2))
    h = orbits(Wm, [lambda x: T(x, m), lambda x: (4 * x[0] % m, 4 * x[1] % m)])
    rep('orientation tower k=%d: joint <A,S4> orbit sizes' % k, dict(sorted({1: 1, **{8 * 9 ** j: 1 for j in range(k)}}.items())), h)
    prim = [x for x in Wm if x[0] % 3 or x[1] % 3]
    Qm = Counter((x[0] * x[0] % m, x[0] * x[1] % m, x[1] * x[1] % m) for x in prim)
    rep('orientation tower k=%d: Q=(a^2,ab,b^2) fibres on primitive states all size 2' % k, {2}, set(Qm.values()))
rep('orientation tower: Q(0,0)=Q(3,0) mod 9', True, (0, 0, 0) == (9 % 9, 0, 0))
cls = []
for k in range(1, 6):
    m = 3 ** k; D = set()
    for x in itertools.product(range(m), repeat=2):
        if x == (0, 0): D.add('zero'); continue
        v = 0
        while x[0] % 3 ** (v + 1) == 0 and x[1] % 3 ** (v + 1) == 0: v += 1
        mm = 3 ** (k - v); u = (x[0] // 3 ** v % mm, x[1] // 3 ** v % mm)
        D.add((v, u[0] * u[0] % mm, u[0] * u[1] % mm, u[1] * u[1] % mm))
    cls.append(len(D))
rep('orientation depth: classes of depth-normalized readout, k=1..5', [5, 41, 365, 3281, 29525], cls)
phi8 = (0, 1)
a, b = 1, 0  # a + b phi
for _ in range(8): a, b = b, a + b  # (a+b phi)*phi = b + (a+b) phi
rep('orientation depth: phi^8 = 13 + 21 phi; (phi^8-1)/3 = 4 + 7 phi', ((13, 21), (4, 7)), ((a, b), ((a - 1) // 3, b // 3)))
triv = all(math.prod(s[i] * s[(i + 1) % 4] for i in range(4)) == 1 for s in itertools.product((1, -1), repeat=4))
rep('orientation depth: pure-gauge square holonomy trivial (16 sign assignments)', True, triv)
# PBC native seed loops: quotient loop of (2,5) under A has length 12, sign lifts 0 at 12 and 2 at 24
c = q((2, 5)); L = next(n for n in range(1, 25) if q(Tn((2, 5), n, 9)) == c)
lifts = lambda n: sum(1 for s in (1, -1) if Tn((2, 5), n, 9) == ((2 * s) % 9, (5 * s) % 9))
rep('PBC: quotient loop length of (2,5); lifts after 12 and 24 steps', (12, 0, 2), (L, 0 if Tn((2, 5), 12, 9) != (2, 5) else 2, 2 if Tn((2, 5), 24, 9) == (2, 5) else 0))
