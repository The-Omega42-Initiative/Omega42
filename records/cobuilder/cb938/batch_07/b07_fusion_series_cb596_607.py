"""Batch 07 independent check of the fusion series CB596-CB607 (own code, standard library).
Banks are read as data: A = records/construct/seed_offsets.json, B = primordial_actual_seed_offsets_cb602.json.
Run from repository root: python3 -I records/cobuilder/cb938/batch_07/b07_fusion_series_cb596_607.py
"""
import json, math, itertools, collections
from fractions import Fraction

def load(p):
    d = json.load(open(p))
    return {k: v for k, v in d.items() if isinstance(v, list) and len(v) == 6}
A = load("records/construct/seed_offsets.json")
B = load("records/instruments/preservation/primordial_actual_seed_offsets_cb602.json")
LAB = list(A)
P = lambda *a: print(*a, flush=True)

def red(v, m): return tuple(x % m for x in v)
def neg_pairs(bank): return sorted(tuple(sorted((a, b))) for a, b in itertools.combinations(bank, 2) if all(x == -y for x, y in zip(bank[a], bank[b])))

# ---------- CB596 ----------
P("== CB596")
T2 = lambda a, b, m: (b % m, (a + b) % m)
S81 = [(a, b) for a in range(9) for b in range(9)]
units9 = [u for u in range(9) if u % 3]
P("scalar commutations", sum(1 for u in units9 for (a, b) in S81 if T2(u*a, u*b, 9) == tuple(u*x % 9 for x in T2(a, b, 9))), "of", 6*81)
def mm(X, Y, m=None):
    Z = [[sum(X[i][k]*Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return [[z % m for z in r] for r in Z] if m else Z
Am = [[0, 1], [1, 1]]
A4 = mm(mm(Am, Am), mm(Am, Am)); P("A^4", A4, "== 2I+3A:", A4 == [[2, 3], [3, 5]])
app = lambda M, x, m: ((M[0][0]*x[0]+M[0][1]*x[1]) % m, (M[1][0]*x[0]+M[1][1]*x[1]) % m)
P("A^4 x = 2x mod 3 for all 81 lifted inputs:", all(app(A4, x, 3) == (2*x[0] % 3, 2*x[1] % 3) for x in S81),
  "; mod 9 count A^4x=2x:", sum(1 for x in S81 if app(A4, x, 9) == (2*x[0] % 9, 2*x[1] % 9)))
P("bank A size", len(A), "negation pairs", len(neg_pairs(A)), "distinct mod 9", len({red(v, 9) for v in A.values()}),
  "T1,T3 mod 9", red(A["T1"], 9), red(A["T3"], 9))
X = [[1, 0], [0, 1]]; pw = {}
for j in range(25): pw[j] = X; X = mm(X, Am, 9)
P("A^12 mod 9", pw[12], "; (2I)^3 = 8I = -I mod 9")
Dg = {tuple(map(tuple, [[pow(2, i, 9), 0], [0, pow(2, i, 9)]])) for i in range(6)}
P("<A> cap <2I> =", sorted(tuple(map(tuple, pw[j])) for j in range(24) if tuple(map(tuple, pw[j])) in Dg))

# ---------- CB597 ----------
P("== CB597")
def rmul(x, y, m):  # (a+b phi)(c+d phi), phi^2=phi+1
    a, b = x; c, d = y
    return ((a*c + b*d) % m, (a*d + b*c + b*d) % m)
G = {(1, 0)}; fr = [(1, 0)]
while fr:
    nf = []
    for g in fr:
        for s in ((0, 1), (2, 0)):
            h = rmul(g, s, 9)
            if h not in G: G.add(h); nf.append(h)
    fr = nf
U = {x for x in S81 if x[0] % 3 or x[1] % 3}
P("group <phi,2> size", len(G), "= units of R:", G == U, "units", len(U))
orb = collections.Counter(); seen = set()
for x in S81:
    if x in seen: continue
    o = {rmul(g, x, 9) for g in G}; seen |= o; orb[len(o)] += 1
P("orbit sizes", dict(orb))
F = [0, 1]
for _ in range(30): F.append(F[-1] + F[-2])
P("j in 0..23 with F_j = 0 mod 9:", [j for j in range(24) if F[j] % 9 == 0])

def Tv(v, m):  # v = (X,Y) with X,Y in (Z/m)^6
    X, Y = v[:6], v[6:]
    return tuple(Y) + tuple((x+y) % m for x, y in zip(X, Y))
def emb(c, m): return tuple(x % m for x in c) + (0,)*6
def orbit(v, m):
    o = [v]; w = Tv(v, m)
    while w != v: o.append(w); w = Tv(w, m)
    return o
def closure_stats(bank, m):
    vecs = {emb(c, m) for c in bank.values()}
    cl = set(); per = collections.Counter(); orbs = []
    for v in vecs:
        if v in cl: continue
        o = orbit(v, m); cl |= set(o); orbs.append(o)
    pers = collections.Counter(len(orbit(v, m)) for v in vecs)
    return vecs, cl, orbs, pers
vA9, clA9, oA9, pA9 = closure_stats(A, 9)
P("A mod 9: distinct", len(vA9), "period histogram of the distinct vectors", dict(pA9), "closure", len(clA9))
inter = []
for h in range(24):
    s = set()
    for v in vA9:
        w = v
        for _ in range(h): w = Tv(w, 9)
        if w in vA9: s.add(w)
    inter.append(len({w for w in (lambda: [w for w in []])()}) if False else None)
# intersection of T^h(bank) with bank
def Th(v, h, m):
    for _ in range(h): v = Tv(v, m)
    return v
P("|T^h(bank) cap bank| h=0..23", [len({Th(v, h, 9) for v in vA9} & vA9) for h in range(24)])

# ---------- CB598 ----------
P("== CB598")
def span(gens, m):
    S = {(0,)*len(gens[0])}; fr = list(S)
    while fr:
        nf = []
        for s in fr:
            for g in gens:
                t = tuple((x+y) % m for x, y in zip(s, g))
                if t not in S: S.add(t); nf.append(t)
        fr = nf
    return S
gA9 = [red(v, 9) for v in A.values()]
MA = span(gA9, 9)
P("span A mod 9", len(MA), "|3M|", len({tuple(3*x % 9 for x in v) for v in MA}), "|M mod 3|", len({tuple(x % 3 for x in v) for v in MA}))
col = collections.defaultdict(list)
for k, v in A.items(): col[red(v, 9)].append(k)
P("A two-label modular collisions:", sorted(tuple(x) for x in col.values() if len(x) > 1))
P("531441*72 =", 531441*72)

# ---------- CB599 ----------
P("== CB599")
threeM = {tuple(3*x % 9 for x in v) for v in MA}
def qkey(v, sub):  # coset representative: min over v+sub
    return min(tuple((x+y) % 9 for x, y in zip(v, s)) for s in sub)
Qcos = {}
for v in MA:
    Qcos.setdefault(qkey(v, threeM), v)
P("|Q| = |M/3M|", len(Qcos))
nonzero = [v for k, v in Qcos.items() if k != qkey((0,)*6, threeM)]
lines = set()
for q in nonzero:
    sub = {tuple((s + a*x) % 9 for s, x in zip(t, q)) for t in threeM for a in range(3)}
    lines.add(frozenset(sub))
P("lines (kernels)", len(lines))
cens = collections.Counter()
for Ls in lines:
    cens[len({qkey(v, Ls) for v in gA9})] += 1
P("distinct offset images per kernel:", dict(cens), "; images in Q itself:", len({qkey(v, threeM) for v in gA9}))
P("distinct signed offsets mod 3,9,18,19,27:", [len({red(v, m) for v in A.values()}) for m in (3, 9, 18, 19, 27)])
x = (1, 0); y = T2(*x, 27); k = 1
while y != x: y = T2(*y, 27); k += 1
P("T period mod 27:", k)

# ---------- CB600 ----------
P("== CB600")
for m in (27, 81):
    vecs, cl, orbs, pers = closure_stats(A, m)
    lab_orbit = {}
    for k_, c in A.items():
        for i, o in enumerate(orbs):
            if emb(c, m) in set(o): lab_orbit[k_] = i
    groups = collections.defaultdict(list)
    for k_, i in lab_orbit.items(): groups[i].append(k_)
    negs = all(len(g) == 2 and all(a == -b for a, b in zip(A[g[0]], A[g[1]])) for g in groups.values())
    P(f"m={m}: closure {len(cl)}, orbits {len(orbs)}, every orbit two exact-negative labels: {negs}, orbit lengths {sorted(collections.Counter(len(o) for o in orbs).items())}")
    per = 8*m//3
    fib = collections.Counter()
    for c in A.values():
        v = emb(c, m)
        for t in range(per): fib[v] += 1; v = Tv(v, m)
    P(f"   label-phase fibers ({len(A)}x{per}):", dict(sorted(collections.Counter(fib.values()).items())))
    if m == 27:
        proj = collections.Counter(tuple(x % 9 for x in v) for v in cl)
        P("   27->9 projection fiber sizes:", dict(sorted(collections.Counter(proj.values()).items())))
        init = {emb(c, 27) for c in A.values()}
        ret = [sum(1 for c in A.values() if Th(emb(c, 27), h, 27) in init) for h in range(72)]
        P("   return census by h:", dict(sorted(collections.Counter(ret).items())), "h with 26:", [h for h in range(72) if ret[h] == 26],
          "h with 10:", [h for h in range(72) if ret[h] == 10], "h with 2 all multiples of 4:", all(h % 4 == 0 for h in range(72) if ret[h] == 2))
        cl27 = cl
    else:
        proj = collections.Counter(tuple(x % 27 for x in v) for v in cl)
        P("   81->27 projection fiber sizes:", dict(collections.Counter(proj.values())), "targets", len(proj))
P("zero offset in bank at 27:", any(all(x % 27 == 0 for x in c) for c in A.values()))

# ---------- CB601 ----------
P("== CB601")
def mord(a, m):
    k, x = 1, a % m
    while x != 1: x = x*a % m; k += 1
    return k
for kk in (2, 3, 4, 5):
    m = 3**kk
    x = (1, 0); y = T2(*x, m); per = 1
    while y != x: y = T2(*y, m); per += 1
    fixed10 = sum(1 for a in range(m) for b in range(m) if (10*a) % m == a and (10*b) % m == b)
    P(f"m={m}: inverse of 2 = {pow(2, -1, m)} ((m+1)/2={(m+1)//2}), ord2 {mord(2, m)}, ord4 {mord(4, m)}, T period {per}, fixed points of 10I {fixed10}, additive order of 3 {m//3}")
for m in (9, 27, 81, 243):
    bank = {red(v, m) for v in A.values()}
    P(f"doubling lands in bank mod {m}: {sum(1 for v in A.values() if tuple(2*x % m for x in v) in bank)}/26")

# ---------- CB602 ----------
P("== CB602")
P("label-matched A==B:", sum(1 for k_ in A if A[k_] == B[k_]), "of", len(B))
P("B negation pairs:", neg_pairs(B))
vB9, clB9, oB9, pB9 = closure_stats(B, 9)
P("B distinct mod 9", len(vB9), "closure mod 9", len(clB9), "orbit lengths", sorted(collections.Counter(len(o) for o in oB9).items()))
for m in (27, 81):
    vecs, cl, orbs, pers = closure_stats(B, m)
    P(f"B m={m}: closure {len(cl)}, orbits {len(orbs)}, lengths {sorted(collections.Counter(len(o) for o in orbs).items())}")

# ---------- CB602B ----------
P("== CB602B")
gB9 = [red(v, 9) for v in B.values()]
MB = span(gB9, 9)
P("span B mod 9", len(MB), "same set as span A:", MB == MA, "|3M_B|", len({tuple(3*x % 9 for x in v) for v in MB}))
colB = collections.defaultdict(list)
for k_, v in B.items(): colB[red(v, 9)].append(k_)
P("B modular fibers: distinct", len(colB), "doubletons", sum(1 for x in colB.values() if len(x) == 2), "; A distinct", len(col), "doubletons", sum(1 for x in col.values() if len(x) == 2))
censB = collections.Counter(len({qkey(v, Ls) for v in gB9}) for Ls in lines)
P("B kernel census:", dict(censB))
SB27 = span([red(v, 27) for v in B.values()], 27)
SA27 = span([red(v, 27) for v in A.values()], 27)
P("mod 27 enumerated: |A|", len(SA27), "|B|", len(SB27), "|A cap B|", len(SA27 & SB27), "B subset A:", SB27 <= SA27)
del SA27, SB27

# ---------- CB602C: Smith invariants by own Hermite reduction + determinantal divisors ----------
P("== CB602C")
def hermite_rows(rows):
    M = [list(r) for r in rows]; n = len(M[0]); basis = []; r0 = 0
    for c in range(n):
        while True:
            nz = [i for i in range(r0, len(M)) if M[i][c]]
            if not nz: break
            p = min(nz, key=lambda i: abs(M[i][c]))
            M[r0], M[p] = M[p], M[r0]
            done = True
            for i in range(r0+1, len(M)):
                if M[i][c]:
                    q = M[i][c] // M[r0][c]
                    M[i] = [a - q*b for a, b in zip(M[i], M[r0])]
                    if M[i][c]: done = False
            if done: break
        if any(M[i][c] for i in range(r0, len(M))): r0 += 1
    return [r for r in M[:r0] if any(r)]
def det(Mx):
    Mx = [[Fraction(x) for x in r] for r in Mx]; n = len(Mx); d = Fraction(1)
    for i in range(n):
        p = next((j for j in range(i, n) if Mx[j][i]), None)
        if p is None: return 0
        if p != i: Mx[i], Mx[p] = Mx[p], Mx[i]; d = -d
        d *= Mx[i][i]
        for j in range(i+1, n):
            f = Mx[j][i] / Mx[i][i]
            Mx[j] = [a - f*b for a, b in zip(Mx[j], Mx[i])]
    return int(d)
def smith(rows):
    Hm = hermite_rows(rows); r = len(Hm); D = [1]
    for k_ in range(1, r+1):
        g = 0
        for R_ in itertools.combinations(range(r), k_):
            for C_ in itertools.combinations(range(6), k_):
                g = math.gcd(g, det([[Hm[i][j] for j in C_] for i in R_]))
        D.append(g)
    return [D[i]//D[i-1] for i in range(1, r+1)] + [0]*(6-r)
sA, sB = smith(list(A.values())), smith(list(B.values()))
sC = smith(list(A.values()) + list(B.values()))
P("Smith A", sA, "B", sB, "C=A+B", sC)
idx = lambda s: math.prod(s) if 0 not in s else 0
P("[Z^6:A]", idx(sA), "[Z^6:C]", idx(sC), "[C:A]", idx(sA)//idx(sC))
h = (1, 1, 0, 1, 1, 0)
P("h.A all even:", all(sum(a*b for a, b in zip(h, v)) % 2 == 0 for v in A.values()), "h.B[T1] =", sum(a*b for a, b in zip(h, B["T1"])))
w = (-1, 2, -1, -1, 2, -1)
P("w.B all zero:", all(sum(a*b for a, b in zip(w, v)) == 0 for v in B.values()), "A violations:", {k_: sum(a*b for a, b in zip(w, v)) for k_, v in A.items() if sum(a*b for a, b in zip(w, v))})
def size_mod(s, m): return math.prod(m // math.gcd(m, d) for d in s if d != 0)
for k_ in (1, 2, 3, 4, 5):
    m = 3**k_
    P(f"k={k_}: |A mod 3^k| = 3^{round(math.log(size_mod(sA, m), 3))}, |B| = 3^{round(math.log(size_mod(sB, m), 3))}, |C| = 3^{round(math.log(size_mod(sC, m), 3))}")
P("mod 27/81/243 orders A:", [size_mod(sA, 3**k_) for k_ in (3, 4, 5)], "B:", [size_mod(sB, 3**k_) for k_ in (3, 4, 5)])

# ---------- CB603 / CB604: K = F27[phi], F27 = F3[g]/(g^3-g+1) ----------
P("== CB603")
def f27mul(x, y):
    p = [0]*5
    for i in range(3):
        for j in range(3): p[i+j] += x[i]*y[j]
    for d in (4, 3):  # g^3 = g - 1
        c = p[d]; p[d] = 0; p[d-3] -= c; p[d-2] += c
    return tuple(v % 3 for v in p[:3])
f27add = lambda x, y: tuple((a+b) % 3 for a, b in zip(x, y))
F27 = list(itertools.product(range(3), repeat=3))
z3, o3 = (0, 0, 0), (1, 0, 0)
P("x^2-x-1 has no root in F27:", all(f27add(f27add(f27mul(x, x), tuple(-a % 3 for a in x)), (2, 0, 0)) != z3 for x in F27))
def kmul(x, y):  # (a+b phi)(c+d phi)
    a, b = x; c, d = y
    bd = f27mul(b, d)
    return (f27add(f27mul(a, c), bd), f27add(f27add(f27mul(a, d), f27mul(b, c)), bd))
kadd = lambda x, y: (f27add(x[0], y[0]), f27add(x[1], y[1]))
K = [(a, b) for a in F27 for b in F27]; ONE = (o3, z3); ZERO = (z3, z3)
Kn = [x for x in K if x != ZERO]
def kpow(x, n):
    r = ONE
    while n:
        if n & 1: r = kmul(r, x)
        x = kmul(x, x); n >>= 1
    return r
PHI = (z3, o3); Gg = ((0, 1, 0), z3); MONE = ((2, 0, 0), z3)
P("x^728=1 all nonzero:", all(kpow(x, 728) == ONE for x in Kn), "; phi^4=-1:", kpow(PHI, 4) == MONE, "; g^13=-1:", kpow(Gg, 13) == MONE)
Hs = {ONE}; fr = [ONE]
while fr:
    nf = []
    for x in fr:
        for s in (PHI, Gg):
            y = kmul(x, s)
            if y not in Hs: Hs.add(y); nf.append(y)
    fr = nf
P("|H|", len(Hs), "kernel of x^104 equals H:", {x for x in Kn if kpow(x, 104) == ONE} == Hs,
  "; fibers of x^104:", dict(collections.Counter(collections.Counter(kpow(x, 104) for x in Kn).values())),
  "; fibers of x^28:", dict(collections.Counter(collections.Counter(kpow(x, 28) for x in Kn).values())))
P("5 divides 728:", 728 % 5 == 0)

P("== CB604")
Hh = kadd(Gg, PHI)
P("order of h=g+phi:", next(n for n in range(1, 729) if kpow(Hh, n) == ONE))
OPS = {"phi": lambda x: kmul(x, PHI), "g": lambda x: kmul(x, Gg), "h": lambda x: kmul(x, Hh), "+1": lambda x: kadd(x, ONE)}
def bfs(ops):
    dist = {ONE: 0}; fr = [ONE]
    while fr:
        nf = []
        for x in fr:
            for o in ops:
                y = OPS[o](x)
                if y not in dist: dist[y] = dist[x] + 1; nf.append(y)
        fr = nf
    n = len(dist); return n, max(dist.values()), Fraction(sum(dist.values()), n), n*len(ops)
for ops in (["phi"], ["g"], ["phi", "g"], ["phi", "g", "h"], ["phi", "g", "+1"], ["phi", "+1"], ["g", "+1"], ["h"], ["h", "+1"]):
    n, mx, mean, ed = bfs(ops)
    P(",".join(ops), f"{n}/{mx}/{float(mean):.10f}/{ed}")
chg = collections.Counter()
for x in Kn:
    y = kadd(x, ONE)
    chg["zero" if y == ZERO else ("same" if kpow(x, 104) == kpow(y, 104) else "change")] += 1
P("+1 effect on character:", dict(chg))
phg = bfs(["phi", "g", "+1"]); hp = bfs(["h", "+1"])
P("path improvement", float(1 - phg[2]/hp[2]), "edge ratio", phg[3]/hp[3])

# ---------- CB605 ----------
P("== CB605")
def partner(bank): return {a: b for p in neg_pairs(bank) for a, b in (p, p[::-1])}
pa, pb = partner(A), partner(B)
sig = {k_: k_ for k_ in LAB}; sig.update({"N3": "N6", "N6": "N3", "T2": "T3", "T3": "T2"})
P("partner changes A vs B:", sum(1 for k_ in LAB if pa[k_] != pb[k_]), "; labels moved by sigma:", sum(1 for k_ in LAB if sig[k_] != k_))
P("e_B(l)=e_A(sigma(l)) conjugates partners (sigma(pB(l)) == pA(sigma(l))) for all 26:", all(sig[pb[k_]] == pa[sig[k_]] for k_ in LAB))

# ---------- CB606 / CB607 arithmetic ----------
P("== CB606/607")
P("1597-729 =", 1597-729)
P("13!*2^13 =", math.factorial(13)*2**13)
for d in range(-4, 5):
    Ad = [[0, 1], [1, d]]; Sq = mm(Ad, Ad)
    if Sq[0][0]+Sq[1][1] == 3: P("d with tr(A_d^2)=3 (P=[[2,1],[1,1]] has trace 3, det 1):", d, Sq)
Ssw = [[0, 1], [1, 0]]; Dn = [[1, 0], [0, -1]]
P("S A^2 S =", mm(mm(Ssw, mm(Am, Am)), Ssw))
Am1 = [[0, 1], [1, -1]]; Q2 = mm(Am1, Am1)
P("A_-1^2 =", Q2, "; conj by diag(1,-1) then swap:", mm(mm(Ssw, mm(mm(Dn, Q2), Dn)), Ssw))
P("embeddings F9->F729 x F27->F729:", 2*3, "; lcm(2,3) =", math.lcm(2, 3))
