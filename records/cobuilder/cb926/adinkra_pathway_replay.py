"""adinkra_pathway_replay.py -- independent replay of ChatGPT's native Adinkra I to IX, XI and XII and the exceptional
reference qualification (records/investigation_archive/2026-12-30_native_adinkra_*.md, 2026-12-31_*), CB-926.
Python 3, standard library, exact arithmetic. Written from the archive text, not ChatGPT's code.
"""
import random
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from fractions import Fraction as Fr
R = {}
par = lambda x: bin(x).count("1") & 1

# ---- I/II: native orbits, periods divisible by 8; four signed XOR generators on eight-phase blocks
def orbits(m):
    seen, out = set(), []
    for a in range(m):
        for b in range(m):
            if (a, b) == (0, 0) or (a, b) in seen: continue
            o, x, y = [], a, b
            while True:
                seen.add((x, y)); o.append((x, y)); x, y = y, (x + y) % m
                if (x, y) == (a, b): break
            out.append(o)
    return out
R["orbits per depth m=3..243 (count, lengths)"] = [(m, len(orbits(m)), sorted(Counter(len(o) for o in orbits(m)).items())) for m in (3, 9, 27, 81, 243)]
d4, s4 = [1, 3, 5, 7], [4, 7, 2, 0]
def gen(d, s, t): return t ^ d, (-1 if par(t & s) else 1)
def clifford_ok(D, S, size):
    for t in range(size):
        for i in range(len(D)):
            u, a = gen(D[i], S[i], t); v, b = gen(D[i], S[i], u)
            if v != t or a * b != 1: return False
            for j in range(i):
                w, c = gen(D[j], S[j], t); x1, e = gen(D[i], S[i], w); x2, f = gen(D[j], S[j], u)
                if x1 != x2 or c * e != -a * f: return False
    return True
R["II four generators d=[1,3,5,7], s=[4,7,2,0]: squares +I, pairwise anticommuting, all d odd"] = clifford_ok(d4, s4, 8) and all(x & 1 for x in d4)
# II exhaustive: how many 4-tuples of (d odd, s) with s.d even form a Clifford set on 8 phases
cands = [(d, s) for d in (1, 3, 5, 7) for s in range(8) if par(d & s) == 0]
fours = [c for c in combinations(cands, 4) if clifford_ok([x[0] for x in c], [x[1] for x in c], 8)]
fives = [c for c in combinations(cands, 5) if clifford_ok([x[0] for x in c], [x[1] for x in c], 8)]
R["II signed XOR Clifford sets on 8 phases: 4-sets, 5-sets"] = (len(fours), len(fives))
# ---- IV: eight masks on 16 addresses
d8 = [1, 3, 5, 7, 9, 11, 13, 15]; s8 = [0, 3, 7, 13, 15, 9, 11, 5]
R["IV eight masks on 16 addresses form a Clifford set"] = clifford_ok(d8, s8, 16)
c16 = [(d, s) for d in range(1, 16, 2) for s in range(16) if par(d & s) == 0]
anti = lambda p, q: par(p[0] & q[1]) ^ par(q[0] & p[1]) == 1
# largest clique size by greedy-exhaustive check of 9-cliques (none expected)
adj = {p: {q for q in c16 if q != p and anti(p, q)} for p in c16}
def has_clique(k, cand, size=0):
    if size == k: return True
    for p in list(cand):
        if has_clique(k, cand & adj[p], size + 1): return True
        cand = cand - {p}
        if len(cand) + size + 1 < k: return False
    return False
R["IV candidates (odd d, parity(d&s)=0), 8-clique exists, 9-clique exists"] = (len(c16), has_clique(8, set(c16)), has_clique(9, set(c16)))
# ---- Clifford dimension bounds used in III and IV (standard: irreducible real module of Cl(n,0), squares +1)
irr = {1: 1, 2: 2, 3: 4, 4: 8, 5: 8, 6: 16, 7: 16, 8: 16, 9: 16, 10: 32}
R["III/IV bounds: Cl(6,0) irreducible dim, 16 | 8*3^(j-1)?, Cl(10,0) dim, 32 | 16? 32 | 80?"] = (irr[6], any((8 * 3 ** (j - 1)) % 16 == 0 for j in range(1, 8)), irr[10], 16 % 32 == 0, 80 % 32 == 0)
# ---- VI: octonions from J_i = Q1 Q_(i+1) on the positive grade
def Q(i, t): return gen(d8[i], s8[i], t)
pos = [t for t in range(16) if par(t) == 0]   # grading by phase parity (all d odd flip it)
def J(i, t):  # J_i = Q_0 Q_i applied to basis vector t: first Q_i then Q_0
    u, a = Q(i, t); v, b = Q(0, u); return v, a * b
basis = [(0, 1)] + [J(i, 0) for i in range(1, 8)]
idxof = {t: k for k, (t, _) in enumerate(basis)}
def omul(x, y):
    c = [0] * 8
    for i in range(8):
        if not x[i]: continue
        for j in range(8):
            if not y[j]: continue
            t, sg = basis[j]
            if i: t, s2 = J(i, t); sg *= s2
            k = idxof[t]; c[k] += x[i] * y[j] * sg * basis[k][1]
    return c
nrm = lambda a: sum(v * v for v in a)
signs = [[1 if (i >> j) & 1 else -1 for j in range(8)] for i in range(256)]
ok = all(nrm(omul(a, b)) == nrm(a) * nrm(b) and omul(omul(a, a), b) == omul(a, omul(a, b)) and omul(b, omul(a, a)) == omul(omul(b, a), a) for a in signs for b in signs)
e = lambda i: [int(k == i) for k in range(8)]
R["VI octonions: norm multiplicative and alternative on 65536 sign pairs; associative?"] = (ok, omul(omul(e(1), e(2)), e(4)) == omul(e(1), omul(e(2), e(4))))
# ---- V, VII, VIII, IX, XI on F27 (g^3 = g - 1)
F = [(i % 3, (i // 3) % 3, i // 9) for i in range(27)]
fid = lambda a: a[0] % 3 + 3 * (a[1] % 3) + 9 * (a[2] % 3)
def fmul(a, b):
    c = [0] * 5
    for i in range(3):
        for j in range(3): c[i + j] += a[i] * b[j]
    for k in (4, 3): c[k - 2] += c[k]; c[k - 3] -= c[k]
    return tuple(x % 3 for x in c[:3])
fadd = lambda a, b: tuple((x + y) % 3 for x, y in zip(a, b))
fneg = lambda a: tuple((-x) % 3 for x in a)
g = (0, 1, 0); pw = [(1, 0, 0)]
for _ in range(26): pw.append(fmul(pw[-1], g))
R["F27: g has order 26"] = len({fid(p) for p in pw[:26]}) == 26 and pw[26] == (1, 0, 0) and pw[13] == fneg((1, 0, 0))
SQ = {fid(pw[2 * k]) for k in range(13)}
chi = lambda a: 0 if fid(a) == 0 else (1 if fid(a) in SQ else -1)
def psign(p):
    seen, s = set(), 1
    for i in range(len(p)):
        if i in seen: continue
        L, j = 0, i
        while j not in seen: seen.add(j); j = p[j]; L += 1
        s *= -1 if L % 2 == 0 else 1
    return s
cnt = Counter(); match = True
for u in F[1:]:
    for v in F:
        p = [fid(fadd(fmul(u, a), v)) for a in F]; s = psign(p); cnt[s] += 1; match &= (s == chi(u))
R["VII affine permutations: (+1, -1) counts; sign = quadratic character of multiplier"] = ((cnt[1], cnt[-1]), match)
edges = [(a, b) for a in range(27) for b in range(27) if a != b]
R["V directed edges; reversal flips the grade chi(b - a)"] = (len(edges), all(chi(fadd(F[b], fneg(F[a]))) == -chi(fadd(F[a], fneg(F[b]))) for a, b in edges))
Gp = [(u, v) for u in F[1:] if fid(u) in SQ for v in F]
seen, sizes = set(), []
reps = []
for t in combinations_with_replacement(range(27), 3):
    if t in seen: continue
    orb = {tuple(sorted(fid(fadd(fmul(u, F[x]), v)) for x in t)) for (u, v) in Gp}
    seen |= orb; sizes.append(len(orb)); reps.append(t)
R["VIII cubic monomial orbits under G+ (351 maps): number, sizes, total"] = (len(sizes), sorted(Counter(sizes).items()), sum(sizes))
lines = {tuple(sorted(t)) for t in combinations(range(27), 3) if fadd(fadd(F[t[0]], F[t[1]]), F[t[2]]) == (0, 0, 0)}
def rank(M):
    M = [[Fr(x) for x in r] for r in M]; rk = 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c] / M[rk][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
Hs = [[0] * 27 for _ in range(27)]
for (a, b, c) in lines:   # Hessian of sum x_a x_b x_c at e_0: entry (b,c) is 1 when 0 is the third point
    for (x, y, z) in ((a, b, c), (b, a, c), (c, a, b)):
        if x == 0: Hs[y][z] += 1; Hs[z][y] += 1
R["VIII lines of AG(3,3) (zero-sum distinct triples); Hessian rank of the line cubic at e_0"] = (len(lines), rank(Hs))
negpair = []
for i, t in enumerate(reps):
    nt = tuple(sorted(fid(fneg(F[x])) for x in t))
    j = next(k for k, r in enumerate(reps) if nt in {tuple(sorted(fid(fadd(fmul(u, F[x]), v)) for x in r)) for (u, v) in Gp})
    if i <= j: negpair.append((i, j))
R["IX negation on the 12 orbits: fixed and paired"] = negpair
S = [[chi(fadd(F[b], fneg(F[a]))) for b in range(27)] for a in range(27)]
R["XI Paley matrix: S^T = -S, S^2 = J - 27I, row sums 0"] = (all(S[i][j] == -S[j][i] for i in range(27) for j in range(27)),
    all(sum(S[i][k] * S[k][j] for k in range(27)) == (1 - 27 * (i == j)) for i in range(27) for j in range(27)), all(sum(r) == 0 for r in S))
R["XII odd circle choices L/2 for L = 8*3^(k-1), k = 1..6"] = [(8 * 3 ** (k - 1), 4 * 3 ** (k - 1)) for k in range(1, 7)]
# ---- reference H3(O) with the Part VI table (independent implementation): Jordan, adjoint, norm-trace identities
TAB = [[omul(e(i), e(j)) for j in range(8)] for i in range(8)]
def om(a, b):
    c = [0] * 8
    for i in range(8):
        if a[i]:
            for j in range(8):
                if b[j]:
                    t = TAB[i][j]; k = next(k for k in range(8) if t[k]); c[k] += t[k] * a[i] * b[j]
    return c
oc = lambda a: [a[0]] + [-x for x in a[1:]]
oadd = lambda a, b: [x + y for x, y in zip(a, b)]
def herm(x):
    a, b, c = x[3:11], x[11:19], x[19:27]; o = lambda r: [r] + [0] * 7
    return [[o(x[0]), a, oc(c)], [oc(a), o(x[1]), b], [c, oc(b), o(x[2])]]
def jprod(x, y):
    A, B = herm(x), herm(y)
    C = [[[Fr(0)] * 8 for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            v = [0] * 8
            for k in range(3): v = oadd(v, oadd(om(A[i][k], B[k][j]), om(B[i][k], A[k][j])))
            C[i][j] = [Fr(t, 2) for t in v]
    return [C[0][0][0], C[1][1][0], C[2][2][0]] + C[0][1] + C[1][2] + C[2][0]
tr3 = lambda x: x[0] + x[1] + x[2]
unit = [1, 1, 1] + [0] * 24
def norm3(x):
    a, b, c = x[3:11], x[11:19], x[19:27]; dot = lambda p, q: sum(s * t for s, t in zip(p, q))
    return x[0] * x[1] * x[2] - x[0] * dot(b, b) - x[1] * dot(c, c) - x[2] * dot(a, a) + 2 * om(om(a, b), c)[0]
def sharp(x):
    xx = jprod(x, x); t = tr3(x); s = (t * t - tr3(xx)) / 2
    return [xx[i] - t * x[i] + s * unit[i] for i in range(27)]
rnd = random.Random(926); jt = at = nt = 0
for _ in range(48):
    x = [rnd.randint(-2, 2) for _ in range(27)]; y = [rnd.randint(-2, 2) for _ in range(27)]
    xx = jprod(x, x)
    jt += jprod(xx, jprod(x, y)) == jprod(x, jprod(xx, y))
    s = sharp(x); at += sharp(s) == [norm3(x) * v for v in x]
    nt += tr3(jprod(x, s)) == 3 * norm3(x)
basisv = [[int(i == j) for j in range(27)] for i in range(27)]
R["reference H3(O): unit, commutativity on basis; Jordan, adjoint, norm-trace on 48 random integer pairs"] = (
    all(jprod(b, unit) == b for b in basisv), all(jprod(a, b) == jprod(b, a) for a in basisv for b in basisv), (jt, at, nt))
for k, v in R.items(): print(k, ":", v)
