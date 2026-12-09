"""Independent brute-force check (Claude) of CB-205 (selector variational threshold, degeneracy),
CB-206 (selector-matter response, induced interaction) CB-265 (practice oracle, by gcd counting) and CB-266 (closed answer scorer profiles). Exact integers; chosen model energies as stated."""
from itertools import product
ok = 0
def ck(c, m):
    global ok
    if not c: raise SystemExit('FAIL ' + m)
    ok += 1
pos = lambda x: max(0, x)
def U(k): m = 3**k; return m, [z for z in range(m) if z % 3 == 1]
# CB-205: E(f) = -J C(f) + lam D(f,b), C counts z with f(z) != f(p(z)); exhaustive over f for q = 3, 9
for k in (2, 3):
    m, Uk = U(k); q = len(Uk); p = {z: pow(256*z % m, -1, m) for z in Uk}
    ml, Ul = U(k-1); pl = {z: pow(256*z % ml, -1, ml) for z in Ul}
    for low in product((1, -1), repeat=len(Ul)):
        fl = dict(zip(Ul, low)); a = sum(fl[z] != fl[pl[z]] for z in Ul)
        b = {z: fl[z % ml] for z in Uk}
        Mq = (q - 1 - 3*a) // 2
        ck(sum(b[z] == b[p[z]] for z in Uk if p[z] != z) == 2*Mq, 'M equal pairs in the strict pullback')
        for J, lam in ((1, 1), (1, 2), (1, 3), (2, 3), (2, 4), (2, 5)):
            Es = []
            for sg in product((1, -1), repeat=q):
                f = dict(zip(Uk, sg))
                Es.append(-J*sum(f[z] != f[p[z]] for z in Uk) + lam*sum(f[z] != b[z] for z in Uk))
            emin = min(Es); mult = Es.count(emin)
            ck(emin == -3*J*a + Mq*min(0, lam - 2*J), 'E_min formula')
            ck(mult == (2**Mq if lam < 2*J else 3**Mq if lam == 2*J else 1), 'degeneracy 2^M / 3^M / 1')
# CB-206: one unordered nonfixed pair with occupations n1, n2
def pair_min(b1, b2, n1, n2, J, lam, g, h):
    best = None
    for f1, f2 in product((1, -1), repeat=2):
        E = -(2*J + g*(n1+n2))*(f1 != f2) + (lam - h*n1)*(f1 != b1) + (lam - h*n2)*(f2 != b2)
        best = E if best is None else min(best, E)
    return best
cases = 0
for J in (1, 2, 3):
    for lam in range(1, 9):
        for g in range(0, 5):
            for h in range(0, lam):
                d = lam - 2*J
                for b1, b2 in product((1, -1), repeat=2):
                    E = {(n1, n2): pair_min(b1, b2, n1, n2, J, lam, g, h) for n1 in (0, 1) for n2 in (0, 1)}
                    V = E[1, 1] - E[1, 0] - E[0, 1] + E[0, 0]
                    if b1 != b2:
                        ck(all(E[n] == -2*J - g*sum(n) for n in E) and V == 0, 'opposite pair: unchanged, no interaction')
                    else:
                        ck(all(E[n] == -pos(g*sum(n) + h*max(n) - d) for n in E), 'equal pair E_min formula')
                        ck(V == -pos(2*g + h - d) + 2*pos(g + h - d) - pos(-d), 'induced interaction V')
                        if h == 0 and d > 0: ck((V < 0) == (d < 2*g) and V <= 0, 'h=0: attractive iff 0<d<2g')
                        if g == 0 and d > 0: ck(V == pos(h - d), 'g=0: repulsion [h-d]+')
                    cases += 1
# CB-265: reading the first coordinate u at phase 0 and v at lag t; a_t = F(t-1) a + F(t) b mod 9,
# so the number of b solutions is gcd(F(t), 9) when consistent; counted analytically, not by enumeration
from math import gcd
F = [0, 1]
for _ in range(30): F.append(F[-1] + F[-2])
hist = {'DETERMINATE': 0, 'UNDERDETERMINED': 0, 'INCONSISTENT': 0}
for t in (1, 4, 6, 8, 12, 13):
    G = gcd(F[t] % 9, 9)
    for u in range(9):
        for v in range(9):
            sols = [b for b in range(9) if (F[t-1]*u + F[t]*b - v) % 9 == 0]
            ck(len(sols) == (G if (v - F[t-1]*u) % G == 0 else 0), 'solution count = gcd(F(t),9) when consistent')
            hist['INCONSISTENT' if not sols else 'DETERMINATE' if len(sols) == 1 else 'UNDERDETERMINED'] += 1
ck(hist == {'DETERMINATE': 243, 'UNDERDETERMINED': 63, 'INCONSISTENT': 180}, 'CB-265 histogram 243/63/180')
# CB-266 scorer: an answer is complete iff sound, covering, with the right count and status. Re-implemented:
def score(ans, sols):
    st = 'INCONSISTENT' if not sols else 'DETERMINATE' if len(sols) == 1 else 'UNDERDETERMINED'
    return set(ans['values']) <= set(sols) and set(sols) <= set(ans['values']) and ans['count'] == len(sols) and ans['status'] == st
tot = {'exact': 0, 'witness': 0, 'blanket': 0, 'wrongCount': 0}
for t in (1, 4, 6, 8, 12, 13):
    for u in range(9):
        for v in range(9):
            sols = [b for b in range(9) if (F[t-1]*u + F[t]*b - v) % 9 == 0]
            st = 'INCONSISTENT' if not sols else 'DETERMINATE' if len(sols) == 1 else 'UNDERDETERMINED'
            w = sols[:1]
            tot['exact'] += score({'values': sols, 'count': len(sols), 'status': st}, sols)
            tot['witness'] += score({'values': w, 'count': len(w), 'status': 'INCONSISTENT' if not w else 'DETERMINATE'}, sols)
            tot['blanket'] += score({'values': [], 'count': 0, 'status': 'UNVERIFIED'}, sols)
            tot['wrongCount'] += score({'values': sols, 'count': len(sols) + 1, 'status': st}, sols)
ck(tot == {'exact': 486, 'witness': 423, 'blanket': 0, 'wrongCount': 0}, 'CB-266 profile totals 486/423/0/0')
print('pair cases', cases)
print('VERIFY COBUILDER 2026-12-09 F: %d checks PASS' % ok)
