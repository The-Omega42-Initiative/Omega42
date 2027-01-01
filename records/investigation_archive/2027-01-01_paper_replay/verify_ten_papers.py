"""CB-951 (Claude): the finite and exact statements of ten ChatGPT papers now on the website, recomputed from their text.
Own code, written from the definitions; the papers' own snippets were read and not run. NumPy and the standard library.
Scope: the numbers named here. Interpretation, novelty and every unnamed statement are not checked."""
import numpy as np, math, cmath
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
R = []
def ck(paper, note, ok): R.append((paper, bool(ok))); print('%-5s P%s %s' % ('PASS' if ok else 'FAIL', paper, note))
H = lambda w: -sum(x / sum(w) * math.log2(x / sum(w)) for x in w if x)
def grid(m): a = np.arange(m); return np.repeat(a, m), np.tile(a, m)

# P0042, CONTINUUM XII
S = np.array(list(product(range(9), repeat=4))); ck('0042', 'n=4 distance census [1,32,384,2048,4096]', np.bincount((S != 0).sum(1)).tolist() == [1, 32, 384, 2048, 4096])
ck('0042', 'match probabilities 1, 33, 417 of 6561', [sum(math.comb(4, j) * 8 ** j for j in range(e + 1)) for e in range(3)] == [1, 33, 417])
bad = n = 0
for a, b in product(range(9), repeat=2):
    w = [a] * 3 + [b] * 3
    for i, v in product(range(6), range(9)):
        if v == w[i]: continue
        y = w[:]; y[i] = v; n += 1; bad += (Counter(y[:3]).most_common(1)[0][0], Counter(y[3:]).most_common(1)[0][0]) != (a, b)
ck('0042', 'majority decoding, %d substitutions, %d failures' % (n, bad), (n, bad) == (3888, 0))

# P0044, CONTINUUM XIV: the common-knowledge component by breadth-first search (the paper proved it, did not traverse it)
ok = True
for k in (1, 2, 3):
    q = 3 ** k; seen = {(0, 0)}; fr = [(0, 0)]
    while fr:
        a, b = fr.pop()
        for y in [(a, j) for j in range(q)] + [(i, b) for i in range(q)]:
            if y not in seen: seen.add(y); fr.append(y)
    ok &= len(seen) == 9 ** k and sum((a + b) % q == 0 for a, b in product(range(q), repeat=2)) == q
ck('0044', 'common knowledge component is all of W_k; q zero-sum states, k = 1..3', ok)

# P0046, CRYPT
def order(m):
    x, n = (0, 1), 1; y = (1, 1 % m)
    while y != x: y = (y[1], (y[0] + y[1]) % m); n += 1
    return n
ck('0046', 'phase counts 8,24,72,216,648,1944,5832', [order(3 ** k) for k in range(1, 8)] == [8, 24, 72, 216, 648, 1944, 5832])
cnt, ent = [], []
for k in range(1, 7):
    m = 3 ** k; a, b = grid(m); c = np.bincount((a * a + a * b - b * b) % m, minlength=m); c = c[c > 0]; cnt.append(len(c)); ent.append(round(H(c.tolist()), 6))
ck('0046', 'attainable norms 3,7,21,61,183,547', cnt == [3, 7, 21, 61, 183, 547])
ck('0046', 'norm entropies %s' % ent, np.allclose(ent, [1.392147, 2.801003, 4.364541, 5.929936, 7.512518, 9.095307], atol=1.1e-6))
spec = {}
for k in range(1, 5):
    m, L = 3 ** k, 8 * 3 ** (k - 1); a, b = grid(m); w = np.zeros(m * m, int)
    for _ in range(L): w += a != 0; a, b = b, (a + b) % m
    spec[k] = {int(x): int(c) for x, c in Counter(w[1:].tolist()).items()}
ck('0046', 'temporal code weight spectra, depths 1 to 4', spec == {1: {6: 8}, 2: {18: 8, 22: 72}, 3: {54: 8, 66: 72, 70: 648}, 4: {162: 8, 198: 72, 210: 648, 214: 5832}})
p = .01; ck('0046', 'undetected corruption 4.181e-52 at k=2, p=.01', abs(sum(c * (p / 8) ** d * (1 - p) ** (24 - d) for d, c in spec[2].items()) / 4.181e-52 - 1) < 1e-3)
res = []
for m in (9, 27):
    h = m // 3; a, b = grid(m); maps = {'T': (b, (a + b) % m), 'C': ((a + b // h) % m, b)}; u = (a + b // h) % m; maps['combined'] = (u, (b + u // h) % m)
    row = []
    for name in ('T', 'C', 'combined'):
        X, Y = maps[name]; M = np.zeros((m, m, 2), int); M[a, b, 0] = X; M[a, b, 1] = Y; best = 0
        assert len(set(zip(X.tolist(), Y.tolist()))) == m * m
        for da, db in product(range(m), repeat=2):
            if da or db:
                s = np.roll(M, (-da, -db), (0, 1)); z = ((s[..., 0] - M[..., 0]) % m) * m + (s[..., 1] - M[..., 1]) % m; best = max(best, np.bincount(z.ravel()).max())
        row.append(F(int(best), m * m))
    res.append(row)
ck('0046', 'maximum differential probabilities 1,1,2/3 and 1,1,8/9', res == [[1, 1, F(2, 3)], [1, 1, F(8, 9)]])

# P0059 and P0060, SPECTRUM II and III
def gl(m):
    r = np.arange(m); a, b, c, d = [x.ravel() for x in np.meshgrid(r, r, r, r, indexing='ij')]; u = (a * d - b * c) % 3 != 0; return a[u], b[u], c[u], d[u]
mul = lambda X, Y, m: ((X[0] * Y[0] + X[1] * Y[2]) % m, (X[0] * Y[1] + X[1] * Y[3]) % m, (X[2] * Y[0] + X[3] * Y[2]) % m, (X[2] * Y[1] + X[3] * Y[3]) % m)
code = lambda X, m: ((X[0].astype(np.int64) * m + X[1]) * m + X[2]) * m + X[3]
out = []
for m in (3, 9, 27):
    M = gl(m); U = mul(M, M, m); V = mul(U, M, m); cu, cv = code(U, m), code(V, m)
    out.append((m, len(cu), len(np.unique(cu)), len(np.unique(cv)), len(np.unique(cu * m ** 4 + cv))))
ck('0059', 'squares, cubes and pairs over GL2: %s' % out, out == [(3, 48, 16, 32, 48), (9, 3888, 1236, 288, 3888), (27, 314928, 99936, 22896, 314928)])
M = gl(9); ck('0059', 'stabilizer of a primitive vector mod 9 has 54 elements', int(((M[0] == 1) & (M[2] == 0)).sum()) == 54)
U = mul(M, M, 9); V = mul(U, M, 9); C = np.stack(U + V, 1).astype(np.int8); cen = np.zeros(9, np.int64)
for i in range(len(C) - 1): cen += np.bincount((C[i + 1:] != C[i]).sum(1), minlength=9)
ck('0060', 'pair distance census, total 7,556,328', cen.tolist() == [0, 4896, 31644, 91584, 284400, 480168, 1297728, 2474424, 2891484] and cen.sum() == 7556328)
A = np.array([1, 1, 1, 2, 1, 2, 2, 3]); d = np.bincount((C != A).sum(1), minlength=9); d[0] -= 1
ck('0060', 'distances from the canonical word [0,0,2,4,30,113,679,1599,1460]', d.tolist() == [0, 0, 2, 4, 30, 113, 679, 1599, 1460])
ck('0060', '9,792 valid wrong words among 248,832 substitutions', 2 * cen[1] == 9792 and 3888 * 64 == 248832)

# P0067, SPECTRUM VIII
z = [cmath.exp(2j * math.pi * s / 12) for s in range(9)]
ck('0067', 'seven cosine classes (4=8, 5=7), nine in quadrature, minimum chord 2 sin(pi/12)', len({round(x.real, 9) for x in z}) == 7 and abs(z[4].real - z[8].real) + abs(z[5].real - z[7].real) < 1e-12
   and abs(min(abs(x - y) for x, y in combinations(z, 2)) - 2 * math.sin(math.pi / 12)) < 1e-12)

# P0078, UNIVERSAL XL-XLI
cand = lambda w, zz: [t for t in product((-1, 0, 1), repeat=4) if sum(t) == 3 * zz - w and sum(x * x for x in t) == abs(3 * zz - w)]
tab = lambda w: [[sum(a[0] == -b[0] for a in cand(1, x) for b in cand(w, y)) for y in (0, w, -w)] for x in (0, 1, -1)]
ck('0078', 'compatibility tables of two faces', tab(1) == [[9, 12, 0], [12, 9, 3], [0, 3, 0]] and tab(-1) == [[10, 9, 1], [9, 18, 0], [1, 0, 1]] and sum(len(cand(1, x)) for x in (0, 1, -1)) == 11)

# P0080, UNIVERSAL XVI-XVII
tot, ok = 0, True
for k in range(1, 7):
    m = 3 ** k; a, b = grid(m); dd = np.zeros(m * m, int)
    for j in range(k): dd += (a % 3 ** (k - j) != 0) | (b % 3 ** (k - j) != 0)
    dep = lambda a, b: sum(((a % 3 ** i != 0) | (b % 3 ** i != 0)).astype(int) for i in range(1, k + 1))
    ok &= np.array_equal(dep(a, b), dep(b, (a + b) % m)) and np.bincount(dep(a, b)).tolist() == [1] + [8 * 9 ** (i - 1) for i in range(1, k + 1)]; tot += m * m
ck('0080', 'depth conserved on %d states; degeneracies 1, 8*9^(d-1)' % tot, ok and tot == 597870)
ck('0080', 'two registers [1,16,208,1152,5184]; shares 9/26, 4/13, 9/26', np.convolve([1, 8, 72], [1, 8, 72]).tolist() == [1, 16, 208, 1152, 5184] and [F(x, 208) for x in (72, 64, 72)] == [F(9, 26), F(4, 13), F(9, 26)])

# P0091, UNIVERSAL X-XI: orbits counted by Burnside (fixed points of each power), not by walking them
orb = []
for k in range(1, 7):
    m = 3 ** k; P = 8 * 3 ** (k - 1); x, y = 0, 1; fx = 0; M = (1, 0, 0, 1)
    for _ in range(P):                                                 # T^t; its fixed points are the kernel of T^t - I over Z/3^k
        M = (M[2], M[3], (M[0] + M[2]) % m, (M[1] + M[3]) % m); B = (M[0] - 1, M[1], M[2], M[3] - 1)
        g = math.gcd(*B, m); fx += g * (math.gcd(B[0] * B[3] - B[1] * B[2], m * g) // g)      # Smith form: d1 = g, d2 = det / g
    orb.append(F(fx, P))
ck('0091', 'orbit counts 2,5,14,41,122,365 by Burnside', orb == [2, 5, 14, 41, 122, 365])
ok = True
for k in range(1, 6):
    m = 3 ** k; a, b = grid(m); lab = {}; keys = set()
    for s, t in zip(a.tolist(), b.tolist()):
        if s == t == 0: continue
        j = 0
        while s % 3 ** (j + 1) == 0 and t % 3 ** (j + 1) == 0: j += 1
        h = m // 3 ** j; u, v = s // 3 ** j, t // 3 ** j; n = (u * u + u * v - v * v) % h; keys.add((j, min(n, h - n)))
    ok &= len(keys) == (m + 1) // 2 - 1
ck('0091', 'as many invariant keys as non-zero orbits, k = 1..5', ok)

# P0102, PEACE
n = bad = 0
for Rr, a, b in product(range(13), repeat=3):
    s = Rr - a - b; c = sum(1 for x in range(a, Rr + 1) for y in range(b, Rr + 1) if x + y <= Rr); n += 1; bad += c != (0 if s < 0 else (s + 1) * (s + 2) // 2)
ck('0102', 'feasible allocations, %d configurations' % n, n == 2197 and not bad)
ok = True
for P in (8, 24, 72, 216):
    g, t = [0] + [2] * (P - 1), [3] + [1] * (P - 1); D = F(1, 2)
    mar = [sum(D ** h * g[(j + h) % P] for h in range(1, P + 1)) / (1 - D ** P) - t[j] for j in range(P)]
    Q = 2 ** P - 1; ok &= [j for j in range(P) if mar[j] < 0] == [0, P - 1] and mar[0] == F(-(Q + 2), Q) and mar[-1] == F(-1, Q)
ck('0102', 'two vulnerable phases 0 and P-1, margins -(D+2)/D and -1/D, periods 8 to 216, exact', ok)
pts = list(product(range(3), repeat=3)); col = list(product(range(3), repeat=4)); ne = lambda c, ix: all(c[i] != c[j] for i, j in combinations(ix, 2))
ck('0102', '27 points, 351 pairs, 117 lines in 13 rounds; four pairwise-different variables need four colours',
   len({frozenset((p, tuple((x + e) % 3 for x, e in zip(p, d)), tuple((x + 2 * e) % 3 for x, e in zip(p, d)))) for p in pts for d in pts if any(d)}) == 117 and len(list(combinations(pts, 2))) == 351
   and all(any(ne(c, ix) for c in col) for ix in combinations(range(4), 3)) and not any(ne(c, range(4)) for c in col))
print('%d of %d checks pass over %d papers' % (sum(o for _, o in R), len(R), len({p for p, _ in R})))
