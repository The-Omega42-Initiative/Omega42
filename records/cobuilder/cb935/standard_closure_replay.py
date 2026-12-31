"""CB-935: independent replay of the finite statements of ChatGPT's synthesis
'The Mathematical Architecture of Unification' (ΩSTANDARD I-XLI and ΩCLOSURE I-XV,
records/cobuilder/2026-12-27_chatgpt_omega_standard_living_unification.md, v0.23).
Written from the statements in the text, without ChatGPT's code (none was deposited).
Standard library only. Each line prints the section, the quantity and the recomputed value."""
from fractions import Fraction as Fr
from itertools import product, combinations
from collections import Counter, deque
from math import gcd, comb, sin, pi, sqrt, cos
import cmath

def matmul(X, Y, m):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) % m for j in range(len(Y[0]))] for i in range(len(X))]
def apply(M, v, m): return tuple(sum(M[i][j] * v[j] for j in range(len(v))) % m for i in range(len(M)))
A = [[0, 1], [1, 1]]; B = matmul(A, A, 10**9)
N = lambda a, b: a * a + a * b - b * b
def order(M, m):
    I = [[int(i == j) for j in range(len(M))] for i in range(len(M))]; X = [r[:] for r in M]; t = 1
    while X != I: X = matmul(X, M, m); t += 1
    return t
out = []
def say(*a): print(*a); out.append(' '.join(map(str, a)))

# §1 norm behavior, primitive period
okA = all((N(*apply(A, (a, b), 81)) + N(a, b)) % 81 == 0 and (N(*apply(B, (a, b), 81)) - N(a, b)) % 81 == 0 for a in range(81) for b in range(81))
say('S1 N(Ax)=-N(x), N(Bx)=N(x) mod 81:', okA, '| order of A mod 3^k, k=1..6:', [order(A, 3**k) for k in range(1, 7)])
# §1 commutant of the permutation representation of <A> on W_2
W2 = list(product(range(9), repeat=2)); P = order(A, 9)
fix = []; X = [[1, 0], [0, 1]]
for t in range(P):
    fix.append(sum(1 for v in W2 if apply(X, v, 9) == v)); X = matmul(X, A, 9)
mult = [round((sum(fix[t] * cmath.exp(-2j * pi * jj * t / P) for t in range(P)) / P).real) for jj in range(P)]
say('S1 <A> on W_2: group order', P, '| irrep multiplicities', sorted(Counter(mult).items()), '| sum m^2 =', sum(x * x for x in mult))
# §1 anomaly polynomial with l=-3q, e=6q, d=-2q-u (cubic anomaly 6q^3+3u^3+3d^3+2l^3+e^3)
def cubic(q, u): d = -2 * q - u; return 6 * q**3 + 3 * u**3 + 3 * d**3 + 2 * (-3 * q)**3 + (6 * q)**3
say('S1 cubic anomaly equals -18q(u+4q)(u-2q) on 41x41 integer grid:', all(cubic(q, u) == -18 * q * (u + 4 * q) * (u - 2 * q) for q in range(-20, 21) for u in range(-20, 21)),
    '| roots u/q:', -4, 2, '(then d/q = 2, -4)')

# §2 real polynomial invariants of A on one plane, degrees 1..8 (dimension of the fixed space)
def inv_dim(d):
    # monomial a^i b^(d-i) -> b^i (a+b)^(d-i); matrix over Q, nullity of (M - I)
    M = [[Fr(0)] * (d + 1) for _ in range(d + 1)]
    for i in range(d + 1):           # source monomial a^i b^(d-i)
        for s in range(d - i + 1):    # (a+b)^(d-i) = sum C(d-i,s) a^s b^(d-i-s)
            M[s][i] += comb(d - i, s)  # result a^s b^(i + d-i-s) -> index by power of a = s
    for i in range(d + 1): M[i][i] -= 1
    R = [r[:] for r in M]; rk = 0
    for c in range(d + 1):
        p = next((r for r in range(rk, d + 1) if R[r][c] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for r in range(d + 1):
            if r != rk and R[r][c] != 0:
                f = R[r][c] / R[rk][c]; R[r] = [x - f * y for x, y in zip(R[r], R[rk])]
        rk += 1
    return d + 1 - rk
say('S2 dim of A-invariant forms of degree 1..8:', [inv_dim(d) for d in range(1, 9)], '(N^2 has degree 4, N^4 degree 8)')
say('S2 cycle Laplacian gap 4 sin^2(pi/N) at N=8,24,72:', [round(4 * sin(pi / n)**2, 12) for n in (8, 24, 72)])
rec = all(len({(j % n, (j // 3) % n) for j in range(3 * n)}) == 3 * n for n in range(3, 61))
say('S2 (j mod N, floor(j/3) mod N) injective on Z/3N for N=3..60:', rec)

# §3 projective triples of AG(3,3) and Singer averaging
V3 = [v for v in product(range(3), repeat=3) if any(v)]
proj = {min(v, tuple((-x) % 3 for x in v)) for v in V3}
def det3(a, b, c): return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) % 3
trip = sum(1 for t in combinations(sorted(proj), 3) if det3(*t))
# F27 = F3[g]/(g^3 - g + 1): multiplication by g on coordinates (c0,c1,c2) -> g*(c0 + c1 g + c2 g^2)
def mulg(v): c0, c1, c2 = v; return ((-c2) % 3, (c0 + c2) % 3, c1)
def gpow(t, v):
    for _ in range(t): v = mulg(v)
    return v
D = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
weight = Counter()
for t in range(13):
    for d in D:
        for s in (1, 2):
            weight[gpow(t, tuple((s * x) % 3 for x in d))] += 1
say('S3 unordered independent projective triples:', trip, '| directions', len(proj),
    '| Singer-averaged weight per nonzero displacement:', set(Fr(w, 13) for w in weight.values()), 'on', len(weight), 'displacements')

# §4 orbit count of A on W_k
def orbits(M, m, dim=2):
    seen = set(); n = 0
    for v in product(range(m), repeat=dim):
        if v in seen: continue
        n += 1; w = v
        while w not in seen: seen.add(w); w = apply(M, w, m)
    return n
say('S4 A-orbits on W_k, k=1..5:', [orbits(A, 3**k) for k in range(1, 6)], '| (3^k+1)/2:', [(3**k + 1) // 2 for k in range(1, 6)])

# §5 invertibility of A-I, B-I mod 3; character supports for V = B^r
say('S5 det(A-I), det(B-I):', -1 * 0 - 1 * 1 if True else None, (B[0][0] - 1) * (B[1][1] - 1) - B[0][1] * B[1][0])
def Bp(r, m):
    X = [[1, 0], [0, 1]]
    for _ in range(r): X = matmul(X, B, m)
    return X
def support(r, m):
    V = Bp(r, m); VT = [[V[j][i] for j in range(2)] for i in range(2)]
    return sum(1 for v in product(range(m), repeat=2) if apply(VT, v, m) == v or apply(VT, v, m) == tuple((-x) % m for x in v))
say('S5 |ker(V^T-I) u ker(V^T+I)| for V=B^r, r=1,2,4, at m=3,9,27:', {r: [support(r, 3**k) for k in (1, 2, 3)] for r in (1, 2, 4)})
import random; random.seed(42)
ok = True
for _ in range(200):
    n = random.randint(2, 30); z = [(random.randint(-50, 50), random.randint(-50, 50)) for _ in range(n)]
    S = (sum(a for a, b in z), sum(b for a, b in z)); Q = sum(N(*p) for p in z)
    ok &= sum(N(z[i][0] - z[j][0], z[i][1] - z[j][1]) for i in range(n) for j in range(i + 1, n)) == n * Q - N(*S)
say('S5 relational norm sum = nQ - N(S), 200 random integer configurations:', ok)

# §7 XXXIV: eight-tick schedules
H8 = Counter(); best = []
for w in range(256):
    b = [(w >> t) & 1 for t in range(8)]; x = sum((-1)**(t + b[t]) for t in range(8)); H8[x] += 1
    if abs(x) == 8: best.append(w)
say('S7 XXXIV endpoint counts', [H8[x] for x in range(-8, 9, 2)], '| |x8|=8 words', best)
# XXXV: cyclic switch counts
okc = True; words = 0
for P_ in (8, 12, 16):
    Hc = Counter()
    for w in range(2**P_):
        Hc[sum(((w >> t) & 1) != ((w >> ((t + 1) % P_)) & 1) for t in range(P_))] += 1
    words += 2**P_
    okc &= all(Hc[c] == (2 * comb(P_, c) if c % 2 == 0 else 0) for c in range(P_ + 1))
say('S11 XXXV count(C=c) = 2 binom(P,c) for even c, else 0; P=8,12,16:', okc, '| words', words)

# §12 XXXVI: reduced states and active states
for m in (3, 9, 27):
    q = Counter(1 if N(a, b) % 3 == 2 else (0 if N(a, b) % 3 == 1 else None) for a in range(m) for b in range(m))
    active = q[1]**2 + q[0]**2
    say('S12 XXXVI m=%d states 2m^4=%d active %d 32(m/3)^4=%d' % (m, 2 * m**4, active, 32 * (m // 3)**4))
rows = [(-1, -1, 1), (1, -1, 0)]; k = (1, 1, 2)
say('S12 XXXVI kernel vector (1,1,2) annihilated by rows:', [sum(r[i] * k[i] for i in range(3)) for r in rows])

# §13 XXXVII: alternating matching transport x_t = x0 + (-1)^x0 t
cnt = 0; bad = 0
for n in (8, 24, 72):
    for x0 in range(n):
        for sched in ('const', 'alt'):
            x = x0
            for t in range(24):
                pred = x0 + (-1)**x0 * t if sched == 'alt' else (x0 if t % 2 == 0 else x0 + (-1)**x0)
                bad += (x - pred) % n != 0; cnt += 1
                bsel = 0 if sched == 'const' else t % 2
                x = (x + (-1)**(x + bsel)) % n
say('S13 XXXVII position checks', cnt, 'discrepancies', bad)

# §14 XXXVIII: Fourier magnitudes of the phase branch h_j = 2 pi j / L
mx = 0
for n in (8, 24, 72, 216):
    L = n // 2
    for r in range(1, L):
        c = sum(2 * pi * j / L * cmath.exp(-2j * pi * j * r / L) for j in range(L)) / L
        mx = max(mx, abs(abs(c) - pi / (L * sin(pi * r / L))))
say('S14 XXXVIII max |Fourier| discrepancy over all r, n=8..216:', '%.1e' % mx)

# §15 XXXIX: internal norm clock
def v3(x):
    s = 0
    while x % 3 == 0 and x: x //= 3; s += 1
    return s
def clock(a, b, m):
    s = min(v3(a) if a else 99, v3(b) if b else 99); u = (a // 3**s, b // 3**s)
    return 0 if N(*u) % 3 == 1 else 1
okt = True; nz = []
for k in range(1, 5):
    m = 3**k; st = [(a, b) for a in range(m) for b in range(m) if (a, b) != (0, 0)]; nz.append(len(st))
    for a, b in st:
        okt &= clock(*apply(A, (a, b), m), m) == 1 - clock(a, b, m)
        if k > 1 and (a % (m // 3), b % (m // 3)) != (0, 0):
            okt &= clock(a % (m // 3), b % (m // 3), m // 3) == clock(a, b, m)
say('S15 XXXIX nonzero states', nz, '| c(Az)=1-c(z) and reduction compatibility:', okt)

# XLI: norm-one sum/difference multipliers in Z[phi]/9
def rmul(x, y, m): a, b = x; c, d = y; return ((a * c + b * d) % m, (a * d + b * c + b * d) % m)
R9 = list(product(range(9), repeat=2))
one = [u for u in R9 if N(*u) % 9 == 1]
say('S17 XLI norm-one elements of Z[phi]/9:', len(one), '| admissible (u,v)', len(one)**2, '| uncoupled u=v', len(one), '| coupled', len(one)**2 - len(one))

# ΩCLOSURE I: order of B mod 3^k and maximal-period exponents
LB = [order(B, 3**k) for k in range(1, 7)]
say('S18 CLOSURE I order of B mod 3^k:', LB, '| maximal-period exponents', [sum(1 for b in range(L) if gcd(b, L) == 1) for L in LB])

# ΩCLOSURE II: observer rigidity census over lambda in Z[phi]/9 and the 144 couplings
def sub(x, y, m): return ((x[0] - y[0]) % m, (x[1] - y[1]) % m)
gp = Counter(); pw = Counter()
for lam in R9:
    l2 = rmul(lam, lam, 9); f = sub((1, 0), l2, 9); g1 = sub((1, 0), lam, 9); g2 = ((1 + lam[0]) % 9, lam[1])
    c1 = sum(1 for u in one for v in one if rmul(sub(u, v, 9), f, 9) == (0, 0))
    c2 = sum(1 for u in one for v in one if rmul(sub(u, (1, 0), 9), g2, 9) == (0, 0) and rmul(sub(v, (1, 0), 9), g1, 9) == (0, 0))
    gp[c1] += 1; pw[c2] += 1
say('S19 CLOSURE II graph-preserving {count: number of lambda}', dict(sorted(gp.items())), '| pointwise', dict(sorted(pw.items())))

# ΩCLOSURE III: deep state decomposition and mixed readings
okd = True; tot = 0; fib_ok = True
for m in (3, 9, 27, 81):
    M3 = 3 * m; tot += M3 * M3; fib = {}
    for a in range(M3):
        for b in range(M3):
            x, h, y, jj = a % m, a // m, b % m, b // m
            a2, b2 = b, (a + b) % M3
            okd &= (a2 % m, b2 % m) == (y, (x + y) % m) and (a2 // m, b2 // m) == (jj, (h + jj + (x + y) // m) % 3)
            fib.setdefault(((x + jj) % m, y), []).append((a2, b2))
    fib_ok &= all(len(v) == 9 and len(set(v)) == 9 for v in fib.values())
say('S20 CLOSURE III states', tot, '| projection and carry formula:', okd, '| every mixed fibre 9 states, 9 distinct successors:', fib_ok)

# ΩCLOSURE IV: ball counts of the two spatial towers
def ball(dims, r):
    return sum(1 for v in product(*[range(d) for d in dims]) if sum(min(x, d - x) for x, d in zip(v, dims)) <= r)
bal = [ball((27, 27, 27), r) for r in (1, 2, 8)]; elo = [ball((3**7, 3, 3), r) for r in (1, 2, 8)]
say('S21 CLOSURE IV k=3 balanced balls r=1,2,8', bal, 'formula', [(4 * r**3 + 6 * r**2 + 8 * r + 3) // 3 for r in (1, 2, 8)], '| elongated', elo, 'formula 18r-15 (r>=2)', [18 * r - 15 for r in (2, 8)])

# ΩCLOSURE V: invariant lines and planes of g in F3^3
lines = {frozenset({v, tuple((2 * x) % 3 for x in v)}) for v in V3}
inv_lines = sum(1 for L_ in lines if {mulg(v) for v in L_} == set(L_))
planes = set()
for a in proj:
    planes.add(frozenset(v for v in V3 if sum(x * y for x, y in zip(a, v)) % 3 == 0))
inv_planes = sum(1 for Pl in planes if {mulg(v) for v in Pl} == set(Pl))
say('S22 CLOSURE V lines', len(lines), 'invariant', inv_lines, '| planes', len(planes), 'invariant', inv_planes)

# R_k = (Z/3^k)[g]/(g^3 - g + 1) arithmetic
def gmul(x, y, m):
    c = [0] * 5
    for i in range(3):
        for j in range(3): c[i + j] += x[i] * y[j]
    for e in (4, 3):
        t = c[e]; c[e] = 0; c[e - 2] += t; c[e - 3] -= t   # g^3 = g - 1
    return tuple(v % m for v in c[:3])
def val(x, m, k):
    if all(v == 0 for v in x): return None
    s = 0
    while all(v % 3**(s + 1) == 0 for v in x): s += 1
    return s
# ΩCLOSURE VI: triangle and ultrametric violations at k=2
R2 = list(product(range(9), repeat=3)); vals = {x: val(x, 9, 2) for x in R2}
def wt(x, w1): v = vals[x]; return 0 if v is None else (1 if v == 0 else w1)
tri = []; ult = []
for w1 in (0.5, 1, 1.5, 2, 2.5):
    t_ = u_ = 0
    for x in R2:
        for y in R2:
            s = tuple((p + q) % 9 for p, q in zip(x, y)); ds = wt(s, w1)
            t_ += ds > wt(x, w1) + wt(y, w1) + 1e-12; u_ += ds > max(wt(x, w1), wt(y, w1)) + 1e-12
    tri.append(t_); ult.append(u_)
say('S23 CLOSURE VI pairs per weight', len(R2)**2, '| triangle violations', tri, '| ultrametric violations', ult)

# ΩCLOSURE VII: Teichmueller edge bijection and equivariance
def gpow_r(x, e, m):
    r = (1, 0, 0)
    for _ in range(e): r = gmul(r, x, m)
    return r
F27 = list(product(range(3), repeat=3))
teich = {d: gpow_r(d, 27, 9) for d in F27}
def F(x, y):
    d = tuple((q - p) % 3 for p, q in zip(x, y))
    return tuple((t + 3 * s) % 9 for t, s in zip(teich[d], teich[x]))
edges = [(x, y) for x in F27 for y in F27 if x != y]
img = {F(x, y) for x, y in edges}
units = [z for z in R2 if any(v % 3 for v in z)]
eq_bad = 0; checks = 0
for u in F27:
    if not any(u): continue
    for b in F27:
        for (x, y) in edges:
            ux = tuple((p + q) % 3 for p, q in zip(gmul(u, x, 3), b)); uy = tuple((p + q) % 3 for p, q in zip(gmul(u, y, 3), b))
            lhs = F(ux, uy); rhs = tuple((p + 3 * q) % 9 for p, q in zip(gmul(teich[u], F(x, y), 9), teich[b]))
            eq_bad += lhs != rhs; checks += 1
say('S24 CLOSURE VII edges', len(edges), 'distinct images', len(img), 'all units', img == set(units), '| equivariance checks', checks, 'failures', eq_bad)

# ΩCLOSURE VIII: union balls of the 26 roots of unity in R_k
def roots(k):
    m = 3**k
    return {gpow_r(d, 3**(k + 2) if k > 1 else 3, m) for d in F27 if any(d)} if False else None
def union_ball(k, rmax=3):
    m = 3**k
    # Teichmueller lifts of the 26 units: x^(27^k) of any lift
    T = set()
    for d in F27:
        if any(d):
            x = d
            for _ in range(k): x = gpow_r(x, 27, m)
            T.add(x)
    seen = {(0, 0, 0)}; front = [(0, 0, 0)]; sizes = [1]
    for _ in range(rmax):
        nxt = []
        for z in front:
            for t in T:
                w = tuple((p + q) % m for p, q in zip(z, t))
                if w not in seen: seen.add(w); nxt.append(w)
        front = nxt; sizes.append(len(seen))
    return len(T), sizes
say('S25 CLOSURE VIII union balls radii 0..3, k=1..4:', [union_ball(k) for k in (1, 2, 3, 4)])

# ΩCLOSURE IX: invertible matrices mod 3 mapping the axis frame to itself
axes = {tuple(s if i == j else 0 for i in range(3)) for j in range(3) for s in (1, 2)}
inv = surv = 0
for e in product(range(3), repeat=9):
    M = [list(e[0:3]), list(e[3:6]), list(e[6:9])]
    if det3(*M) == 0: continue
    inv += 1
    cols = {tuple(M[i][j] for i in range(3)) for j in range(3)}
    surv += all(apply(M, a, 3) in axes for a in axes)
say('S26 CLOSURE IX invertible 3x3 mod 3', inv, 'axis-preserving', surv)

# ΩCLOSURE X/XI: signed-permutation-invariant coins over Z[phi]/m, conjugation phi -> 1 - phi
def conj(x, m): a, b = x; return ((a + b) % m, (-b) % m)
def nrm(x, m): return rmul(x, conj(x, m), m)
def add(*xs, m=9):
    return (sum(x[0] for x in xs) % m, sum(x[1] for x in xs) % m)
def sc(k, x, m): return ((k * x[0]) % m, (k * x[1]) % m)
def isunit(x): return N(*x) % 3 != 0
def coin_census(m):
    Rm = list(product(range(m), repeat=2)); c_np = c_au = c_cn = c_rs = c_all = 0
    for a in Rm:
        na = nrm(a, m)
        for b in Rm:
            nb = nrm(b, m); ab = add(rmul(a, conj(b, m), m), rmul(b, conj(a, m), m), m=m)
            for c in Rm:
                nc = nrm(c, m)
                e1 = add(na, nb, sc(4, nc, m), m=m) == (1, 0)
                if not e1: continue
                if add(ab, sc(4, nc, m), m=m) != (0, 0): continue
                apb = add(a, b, m=m)
                if add(rmul(apb, conj(c, m), m), rmul(c, conj(apb, m), m), sc(2, nc, m), m=m) != (0, 0): continue
                c_np += 1; au = isunit(a); cn = c != (0, 0); rs = add(a, b, sc(4, c, m), m=m) == (1, 0)
                c_au += au; c_cn += cn; c_rs += rs; c_all += au and cn and rs
    return len(Rm)**3, c_np, c_au, c_cn, c_rs, c_all
say('S27 CLOSURE X coins mod 3 (examined, norm-preserving, a unit, c nonzero, row sum 1, all three):', coin_census(3))
say('S27 CLOSURE X coins mod 9:', coin_census(9))

# ΩCLOSURE XIV: singular values of the staggered curl on the q-torus
for q in (3, 9, 27):
    s = [2 * sqrt(sum(sin(pi * n / q)**2 for n in v)) for v in product(range(q), repeat=3) if any(v)]
    say('S31 CLOSURE XIV q=%d min nonzero %.16g max %.16g' % (q, min(s), max(s)))

# XL: alternating matchings that swap matched clock states and toggle both (A reverses c)
okx = True; uni = []
for n in (4, 8, 12):
    pre_uniform = 0
    for w in range(2**n):
        c = [(w >> i) & 1 for i in range(n)]
        for bsel in (0, 1):
            d = c[:]
            for i in range(bsel, n + bsel, 2):
                p, r = i % n, (i + 1) % n; d[p], d[r] = 1 - c[r], 1 - c[p]
            c = d
        okx &= sum(c) == sum((w >> i) & 1 for i in range(n))
        pre_uniform += len(set(c)) == 1
    uni.append(pre_uniform)
say('S16 XL two-tick weight preserved, n=4,8,12:', okx, '| configurations with uniform two-tick output', uni)

# XV: the backward divergence on the periodic cubic torus q=3 has image = zero-sum fields over every ring
def smith_units(M):
    M = [r[:] for r in M]; rows, cols = len(M), len(M[0]); r0 = 0; diag = []
    for c0 in range(cols):
        piv = next(((i, j) for i in range(r0, rows) for j in range(c0, cols) if abs(M[i][j]) == 1), None)
        if piv is None: break
        i, j = piv; M[r0], M[i] = M[i], M[r0]
        for row in M: row[c0], row[j] = row[j], row[c0]
        for i2 in range(rows):
            if i2 != r0 and M[i2][c0]:
                f = M[i2][c0] * M[r0][c0]; M[i2] = [x - f * y for x, y in zip(M[i2], M[r0])]
        for j2 in range(cols):
            if j2 != c0 and M[r0][j2]:
                f = M[r0][j2] * M[r0][c0]
                for row in M: row[j2] -= f * row[c0]
        diag.append(1); r0 += 1
    rest = any(M[i][j] for i in range(r0, rows) for j in range(r0, cols))
    return len(diag), rest
q = 3; Vt = list(product(range(q), repeat=3)); idx = {v: i for i, v in enumerate(Vt)}
Dm = [[0] * (3 * len(Vt)) for _ in Vt]
for v in Vt:
    for i in range(3):
        e = 3 * idx[v] + i; w = tuple((v[t] - (t == i)) % q for t in range(3))
        Dm[idx[v]][e] += 1; Dm[idx[w]][e] -= 1      # backward difference E_i(v) - E_i(v - e_i)
units_, rest = smith_units(Dm)
say('S32 CLOSURE XV divergence 27x81: unit invariant factors', units_, '| remaining block nonzero:', rest, '(26 units and a zero block means image = zero-sum fields over any commutative ring)')
