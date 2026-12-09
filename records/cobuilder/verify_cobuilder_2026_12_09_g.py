"""Independent checks (Claude) of the mathematical bases quoted in ChatGPT's Lexicon of Existence examples (CB-268)
and of the two exact statements in heritage mining note 1 (CB-273). Exact integers; standard library only."""
from itertools import product
ok = 0
def ck(c, m):
    global ok
    if not c: raise SystemExit('FAIL ' + m)
    ok += 1
m = 9
mul = lambda X, Y: tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) % m for j in range(2)) for i in range(2))
A, I = ((0, 1), (1, 1)), ((1, 0), (0, 1))
def mpow(X, n):
    R = I
    for _ in range(n): R = mul(R, X)
    return R
step = lambda s: (s[1], (s[0] + s[1]) % m)
S81 = list(product(range(9), repeat=2))
# Zero: the Still Point
ck(step((0, 0)) == (0, 0) and sum(step(s) == s for s in S81) == 1, 'Zero: (0,0) is the only fixed state')
# Time: period of (0,1) modulo 3^k is 8*3^(k-1)
for k in range(1, 6):
    q = 3**k; s, n = ((1, 1)), 1
    while s != (0, 1): s, n = (s[1], (s[0]+s[1]) % q), n + 1
    ck(n == 8*3**(k-1), 'Time: period 8*3^(k-1) at depth %d' % k)
# Death: A^12 = -I, A^24 = I
ck(mpow(A, 12) == ((8, 0), (0, 8)) and mpow(A, 24) == I, 'Death: A^12 = -I, A^24 = I modulo 9')
# Memory: (1/24) sum of the 24 powers of the permutation U on functions of the 81 states projects onto invariant
# functions; its rank is the number of orbits, 5 (every orbit length divides 24)
orbit_id, seen, n_orb = {}, set(), 0
for s in S81:
    if s in seen: continue
    x = s
    while x not in seen: seen.add(x); orbit_id[x] = n_orb; x = step(x)
    n_orb += 1
ck(n_orb == 5, 'Memory: five orbits')
lengths = {}
for s in S81: lengths[orbit_id[s]] = lengths.get(orbit_id[s], 0) + 1
ck(all(24 % L == 0 for L in lengths.values()), 'Memory: every orbit length divides 24, so the 24-step average is the orbit average')
ck(sorted(lengths.values()) == [1, 8, 24, 24, 24], 'Memory: rank 5 projection (orbit sizes 1, 8, 24, 24, 24)')
# Love: x x^T = (-x)(-x)^T for every state
ck(all(((a*a) % 9, (a*b) % 9, (b*b) % 9) == (((-a)*(-a)) % 9, ((-a)*(-b)) % 9, ((-b)*(-b)) % 9) for a, b in S81), 'Love: antipodal states share x x^T')
# Infinity: 9^k states at depth k
ck(all(len(list(product(range(3**k), repeat=2))) == 9**k for k in range(1, 4)), 'Infinity: 9^k states at depth k')
# Heritage note 1, avenue H1: time reversal exists only with the half turn. No R in GL2(Z/9) has R A R^-1 = A^-1
# (traces 1 and -1 differ), but the involution R(a,b) = (a, a-b) has R A R^-1 = -A^-1 = A^11.
Ainv = mpow(A, 23); neg = lambda X: tuple(tuple((-x) % m for x in r) for r in X)
R = ((1, 0), (1, 8))
ck(mul(R, R) == I and mul(mul(R, A), R) == neg(Ainv) == mpow(A, 11), 'H1: R A R = -A^-1 = A^11')
units3 = [((a, b), (c, d)) for a, b, c, d in product(range(9), repeat=4) if (a*d - b*c) % 3]
ck(not any(mul(X, A) == mul(Ainv, X) for X in units3), 'H1: no R with R A R^-1 = A^-1')
ck(sum(1 for X in units3 if mul(X, X) == I and mul(X, A) == mul(neg(Ainv), X)) == 12, 'H1: 12 such involutions')
# Heritage note 1, avenue H2: the 36 pairs of units ("6 x 6 seed matrix") are exactly half of each 24-orbit, in the
# rhythm unit, unit, non-unit, non-unit, because F(n) = 0 mod 3 exactly when 4 | n.
U = {1, 2, 4, 5, 7, 8}; S36 = {(a, b) for a in U for b in U}
ck(len(S36) == 36, 'H2: 36 unit pairs')
per_orbit = {}
for s in S36: per_orbit[orbit_id[s]] = per_orbit.get(orbit_id[s], 0) + 1
ck(sorted(per_orbit.values()) == [12, 12, 12] and all(lengths[o] == 24 for o in per_orbit), 'H2: 12 unit pairs in each 24-orbit')
s, pat = (2, 5), ''
for _ in range(24): pat += 'U' if s in S36 else '.'; s = step(s)
ck(pat == 'UU..' * 6, 'H2: rhythm UU.. along the canonical orbit')
F = [0, 1]
for _ in range(60): F.append(F[-1] + F[-2])
ck(all((F[n] % 3 == 0) == (n % 4 == 0) for n in range(61)), 'H2: F(n) = 0 mod 3 iff 4 | n')
print('VERIFY COBUILDER 2026-12-09 G: %d checks PASS' % ok)
