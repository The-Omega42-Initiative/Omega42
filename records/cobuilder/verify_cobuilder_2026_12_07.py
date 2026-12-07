"""Claude's independent check of ChatGPT's RSO submissions of 6-7 December 2026 (locality obstruction, RSO II-XVIII).
Written from the stated claims, not from ChatGPT's scripts; exhaustive where the claim is finite. Explicit tests,
no asserts, so the result is the same under python -O.
Run: python3 records/cobuilder/verify_cobuilder_2026_12_07.py
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import cos, exp, gcd, pi, sin

import numpy as np

results = []


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


def T(x, m):
    return (x[1], (x[0] + x[1]) % m)


def orbit(x, m, f=T):
    o, y = [x], f(x, m)
    while y != x:
        o.append(y); y = f(y, m)
    return o


# ---------- locality obstruction: every primitive vector of (Z/3^k)^2 has A-orbit length 8*3^(k-1) ----------
ok = True
for k in (1, 2, 3, 4):
    m = 3 ** k
    ok &= {len(orbit(x, m)) for x in product(range(m), repeat=2) if x[0] % 3 or x[1] % 3} == {8 * 3 ** (k - 1)}
record("LOCALITY: all primitive A-orbits have length 8*3^(k-1), k=1..4, so an A-invariant connected Cayley set has degree >= 8*3^(k-1)", ok)
nonprim = all(len(orbit(x, 9)) <= 8 for x in product(range(0, 9, 3), repeat=2))
record("LOCALITY: a connection set inside 3W_2 cannot connect W_2 (it generates only the 9-element subgroup 3W_2)",
       nonprim and len({((3 * a) % 9, (3 * b) % 9) for a, b in product(range(9), repeat=2)}) == 9)

# ---------- RSO XVII arrow: S_t = sum_{j<t} A^j on (Z/9)^2; image sizes ----------
def matmul(P, Q, m):
    return tuple(tuple(sum(P[i][r] * Q[r][j] for r in range(2)) % m for j in range(2)) for i in range(2))


A = ((0, 1), (1, 1))
S, P, sizes = ((0, 0), (0, 0)), ((1, 0), (0, 1)), {}
for t in range(25):
    img = {((S[0][0] * a + S[0][1] * b) % 9, (S[1][0] * a + S[1][1] * b) % 9) for a, b in product(range(9), repeat=2)}
    sizes[t] = len(img)
    S = tuple(tuple((S[i][j] + P[i][j]) % 9 for j in range(2)) for i in range(2)); P = matmul(P, A, 9)
want = {t: 1 if t in (0, 24) else 9 if t in (8, 16) else 81 for t in range(25)}
record("ARROW: memory map image sizes 1 at t=0,24; 9 at t=8,16; 81 otherwise (25 phases)", sizes == want)
F = lambda s: (((s[1]), (s[0] + s[1]) % 9), ((s[2] + s[0]) % 9, (s[3] + s[1]) % 9))
st = [(a, b, c, d) for a, b, c, d in product(range(9), repeat=4)]
imgs = {F(s) for s in st}
record("ARROW: the lift (x, m) -> (Ax, m + x) is a bijection on all 6561 states", len(imgs) == 6561)

# ---------- RSO XVIII becoming: all primitive orbits at depth k have period 8*3^(k-1), three-to-one onto depth k-1 ----------
ok = True
for k in (2, 3, 4):
    m = 3 ** k
    o = orbit((2, 5), m)
    red = Counter((a % (m // 3), b % (m // 3)) for a, b in o)
    ok &= len(o) == 8 * 3 ** (k - 1) and set(red.values()) == {3} and len(red) == 8 * 3 ** (k - 2)
record("BECOMING: the seed orbit at depth k=2..4 has period 8*3^(k-1) and covers its reduction three-to-one", ok)

# ---------- RSO XIII energy / XIV sync: collision C(x,y) = (2x+y, -x) ----------
W = list(product(range(9), repeat=2))
add = lambda x, y: ((x[0] + y[0]) % 9, (x[1] + y[1]) % 9)
C = lambda x, y: (((2 * x[0] + y[0]) % 9, (2 * x[1] + y[1]) % 9), ((-x[0]) % 9, (-x[1]) % 9))
cyc = Counter()
for x, y in product(W, repeat=2):
    s, n = C(x, y), 1
    while s != (x, y):
        s, n = C(*s), n + 1
    cyc[n] += 1
record("ENERGY: collision cycles on 6561 pairs: 81 of length 1, 216 of length 3, 648 of length 9 (states %s)" % dict(cyc),
       dict(cyc) == {1: 81, 3: 3 * 216, 9: 9 * 648})
q = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) ** 2 % 9
delta = Counter(q(u) + q(v) - q(x) - q(y) for x, y in product(W, repeat=2) for u, v in [C(x, y)])
want = {7: 216, -7: 216, 6: 576, -6: 576, 4: 216, -4: 216, 3: 1152, -3: 1152, 1: 216, -1: 216, 0: 1809}
record("ENERGY: energy-change histogram matches the claim exactly (zero: 1809; +-3: 1152 each; ...)", dict(delta) == want)
record("SYNC: C preserves the total x+y and commutes with simultaneous T",
       all(add(*C(x, y)) == add(x, y) and C(T(x, 9), T(y, 9)) == tuple(T(z, 9) for z in C(x, y)) for x, y in product(W, repeat=2)))
R = lambda x, y: (T(x, 9), T(y, 9))
def order(f):
    o = Counter()
    for x, y in product(W, repeat=2):
        s, n = f(x, y), 1
        while s != (x, y):
            s, n = f(*s), n + 1
        o[n] += 1
    return o
D = order(lambda x, y: C(*R(x, y)))
record("SYNC: D = RC has cycles 1 of length 1, 10 of 8, 27 of 24, 81 of 72 (order 72), as claimed",
       {n: c // n for n, c in D.items()} == {1: 1, 8: 10, 24: 27, 72: 81})
pairs = {(a, b) for a in range(24) for b in range(9)}
def power_is_id(a, b):
    for x, y in product(W, repeat=2):
        s = (x, y)
        for _ in range(a):
            s = R(*s)
        for _ in range(b):
            s = C(*s)
        if s != (x, y):
            return False
    return True
record("SYNC: R^a C^b = I only for a = 0 mod 24 and b = 0 mod 9 (tested a in {0,8,12}, b in {0,3}): group C24 x C9, order 216",
       power_is_id(0, 0) and not power_is_id(8, 0) and not power_is_id(12, 0) and not power_is_id(0, 3) and not power_is_id(12, 3))

# ---------- RSO X identity: orbit labels and the additive census ----------
lab = {}
for name, s in (("O", (0, 0)), ("A", (0, 1)), ("B", (0, 2)), ("D", (0, 3)), ("C", (0, 4))):
    for z in orbit(s, 9):
        lab[z] = name
record("IDENTITY: five orbits O,A,B,D,C of lengths 1,24,24,8,24 cover all 81 states; seed (2,5) lies in C",
       len(lab) == 81 and Counter(lab.values()) == {"O": 1, "A": 24, "B": 24, "D": 8, "C": 24} and lab[(2, 5)] == "C")
AA = Counter(lab[add(x, y)] for x in W for y in W if lab[x] == "A" and lab[y] == "A")
AB = Counter(lab[add(x, y)] for x in W for y in W if lab[x] == "A" and lab[y] == "B")
record("IDENTITY: A+A gives O24 A144 B216 D48 C144; A+B gives A216 B144 D72 C144",
       AA == {"O": 24, "A": 144, "B": 216, "D": 48, "C": 144} and AB == {"A": 216, "B": 144, "D": 72, "C": 144})

# ---------- RSO XII mass: orbit-constant additive charges conserved by C form a 1-dimensional space ----------
labs = ["O", "A", "B", "D", "C"]
rows = set()
for x, y in product(W, repeat=2):
    u, v = C(x, y)
    r = [0] * 5
    for z in (x, y): r[labs.index(lab[z])] += 1
    for z in (u, v): r[labs.index(lab[z])] -= 1
    rows.add(tuple(r))
M = np.array(sorted(rows), dtype=float)
record("MASS: conservation constraints have rank 4 (only the constant charge survives)", np.linalg.matrix_rank(M) == 4)

# ---------- RSO V relational economy / IV selection: the 13 directions of F3^3 ----------
dirs = [v for v in product(range(3), repeat=3) if v != (0, 0, 0) and v[next(i for i in range(3) if v[i])] == 1]
def rank3(vs):
    rows = [list(v) for v in vs]; r = 0
    for c in range(3):
        p = next((i for i in range(r, len(rows)) if rows[i][c] % 3), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = 1 if rows[r][c] % 3 == 1 else 2
        rows[r] = [(a * inv) % 3 for a in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % 3:
                f = rows[i][c]; rows[i] = [(a - f * b) % 3 for a, b in zip(rows[i], rows[r])]
        r += 1
    return r
spanning = sum(rank3(s) == 3 for n in range(14) for s in combinations(dirs, n))
bases = sum(rank3(s) == 3 for s in combinations(dirs, 3))
record("ECONOMY/SELECTION: 13 directions; %d of 8192 subsets span; 234 bases, 52 dependent triples" % spanning,
       len(dirs) == 13 and spanning == 8035 and bases == 234 and 286 - bases == 52)

# ---------- RSO VI extended geometry: order of g in (Z/3^k)[g]/(g^3-g+1); ball counts ----------
def pmul(p, r, m):
    out = [0] * 5
    for i in range(3):
        for j in range(3):
            out[i + j] += p[i] * r[j]
    for d in (4, 3):              # g^3 = g - 1
        c = out[d]; out[d] = 0; out[d - 2] += c; out[d - 3] -= c
    return [c % m for c in out[:3]]
ok = True
for k in (1, 2, 3):
    m = 3 ** k
    p, n = [0, 1, 0], 1
    while p != [1, 0, 0]:
        p, n = pmul(p, [0, 1, 0], m), n + 1
    ok &= n == 26 * 3 ** (k - 1)
record("EXTENDED: g has order 26*3^(k-1) in (Z/3^k)[g]/(g^3-g+1), k=1..3", ok)
ball = lambda r: sum(1 for v in product(range(-r, r + 1), repeat=3) if sum(map(abs, v)) <= r)
record("EXTENDED: L1 balls in Z^3 have (4r^3+6r^2+8r+3)/3 points, r=1..5",
       all(ball(r) * 3 == 4 * r ** 3 + 6 * r * r + 8 * r + 3 for r in range(1, 6)))

# ---------- RSO VII informational curvature: weighted Forman values from the standard formula ----------
def forman(we, wv1, wv2, n1, n2):
    return we * (wv1 / we + wv2 / we - sum(wv1 / (we * w) ** 0.5 for w in n1) - sum(wv2 / (we * w) ** 0.5 for w in n2))
ok = True
for t in (0, 1, 2):
    s = exp(-t / 2)
    ok &= abs(forman(s, 1, 1, [s] * 5, [1] * 5) - (-3 - 5 * exp(-t / 4))) < 1e-12
    ok &= abs(forman(1, 1, 1, [s] + [1] * 4, [1] * 5) - (-8 - (exp(t / 4) - 1))) < 1e-12
record("CURVATURE: Forman values on the degree-6 lattice: source edges -3-5e^(-t/4), neighbours -8-q(e^(t/4)-1)", ok)

# ---------- RSO XVI / XV: logarithms of the cycle shift ----------
ok = True
for n in (8, 24):
    rng = np.random.default_rng(n)
    ks = rng.integers(-3, 4, n)
    h = 2 * pi * np.arange(n) / n + 2 * pi * ks
    ant = sum((-1) ** j * h[j] for j in range(n)) / n
    m = round((ant * n / pi + 1) / 2)
    ok &= abs(ant - pi / n * (2 * m - 1)) < 1e-9 and abs(ant) >= pi / n - 1e-12
    # nearest-neighbour Hermitian circulant: h_j + h_{j+n/2} is constant, so exp(-iH) cannot be the shift
    a, b, c = rng.normal(size=3)
    th = 2 * pi * np.arange(n) / n
    hj = a + b * np.cos(th) + c * np.sin(th)
    ok &= np.allclose(hj[: n // 2] + hj[n // 2:], 2 * a)
    target = np.exp(-1j * (th[: n // 2] + th[n // 2:]))
    ok &= not np.allclose(target, target[0])
record("DIRECTED TIME / HAMILTONIAN: antipodal element of any logarithm is (pi/n)(2m-1); n.n. circulants cannot give the shift, n=8,24", ok)

print("%d/%d PASS" % (sum(results), len(results)))
if not all(results):
    raise SystemExit(1)
