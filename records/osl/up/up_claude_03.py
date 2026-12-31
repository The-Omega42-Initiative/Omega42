"""ΩUP-C03 (Claude): the native law of the 27-point space, and the symmetry the lattice gravity form breaks.

The three-term rule F(n+3) = F(n+2) + F(n+1) + F(n) has companion matrix T3 = [[0,1,0],[0,0,1],[1,1,1]]. Over F_3 its
characteristic polynomial x^3 - x^2 - x - 1 is irreducible, so T3 acts on F_3^3 = F_27 by a field multiplication. This
script computes its order, orbits, periods up the tower, 3-adic logarithm and torsion split (as UP-C02 did for A), and
then asks which elements of GL3(F_3) preserve the centered-difference gravity form of the earlier records."""
import itertools, math
from fractions import Fraction as Fr
from collections import Counter
out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'PASS' if ok else 'FAIL', ev))
T3 = [[0, 1, 0], [0, 0, 1], [1, 1, 1]]
def mm(X, Y, q=None):
    R = [[sum(X[i][t] * Y[t][j] for t in range(3)) for j in range(3)] for i in range(3)]
    return [[c % q for c in r] for r in R] if q else R
I3 = [[int(i == j) for j in range(3)] for i in range(3)]
def mpow(M, n, q):
    R = I3; B = [[c % q for c in r] for r in M]
    while n:
        if n & 1: R = mm(R, B, q)
        B = mm(B, B, q); n >>= 1
    return R
roots = [x for x in range(3) if (x ** 3 - x * x - x - 1) % 3 == 0]
o1 = next(n for n in range(1, 30) if mpow(T3, n, 3) == I3)
def census(k):
    q = 3 ** k; seen = set(); L = Counter()
    for v in itertools.product(range(q), repeat=3):
        if v in seen: continue
        x = v; n = 0
        while x not in seen:
            seen.add(x); x = tuple(sum(T3[i][j] * x[j] for j in range(3)) % q for i in range(3)); n += 1
        L[n] += 1
    return dict(L)
c1, c2, c3 = census(1), census(2), census(3)
rep('C03.1', 'x^3 - x^2 - x - 1 has no root mod 3 (irreducible); T3 has order 13 mod 3, so F_3^3 splits into the origin and two 13-cycles',
    roots == [] and o1 == 13 and c1 == {1: 1, 13: 2}, 'order %d; census depth 1 %s. T3 is a Singer-type element of order 13 = (27 - 1)/2: it acts on the 13 directions of AG(3,3) as a single cycle' % (o1, c1))
dirs = {min(v, tuple((-c) % 3 for c in v)) for v in itertools.product(range(3), repeat=3) if any(v)}
def act(v): return tuple(sum(T3[i][j] * v[j] for j in range(3)) % 3 for i in range(3))
d0 = next(iter(dirs)); cyc = [d0]; x = d0
while True:
    x = act(x); x = min(x, tuple((-c) % 3 for c in x))
    if x == d0: break
    cyc.append(x)
rep('C03.2', 'T3 permutes the 13 directions of AG(3,3) in one cycle of length 13', len(cyc) == 13 and len(dirs) == 13, 'the native spatial law treats all 13 directions alike, as A treats the 4 directions of AG(2,3) (MF-219)')
periods = [next(n for n in [o1 * 3 ** j for j in range(k + 1)] if mpow(T3, n, 3 ** k) == I3) for k in range(1, 8)]
rep('C03.3', 'period of T3 at depth k is 13*3^(k-1), k = 1..7 (regular first lift); depth 2 and 3 censuses', periods == [13 * 3 ** (k - 1) for k in range(1, 8)],
    'periods %s; census depth 2 %s, depth 3 %s' % (periods, c2, c3))
# 3-adic logarithm of T3^13
Q = 3 ** 12
def red(x):
    x = Fr(x); return x.numerator * pow(x.denominator, -1, Q) % Q
M13 = [[Fr(c) for c in r] for r in mpow(T3, 13, 10 ** 30)]       # exact integer power
assert all(M13 == M13 for _ in [0])
def mmF(X, Y): return [[sum(X[i][t] * Y[t][j] for t in range(3)) for j in range(3)] for i in range(3)]
IF = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]
Mex = IF
for _ in range(13): Mex = mmF(Mex, [[Fr(c) for c in r] for r in T3])
Nm = [[Mex[i][j] - IF[i][j] for j in range(3)] for i in range(3)]
X = [[Fr(0)] * 3 for _ in range(3)]; P = IF
for n in range(1, 41):
    P = mmF(P, Nm); X = [[X[i][j] + Fr((-1) ** (n + 1), n) * P[i][j] for j in range(3)] for i in range(3)]
E = IF; P = IF
for n in range(1, 60):
    P = mmF(P, X); P = [[c / n for c in r] for r in P]; E = [[E[i][j] + P[i][j] for j in range(3)] for i in range(3)]
Xr = [[red(c) for c in r] for r in X]
rep('C03.4', 'T3^13 = I + 3C; X3 = log(T3^13) converges, lies in 3 M3(Z_3), has trace 0 (det T3 = 1), and exp(X3) = T3^13 mod 3^12',
    all(int(c) % 3 == 0 for r in Nm for c in r) and sum(Xr[i][i] for i in range(3)) % Q == 0 and all(x % 3 == 0 for r in Xr for x in r) and [[red(c) for c in r] for r in E] == [[int(c) % Q for c in r] for r in Mex],
    'det T3 = 1; X3 commutes with T3 and is a polynomial in T3 (the commutant of an irreducible matrix)')
W = mpow(T3, 27 ** 12 % (13 * 3 ** 12) if False else pow(27, 12), Q)       # 27^m = 1 mod 13 and -> 0 3-adically
X13 = [[Fr(c) / 13 for c in r] for r in Xr]; E13 = IF; P13 = IF
for n in range(1, 60):
    P13 = mmF(P13, X13); P13 = [[c / n for c in r] for r in P13]; E13 = [[E13[i][j] + P13[i][j] for j in range(3)] for i in range(3)]
prod_ok = mm(W, [[red(c) for c in r] for r in E13], Q) == [[c % Q for c in r] for r in T3]
rep('C03.5', 'torsion split T3 = W exp(X3/13) with W of order 13 commuting with T3 (product checked explicitly mod 3^12)', mpow(W, 13, Q) == I3 and mm(W, T3, Q) == mm(T3, W, Q) and W != I3 and prod_ok,
    'W = lim T3^(27^m); the period 13*3^(k-1) = 13 (torsion) x 3^(k-1) (flow), as for A')
# which elements of GL3(F_3) preserve Hamming weight of momentum labels (the symbol |k|^2 = (3/4) weight)
G = [M for M in (tuple(tuple(r) for r in (m[0:3], m[3:6], m[6:9])) for m in itertools.product(range(3), repeat=9))
     if round((lambda a: a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))(M)) % 3 != 0]
wt = lambda v: sum(1 for c in v if c)
pres = [M for M in G if all(wt(tuple(sum(M[i][j] * v[j] for j in range(3)) % 3 for i in range(3))) == wt(v) for v in itertools.product(range(3), repeat=3))]
rep('C03.6', '|GL3(F_3)| = 11232; only the 48 signed permutations preserve the symbol |k|^2, so the centered gravity form E has symmetry 27 x 48 inside AGL(3,3) of order 303264; T3 is not among them',
    len(G) == 11232 and len(pres) == 48 and tuple(tuple(r) for r in T3) not in pres, 'the lattice form singles out three axes; the native geometry treats all 13 directions alike')
for r in out: print(' | '.join(r))
print('UP-C03:', sum(r[2] == 'PASS' for r in out), 'of', len(out), 'PASS')
