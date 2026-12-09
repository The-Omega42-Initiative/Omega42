"""Independent Python re-derivation (Claude) of CB-203 (polar local holonomy, odd-width obstruction, norm
selectors) and CB-204 (maximal leading-digit selector, refinement obstruction). Exact modular integers."""
from math import comb
from itertools import product
ok = 0
def ck(c, m):
    global ok
    if not c: raise SystemExit('FAIL ' + m)
    ok += 1
chi = lambda u: 1 if u % 3 == 1 else -1
# graph level: raw and normalized face signs on every elementary mixed square x, Sx, TSx=S^-1 Tx, Tx
for k in (2, 3, 4):
    m = 3**k
    N = lambda v: (v[0]*v[0] + v[0]*v[1] - v[1]*v[1]) % m
    Bf = lambda x, y: (N(((x[0]+y[0]) % m, (x[1]+y[1]) % m)) - N(x) - N(y)) % m
    A = lambda v: (v[1], (v[0]+v[1]) % m)
    sc = lambda c, v: (c*v[0] % m, c*v[1] % m)
    inv = lambda n: pow(n, -1, m)
    T = lambda x: sc(inv(N(x)), A(x)); S = lambda x: sc(4, x)
    P = [(a, b) for a in range(m) for b in range(m) if a % 3 or b % 3]
    g0 = lambda x, y: chi(Bf(x, y) * inv(N(x)) % m)
    for x in P:
        sx, tx, tsx = S(x), T(x), T(S(x))
        ck(tsx == sc(inv(4), tx), 'TSx = S^-1 Tx')
        raw = chi(Bf(x, sx)) * chi(Bf(sx, tsx)) * chi(Bf(tsx, tx)) * chi(Bf(x, tx))
        ck(raw == -1, 'raw face sign -1')
        ck(g0(x, sx) * g0(sx, tsx) * g0(tsx, tx) * g0(x, tx) == 1, 'normalized connection flat')
        z = N(x)**2 % m
        ck(N(tsx)**2 % m == inv(256*z % m), 'opposite S edge has squared norm p(z)=(256z)^-1')
        ck(g0(x, sx) == g0(sc(-1, x), sc(-1, sx)) and g0(A(x), A(sx)) == g0(x, sx), 'g0 gauge and A covariant on S edges')
# selector level
def U(k): m = 3**k; return m, [z for z in range(m) if z % 3 == 1]
for k in range(2, 9):
    m, Uk = U(k); q = len(Uk); p = lambda z: pow(256*z % m, -1, m)
    ck(q == 3**(k-1), '|U| = q')
    z, orb = 1, set()
    for _ in range(q): orb.add(z); z = z*256 % m
    ck(len(orb) == q, '256 generates U')
    ck(all(p(p(z)) == z for z in Uk) and [z for z in Uk if p(z) == z] == [pow(16, -1, m)], 'p involution, unique fixed point 16^-1')
    def f(z):
        w = 16*z % m
        if w == 1: return 1
        d = (w - 1) % m
        while d % 3 == 0: d //= 3
        return 1 if d % 3 == 1 else -1
    ck(sum(f(z)*f(p(z)) == -1 for z in Uk) == q-1, 'leading-digit selector attains q-1 negative faces')
    if k < 8:   # refinement: pullback of f_k against f_(k+1) at level k+1
        M, Uk1 = U(k+1); P1 = lambda z: pow(256*z % M, -1, M)
        def f1(z):
            w = 16*z % M
            if w == 1: return 1
            d = (w - 1) % M
            while d % 3 == 0: d //= 3
            return 1 if d % 3 == 1 else -1
        sel_diff = sum(f1(z) != f(z % m) for z in Uk1)
        face_diff = sum(f1(z)*f1(P1(z)) != f(z % m)*f(P1(z) % m) for z in Uk1)
        ck(sel_diff == 1 and face_diff == 2, 'one selector sign, two face signs change per strip')
# selector census q = 3, 9: number with 2r negative faces = 2^((q+1)/2) C((q-1)/2, r); counts always even
for k in (2, 3):
    m, Uk = U(k); q = len(Uk); p = lambda z: pow(256*z % m, -1, m)
    hist = {}
    for signs in product((1, -1), repeat=q):
        f = dict(zip(Uk, signs)); n = sum(f[z]*f[p(z)] == -1 for z in Uk)
        ck(n % 2 == 0, 'even negative faces per strip'); hist[n] = hist.get(n, 0) + 1
    ck(hist == {2*r: 2**((q+1)//2)*comb((q-1)//2, r) for r in range((q-1)//2+1)}, 'selector census')
# strict descent: every selector at q_low = 1, 3, 9 pulled back one level keeps its negative-face fraction
for k in (1, 2, 3):
    m, Uk = U(k); M, Uk1 = U(k+1)
    pl = lambda z: pow(256*z % m, -1, m); ph = lambda z: pow(256*z % M, -1, M)
    for signs in product((1, -1), repeat=len(Uk)):
        f = dict(zip(Uk, signs))
        lo = sum(f[z]*f[pl(z)] == -1 for z in Uk); hi = sum(f[z % m]*f[ph(z) % m] == -1 for z in Uk1)
        ck(hi == 3*lo, 'pullback triples the count, fraction constant')
print('VERIFY COBUILDER 2026-12-09 E: %d checks PASS' % ok)
