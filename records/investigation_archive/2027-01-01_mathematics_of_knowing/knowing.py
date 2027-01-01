"""The Mathematics of Knowing (OMEGA42-P0118): every number in the paper, exact. Standard library and NumPy.
A reading is a function on a finite set of states. 'joint' counts the classes two readings separate together; 'shared'
counts the classes of the finest fact each can know alone (the connected components of their two partitions)."""
import numpy as np, math, random
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter, defaultdict
OK = []
def ck(s, ok): OK.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + s)
def joint(f, g): return len(set(zip(f, g)))
def shared(f, g):
    par = {}
    def find(x):
        while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
        return x
    for x, y in set(zip(f, g)): par[find(('f', x))] = find(('g', y))
    return len({find(x) for x in list(par)})
H = lambda c: -sum(F(n, sum(c)) * 1.0 * math.log2(n / sum(c)) for n in c)
ent = lambda *f: H(list(Counter(zip(*f)).values()))

# 1. The limits of observation
S = list(product(range(9), repeat=2)); a = [s[0] for s in S]
cen = Counter(joint(a, [(u * x + v * y) % 9 for x, y in S]) for u, v in S)
ck('81 linear second readings after a: %s (copies 9, partial 18, complete 54)' % dict(cen), cen == {9: 9, 27: 18, 81: 54})
g3 = [(x + 3 * y) % 9 for x, y in S]; b = [s[1] for s in S]
known = lambda fact, *f: len(set(zip(*f))) == len(set(zip(*f, fact)))
ck('a and a+3b settle b mod 3 and do not settle b', known([y % 3 for y in b], a, g3) and not known(b, a, g3))

# 2. The phase census of X-OBS-02, by the difference of each ambiguous pair (not by re-reading all states)
m = 243; row = []; u, v = 1, 0
for _ in range(648): row.append((u, v)); u, v = v, (u + v) % m
A, B = np.meshgrid(np.arange(m), np.arange(m), indexing='ij'); A, B = A.ravel(), B.ravel()
rd = lambda t, i=slice(None): (row[t][0] * A[i] + row[t][1] * B[i]) % m % 7
key = np.zeros(m * m, np.int64)
for t in (141, 155, 211, 282, 338, 409): key = key * 7 + rd(t)
o = np.argsort(key, kind='stable'); same = np.flatnonzero(np.diff(key[o]) == 0); p, q = o[same], o[same + 1]
sep = np.array([int((rd(t, p) != rd(t, q)).sum()) for t in range(648)])
ck('59,049 states, %d classes, %d ambiguous pairs; phases separating 0,1,4,6,8 pairs: %s' % (len(np.unique(key)), len(p), sorted(Counter(sep.tolist()).items())),
   len(np.unique(key)) == 59041 and len(p) == 8 and Counter(sep.tolist()) == {0: 12, 1: 4, 4: 98, 6: 88, 8: 446} and sep[1] == 8)
pick = [int(t) for t in np.flatnonzero(sep == 4)][:1][0]; r = rd(pick); left = [(int(x), int(y)) for x, y in zip(p, q) if r[x] == r[y]]
ck('phase %d separates 4 of the 8 pairs, yet a fact that differs on a remaining pair stays open' % pick, len(left) == 4)

# 3. Memory: what a law keeps
def images(M, m, n):
    s = {(x, y) for x in range(m) for y in range(m)}; out = [len(s)]
    for _ in range(n): s = {((M[0] * x + M[1] * y) % m, (M[2] * x + M[3] * y) % m) for x, y in s}; out.append(len(s))
    return out
ck('distinct pasts still told apart, steps 0 to 4: Fibonacci %s; (a,b)->(b,3a+b) %s; (a,b)->(b,3a) %s; reset %s' % (images((0, 1, 1, 1), 9, 4), images((0, 1, 3, 1), 9, 4), images((0, 1, 3, 0), 9, 4), images((0, 0, 0, 0), 9, 4)),
   images((0, 1, 1, 1), 9, 12)[-1] == 81 and images((0, 1, 3, 1), 9, 4) == [81, 27, 9, 9, 9] and images((0, 1, 3, 0), 9, 4) == [81, 27, 9, 3, 1])

# 4. Witnesses
ck('separation and independence are different: I(a;a+3b) = log2 3 > 0 and it refines; an unrelated coin is independent and settles nothing',
   abs(ent(a) + ent(g3) - ent(a, g3) - math.log2(3)) < 1e-12 and joint(a, g3) == 27 and abs(ent(a) + ent(b) - ent(a, b)) < 1e-12)
p8, q8 = F(4, 5), F(1, 5); lr = lambda n, c: (c * p8 + (1 - c) * p8 ** n) / (c * q8 + (1 - c) * q8 ** n); post = lambda r: r / (1 + r)
ck('three reports at even odds: independent 64/65, copies 4/5', post(lr(3, F(0))) == F(64, 65) and post(lr(3, F(1))) == F(4, 5))
for c in (F(1, 100), F(1, 10)):
    L = [lr(n, c) for n in range(1, 400)]; n = max(range(len(L)), key=L.__getitem__) + 1
    print('     chance %s of one common source: odds n=1 %.2f, 3 %.2f, 5 %.2f; best n=%d odds %.2f posterior %.4f; n=20 %.2f; n=50 %.3f; limit 4' % (c, L[0], L[2], L[4], n, L[n - 1], post(L[n - 1]), L[19], L[49]))
    ck('  after the best number, every further agreeing witness lowers the odds, and they tend to 4', all(L[i + 1] < L[i] for i in range(n - 1, 398)) and abs(L[-1] - 4) < 1e-6 and min(L) >= 4)

# 5. Shared reality: joint x shared = product of the two resolutions, for every pair of linear readings
bad = n = 0
for mm in (3, 9):
    T = list(product(range(mm), repeat=2)); R = {uv: [(uv[0] * x + uv[1] * y) % mm for x, y in T] for uv in T}
    for f, g in combinations(R, 2): n += 1; bad += joint(R[f], R[g]) * shared(R[f], R[g]) != len(set(R[f])) * len(set(R[g]))
ck('joint x shared = r1 x r2 for all %d pairs of linear readings modulo 3 and 9' % n, not bad)
line = {}
for uv in S:
    if uv[0] % 3 or uv[1] % 3: line.setdefault(min(((c * uv[0]) % 9, (c * uv[1]) % 9) for c in (1, 2, 4, 5, 7, 8)), 1)
V = [[(u * x + w * y) % 9 for x, y in S] for u, w in line]; C = Counter((joint(f, g), shared(f, g)) for f, g in combinations(V, 2))
ck('%d viewpoints, %d pairs: %s' % (len(V), sum(C.values()), dict(C)), len(V) == 12 and C == {(81, 1): 54, (27, 3): 12})
fib = [0, 1]
while len(fib) < 2000: fib.append(fib[-1] + fib[-2])
def v3(x):
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
ok, cnt = True, 0
for k in range(1, 5):
    mm = 3 ** k; P = 8 * 3 ** (k - 1); T = list(product(range(mm), repeat=2)); f = [x for x, _ in T]
    for gap in range(1, P):
        g = [(fib[gap - 1] * x + fib[gap] * y) % mm for x, y in T]; s = 3 ** min(k, v3(gap) + 1) if gap % 4 == 0 else 1; cnt += 1
        ok &= shared(f, g) == s and joint(f, g) == 9 ** k // s
ck('two glimpses g ticks apart share 3^min(k, v3(g)+1) classes if 4 | g and 1 otherwise: all %d gaps, depths 1 to 4' % cnt, ok)
ck('v3(F_g) = v3(g)+1 when 4 | g, else 0, for g = 1..1999', all(v3(fib[g]) == (v3(g) + 1 if g % 4 == 0 else 0) for g in range(1, 2000)))
ck('problem 01: gaps 1, 4, 12 give joint 81, 27, 9 and shared 1, 3, 9', [(joint(a, [(fib[g - 1] * x + fib[g] * y) % 9 for x, y in S]), shared(a, [(fib[g - 1] * x + fib[g] * y) % 9 for x, y in S])) for g in (1, 4, 12)] == [(81, 1), (27, 3), (9, 9)])
# general readings: shared <= mutual information, and strictly less is common
f, g = [0, 0, 1, 1, 2], [0, 1, 1, 2, 2]; I = ent(f) + ent(g) - ent(f, g)
ck('a pair of non-linear readings on five states: mutual information %.4f bits, shared classes %d' % (I, shared(f, g)), shared(f, g) == 1 and I > .5)
rng = random.Random(42); viol = eq = 0
for _ in range(20000):
    N = rng.randint(3, 12); f = [rng.randrange(4) for _ in range(N)]; g = [rng.randrange(4) for _ in range(N)]
    par = {}; 
    def find(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for x, y in zip(f, g): par[find(('f', x))] = find(('g', y))
    c = [find(('f', x)) for x in f]; d = ent(f) + ent(g) - ent(f, g) - ent(c); viol += d < -1e-9; eq += abs(d) < 1e-9
ck('20,000 random pairs of readings: shared information never exceeds mutual information (equality in %d)' % eq, viol == 0 and 0 < eq < 20000)

# 6. The boundary: no single set of states for the quantum case
poss = [(h, t, x, y) for h, t, x, y in product((0, 1), repeat=4)]   # r1 (1=tails), r2 (1=up), x (1=obar), y (1=o)
free = [s for s in poss if not (s[2] and not s[1]) and not (not s[0] and s[1]) and not (s[0] and s[3])]
ck('with P(obar,d) = P(h,u) = P(t,o) = 0 no common state gives (obar,o); quantum theory gives 1/12', not any(s[2] and s[3] for s in free))
psi = np.array([1, 0, 1, 1]) / math.sqrt(3); mi = np.array([1, -1]) / math.sqrt(2); ck('|<minus,minus|psi>|^2 = 1/12', abs((np.kron(mi, mi) @ psi) ** 2 - 1 / 12) < 1e-15)
print('%d of %d' % (sum(OK), len(OK)))
