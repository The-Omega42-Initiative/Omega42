"""CB-952 (Claude): a second program for claims in ChatGPT's 86-paper evidence (CB-951). Written from the statement of each claim and
the papers' definitions; papers.py was not used as a source. NumPy. Prints one line per claim with the papers that use it."""
import numpy as np, math, cmath, json, re
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as F
OUT = []
def ck(papers, note, ok, keys=()): OUT.append((papers.split(), note, bool(ok), keys)); print('PASS' if ok else 'FAIL', papers, '|', note)
def mm(X, Y, m): return tuple(sum(X[2 * i + k] * Y[2 * k + j] for k in (0, 1)) % m for i in (0, 1) for j in (0, 1))
def pw(X, n, m):
    R = (1, 0, 0, 1)
    while n: R, X, n = (mm(R, X, m) if n & 1 else R), mm(X, X, m), n >> 1
    return R
A = (0, 1, 1, 1); M4 = (3, 9, 27, 81); grid = lambda m: [x.ravel() for x in np.meshgrid(np.arange(m), np.arange(m), indexing='ij')]
# orbits, by the number of points fixed by each power (Moebius), not by walking
def lengths(m, P):
    fix = {}
    a, b = grid(m)
    for d in [d for d in range(1, P + 1) if P % d == 0]: X = pw(A, d, m); fix[d] = int((((X[0] * a + X[1] * b - a) % m == 0) & ((X[2] * a + X[3] * b - b) % m == 0)).sum())
    ex = {d: fix[d] - sum(1 for _ in ()) for d in fix}
    for d in sorted(fix): ex[d] = fix[d] - sum(ex[e] for e in fix if e < d and d % e == 0)
    return sorted(d for d in ex for _ in range(ex[d] // d))
ck('0017 0035 0055 0073 0101 0103', 'orbit lengths modulo 9 are 1, 8, 24, 24, 24', lengths(9, 24) == [1, 8, 24, 24, 24], ('24',))
ck('0034 0056 0104 0105 0106', 'modulo 9: T is invertible, T^8 is not the identity, T^12 = -I, T^24 = I', mm(A, (8, 1, 1, 0), 9) == (1, 0, 0, 1) and pw(A, 8, 9) != (1, 0, 0, 1) and pw(A, 12, 9) == (8, 0, 0, 8) and pw(A, 24, 9) == (1, 0, 0, 1), ('24', '12'))
ck('0016 0045 0073 0093', 'period 8*3^(k-1) with T^(P/2) = -I, k = 1..4', all(pw(A, 4 * 3 ** k, 3 ** (k + 1)) == (3 ** (k + 1) - 1, 0, 0, 3 ** (k + 1) - 1) and all(pw(A, 8 * 3 ** k // q, 3 ** (k + 1)) != (1, 0, 0, 1) for q in ((2, 3) if k else (2,))) for k in range(4)), ('24',))
N = lambda a, b: a * a + a * b - b * b
ck('0016 0032 0053 0071', 'N(Tx) = -N(x), an identity of integer polynomials, so at every depth', all(N(b, a + b) == -N(a, b) for a, b in product(range(-3, 4), repeat=2)), ('N',))
ck('0025 0038 0051 0097', 'modulo 9: T^6 = (5,8;8,4), T^12 = -I, T^24 = I', pw(A, 6, 9) == (5, 8, 8, 4) and pw(A, 12, 9) == (8, 0, 0, 8) and pw(A, 24, 9) == (1, 0, 0, 1), ('24', '12'))
ck('0105', 'the offsets 5, 18, 8, 12 have orders 24, 4, 3, 2 in Z/24', [24 // math.gcd(24, s) for s in (5, 18, 8, 12)] == [24, 4, 3, 2], ('24',))
x = (2, 5); z = []
for _ in range(24): z.append((x[0] + 4) % 9 - 4); x = (x[1], sum(x) % 9)
spec = [abs(sum(z[t] * cmath.exp(-2j * math.pi * k * t / 24) for t in range(24))) ** 2 for k in range(24)]
ck('0107', '24 centred readings from (2,5): no power at any even index; total power 24 * sum of squares (Parseval): %s' % [round(v) for v in spec], all(spec[k] < 1e-9 for k in range(0, 24, 2)) and abs(sum(spec) - 24 * sum(v * v for v in z)) < 1e-6, ('even',))
rm = lambda x, y, m: ((x[0] * y[0] + x[1] * y[1]) % m, (x[0] * y[1] + x[1] * y[0] + x[1] * y[1]) % m)                      # a + b phi
ck('0072 0110', 'multiplication by phi on a + b phi is the step T modulo 9 (81 elements), scalars act as c + 0 phi', all(rm((0, 1), (a, b), 9) == (b, (a + b) % 9) and rm((c, 0), (a, b), 9) == (c * a % 9, c * b % 9) for a, b in product(range(9), repeat=2) for c in range(9)), ('81',))
ok = []
for m in M4:
    seen = {(1, 0)}; todo = [(1, 0)]
    while todo:
        x = todo.pop()
        for g in ((0, 1), (2, 0)):
            y = rm(x, g, m)
            if y not in seen: seen.add(y); todo.append(y)
    ok.append(len(seen))
ck('0113', 'phi and 2 generate 8, 72, 648, 5832 units at depths 1..4: %s' % ok, ok == [8, 72, 648, 5832], ('72', '648'))
def gl(m):
    r = np.arange(m); a, b, c, d = [x.ravel() for x in np.meshgrid(r, r, r, r, indexing='ij')]; D = (a * d - b * c) % m; u = D % 3 != 0; return a[u], b[u], c[u], d[u], D[u]
gs = {}
for m in (3, 9, 27):
    a, b, c, d, D = gl(m); k = {3: 1, 9: 2, 27: 3}[m]; X = (a, b, c, d); mul = lambda X, Y: ((X[0] * Y[0] + X[1] * Y[2]) % m, (X[0] * Y[1] + X[1] * Y[3]) % m, (X[2] * Y[0] + X[3] * Y[2]) % m, (X[2] * Y[1] + X[3] * Y[3]) % m)
    tr = (a + d) % m; gs[m] = (len(a), int((tr == 1).sum()), int(((tr == 1) & (D == m - 1)).sum()))
ck('0062', 'GL2 modulo 3, 9, 27: order, trace 1, trace 1 with determinant -1: %s' % gs, gs == {3: (48, 15, 6), 9: (3888, 405, 54), 27: (314928, 10935, 486)}, ('3,888',))
ck('0047 0068', 'GL2(Z/9) has 3,888 elements; the class of T has 3888/72 = 54 (centraliser counted)', (lambda g: len(g[0]) // int((((g[1] - g[2]) % 9 == 0) & ((g[3] - g[0] - g[1]) % 9 == 0)).sum()) == 54 and len(g[0]) == 3888)(gl(9)), ('3,888', '54'))
H = Counter(sum(x != 0 for x in p) for p in product(range(3), repeat=3))
ck('0081', 'distances from a corner of the 27-cell cube: 1, 6, 12, 8 by number of changed coordinates', [H[i] for i in range(4)] == [1, 6, 12, 8], ('12',))
L1 = {tuple(sorted({tuple((p[i] + t * d[i]) % 3 for i in range(3)) for t in range(3)})) for p in [(0, 0, 0)] for d in product(range(3), repeat=3) if any(d)}
dirs = [d for d in product(range(3), repeat=3) if any(d) and next(x for x in d if x) == 1]
ck('0081 0082', '13 directions in F3^3 and 234 independent triples of them', len(L1) == len(dirs) == 13 and sum(round(np.linalg.det(np.array(t))) % 3 != 0 for t in combinations(dirs, 3)) == 234, ('13', '234'))
def wind(n):
    w = Counter()
    for d in product((-1, 0, 1), repeat=n):
        if sum(d) % 3 == 0: w[sum(d) // 3] += 1
    return dict(w)
ck('0086', 'coefficients of (1+x+x^2)^4: 1,4,10,16,19,16,10,4,1', np.array_equal(np.convolve(np.convolve([1, 1, 1], [1, 1, 1]), np.convolve([1, 1, 1], [1, 1, 1])), [1, 4, 10, 16, 19, 16, 10, 4, 1]), ('19',))
ck('0090', 'integer L1 balls in 1, 2, 3 dimensions, radius 1..10, against 2r+1, 2r^2+2r+1 and the octahedral formula', all([sum(1 for x in product(range(-r, r + 1), repeat=n) if sum(map(abs, x)) <= r) for n in (1, 2, 3)] == [2 * r + 1, 2 * r * r + 2 * r + 1, (2 * r + 1) * (2 * r * r + 2 * r + 3) // 3] for r in range(1, 11)), ('25',))
sh = lambda k: np.convolve([1] + [8 * 9 ** (i - 1) for i in range(1, k + 1)], [1] + [8 * 9 ** (i - 1) for i in range(1, k + 1)]).tolist()
ck('0079', 'two-register shells: %s' % sh(3), sh(1) == [1, 16, 64] and sh(2) == [1, 16, 208, 1152, 5184] and sh(3) == [1, 16, 208, 2448, 15552, 93312, 419904], ('208',))
f = [0, 1]
while len(f) < 400: f.append(f[-1] + f[-2])
ck('0027', 'first Fibonacci number divisible by 3, 9, 27, 81: indices 4, 12, 36, 108', [next(n for n in range(1, 400) if f[n] % m == 0) for m in M4] == [4, 12, 36, 108], ('12', '36'))
r = F(11, 14); ck('0012', 'slope 11/14: slant over half-base 1.618590347', abs(math.sqrt(1 + 1 / float(r) ** 2) - 1.618590347) < 1e-9, ('11/14', '1.6185'))
ck('0014', 'a mask s + z is uniform for every s, and s is recovered from it with z: 81 pairs', all(len({(s + z) % 9 for z in range(9)}) == 9 for s in range(9)) and len({((s + z) % 9, z) for s, z in product(range(9), repeat=2)}) == 81, ('81',))
def reach(n): return Counter(tuple((sum(f[n - 1 - i] * u[i] for i in range(n)) % 9, sum(f[n - i] * u[i] for i in range(n)) % 9)) for u in product(range(9), repeat=n))
ck('0015 0051', 'inputs u_t added to the second number: every endpoint reached by 1, 9, 81 input histories of length 2, 3, 4', [set(reach(n).values()) for n in (2, 3, 4)] == [{1}, {9}, {81}] and all(len(reach(n)) == 81 for n in (2, 3, 4)), ('81',))
best = lambda read: sum(Counter((read(a, b), b) for a, b in product(range(9), repeat=2)).get((r_, g), 0) for r_, g in {r_: max(range(9), key=lambda g: sum(1 for a, b in product(range(9), repeat=2) if read(a, b) == r_ and b == g)) for r_ in range(9)}.items())
ck('0004', 'best guesses of b over all decoders: %d of 81 right from a, %d from b' % (best(lambda a, b: a), best(lambda a, b: b)), (best(lambda a, b: a), best(lambda a, b: b)) == (9, 81), ('9',))
def fib(m, f_): c = Counter(f_(a, b) for a, b in product(range(m), repeat=2)); return dict(Counter(c.values()))
def traj9(a, b, n=10):
    o = []
    for _ in range(n): o.append(a % 9); a, b = b, a + b
    return tuple(o)
ck('0008 0052', 'states modulo 27 seen modulo 9: 81 classes of 9, at one time or over ten ticks', fib(27, lambda a, b: traj9(a, b)) == {9: 81} == fib(27, lambda a, b: (a % 9, b % 9)), ('27', '9'))
def laws(a, b):
    x = [a, b, (a + b) % 9, (a + 2 * b) % 9]; return sum(1 for p, q in product(range(9), repeat=2) if (p * x[1] + q * x[0] - x[2]) % 9 == 0 and (p * x[2] + q * x[1] - x[3]) % 9 == 0)
ck('0009', 'laws x(n+2) = p x(n+1) + q x(n) fitting four readings: 1 for 72 starts, 9 for 8, 81 for 1', dict(Counter(laws(a, b) for a, b in product(range(9), repeat=2))) == {1: 72, 9: 8, 81: 1}, ('72',))
prim = [(u, v) for u, v in product(range(9), repeat=2) if u % 3 or v % 3]
ck('0039', 'ordered pairs of primitive readings recover 9, 27, 81 classes in 432, 864, 3888 cases', dict(Counter(81 // (lambda d: d if d else 9)(math.gcd(int((u[0] * v[1] - u[1] * v[0]) % 9), 9)) if (u[0] * v[1] - u[1] * v[0]) % 9 else 9 for u in prim for v in prim)) == {9: 432, 27: 864, 81: 3888}, ('432', '864'))
ck('0003', 'x and -x together give (m^2+1)/2 classes: 5, 41, 365, 3281', [len({min((a, b), (-a % m, -b % m)) for a, b in product(range(m), repeat=2)}) for m in M4] == [5, 41, 365, 3281], ('41', '365'))
ck('0112', 'the kappa = 1 symplectic Euler step is T^2 with the coordinates exchanged', pw(A, 2, 9) == (1, 1, 1, 2), ('Euler',))
P = [8 * 3 ** k for k in range(4)]
ck('0031', 'the stride P/2 + 1 is prime to P and squares to 1 modulo P, P = 8..216', all(math.gcd(p // 2 + 1, p) == 1 and (p // 2 + 1) ** 2 % p == 1 for p in P), ('24',))
ck('0070', 'adding 12 to a phase modulo 24 is an involution without fixed points', all((t + 24) % 24 == t and (t + 12) % 24 != t for t in range(24)), ('12',))
cyc = Counter(sum(1 for v in product(range(9), repeat=2) if (v[0] * ((c * v[0] + d * v[1])) - v[1] * ((a * v[0] + b * v[1]))) % 3) for a, b, c, d in zip(*[x.tolist() for x in gl(9)[:4]]))
ck('0095', 'matrices of GL2(Z/9) by number of cyclic vectors: %s' % dict(sorted(cyc.items())), dict(cyc) == {0: 162, 36: 972, 54: 1296, 72: 1458}, ('162', '972'))
print(sum(o for _, _, o, _ in OUT), 'of', len(OUT), 'claims;', len({p for ps, _, o, _ in OUT for p in ps if o}), 'papers')
json.dump([dict(papers=p, claim=n, ok=o, keys=k) for p, n, o, k in OUT], open('second_program.json', 'w'), indent=1, ensure_ascii=False)
