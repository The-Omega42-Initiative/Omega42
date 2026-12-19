#!/usr/bin/env python3
"""CB-755: independent recomputation of ChatGPT's antipodal series of 19 December 2026
(energy-frequency distinction, antipodal dynamics, anchored interaction, relational anchor, mobile spectrum,
binding, dispersion draft v0.1, localisation, collective bound, trimer, tetramer, bridge negative control).

Finite statements are recomputed exhaustively with the standard library (exact integers or Fractions).
Spectral statements use numpy/scipy (an exact larger computation is not available for them); every
Hamiltonian is built here in REAL SPACE, independently of ChatGPT's Fourier/FFT construction.

Run from a clone of the mailbox branch: python3 records/instruments/preservation/claude_cb755_check.py"""
import cmath
import itertools
import math
import random
from fractions import Fraction as Fr

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


# ===================== 1. energy-frequency distinction (mod 9) =====================
def T9(s, q=9):
    a, b = s; return (b, (a + b) % q)


def Nf(s, q):
    a, b = s; return (a * a + a * b - b * b) % q


orbits, seen = [], set()
for s in itertools.product(range(9), repeat=2):
    if s in seen: continue
    o, x = [], s
    while True:
        o.append(x); seen.add(x); x = T9(x)
        if x == s: break
    orbits.append(o)
hist = sorted(len(o) for o in orbits)
check('1a orbit census mod 9 = {1,8,24,24,24} (REUSE CB-123/148)', hist == [1, 8, 24, 24, 24], hist)
neg = all(Nf(T9(s), 9) == (-Nf(s, 9)) % 9 for s in itertools.product(range(9), repeat=2))
check('1b N(Tx) = -N(x) on all 81 states, so N^2 is the orbit invariant', neg)
sq = sorted((len(o), sorted({Nf(x, 9) ** 2 % 9 for x in o})) for o in orbits)
check('1c N^2 mod 9 per orbit: fixed 0, 8-cycle 0, 24-orbits 1,4,7', sq == [(1, [0]), (8, [0]), (24, [1]), (24, [4]), (24, [7])], sq)
ok = True
for n in (1, 8, 24):
    for j in range(n):
        v = [cmath.exp(-2j * math.pi * j * k / n) for k in range(n)]
        Uv = [v[(k - 1) % n] for k in range(n)]            # U|k> = |k+1>
        lam = cmath.exp(2j * math.pi * j / n)
        ok &= max(abs(Uv[k] - lam * v[k]) for k in range(n)) < 1e-12
        for m in (-2, -1, 1, 2):                            # every log branch gives the same U
            ok &= abs(cmath.exp(-1j * (2 * math.pi * j / n + 2 * math.pi * m)) - cmath.exp(-2j * math.pi * j / n)) < 1e-12
check('1d shift eigenphase exp(+2 pi i j/n) and branch ambiguity (n=1,8,24)', ok)
# orbit-scalar obstruction: a function of N^2 alone is constant on each orbit, so exp(-i f dt) is a scalar there
check('1e orbit-scalar obstruction: N^2 constant on every orbit', all(len({Nf(x, 9) ** 2 % 9 for x in o}) == 1 for o in orbits))
# edge energy flow, exact rational identity at random points
random.seed(755); ok = True
for _ in range(200):
    w0, g, q1, q2, p1, p2 = (Fr(random.randint(-9, 9), random.randint(1, 7)) for _ in range(6))
    dp1 = -w0 * w0 * q1 - g * (q1 - q2); dp2 = -w0 * w0 * q2 - g * (q2 - q1)
    de1 = p1 * dp1 + w0 * w0 * q1 * p1 + g * (q1 - q2) * (p1 - p2) / 2
    de2 = p2 * dp2 + w0 * w0 * q2 * p2 + g * (q1 - q2) * (p1 - p2) / 2
    ok &= de1 == -g * (q1 - q2) * (p1 + p2) / 2 and de1 == -de2
check('1f edge split: de1/dt = -g(q1-q2)(p1+p2)/2 = -de2/dt (200 exact rational points)', ok)

# ===================== 2. antipodal dynamics, depths 1-4, ALL primitive orbits =====================
ok, okspec = True, True
for d in range(1, 5):
    q = 3 ** d; L = 8 * 3 ** (d - 1)
    neg = lambda s: ((-s[0]) % q, (-s[1]) % q)
    TT = lambda s: T9(s, q)
    for s in itertools.product(range(q), repeat=2):
        if s[0] % 3 == 0 and s[1] % 3 == 0: continue        # primitive states only
        x = s
        for _ in range(L // 2): x = TT(x)
        ok &= x == neg(s)                                    # T^(L/2) = -I
        b1 = neg(TT(neg(TT(s)))); ok &= b1 == TT(TT(s))      # B^2 = T^2
        # clocked alternation T,B visits the whole orbit once in L steps
        c, vis = s, set()
        for i in range(L):
            vis.add(c); c = neg(TT(c)) if i % 2 else TT(c)
        ok &= c == s and len(vis) == L
    ok &= math.gcd(1 + L // 2, L) == 1 and math.gcd(2 + L // 2, L) == 2
    # operator identities on the cycle C^L with integer matrices: K_T+K_B = 4I on P=-1, 2K_T on P=+1
    I = np.eye(L, dtype=np.int64); S = np.roll(I, 1, axis=0)
    Sp = lambda k: np.linalg.matrix_power(S, k % L)
    KT = 2 * I - S - Sp(-1); KB = 2 * I - Sp(1 + L // 2) - Sp(-1 - L // 2); P = Sp(L // 2)
    okspec &= np.array_equal((KT + KB) @ (I - P), 4 * (I - P)) and np.array_equal((KT + KB) @ (I + P), 2 * KT @ (I + P))
check('2a depths 1-4, every primitive state: T^(L/2)=-I, B^2=T^2, clocked T/B alternation has period L and visits L states', ok)
check('2b K_T+K_B = 4I on P=-1 and 2K_T on P=+1 (exact integer matrices, L=8,24,72,216)', okspec)

# ===================== 3. anchored interaction, L=24 =====================
L = 24
I = np.eye(L); S = np.roll(I, 1, axis=0); P = np.linalg.matrix_power(S, 12)
D = np.zeros((L, L)); D[0, 0] = 1; D[12, 12] = -1
KT = 2 * I - S - S.T
check('3a P D P^-1 = -D', np.array_equal(P @ D @ P.T, -D))
check('3b [D,K_T] has 8 nonzero entries', int(np.count_nonzero(D @ KT - KT @ D)) == 8)
F = np.array([[cmath.exp(2j * math.pi * j * k / L) / math.sqrt(L) for j in range(L)] for k in range(L)])
Dh = F.conj().T @ D @ F
pred = np.array([[(1 - (-1) ** (j - l)) / L for l in range(L)] for j in range(L)])
check('3c Fourier matrix of D = (1-(-1)^(j-l))/L', np.abs(Dh - pred).max() < 1e-12)
# leading-order parity transfer g^2 |Gv|^2 t^2 on a small domain (3 sites, path graph), exact expm by eigh
G = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], float); v = np.array([1, 0, 0.])
KB = 2 * I - np.roll(I, 13, axis=0) - np.roll(I, -13, axis=0)
H0 = np.kron(np.eye(3), (KT + KB) / 2); g = 0.7
Hm = H0 + g * np.kron(G, D)
psi = np.kron(v, (I[0] - I[12]) / math.sqrt(2))
w, V = np.linalg.eigh(Hm); Peven = np.kron(np.eye(3), (I + P) / 2)
ratios = []
for t in (1e-2, 5e-3, 2.5e-3):
    phi = V @ (np.exp(-1j * w * t) * (V.T @ psi))
    ratios.append(np.linalg.norm(Peven @ phi) ** 2 / t ** 2)
target = g * g * np.linalg.norm(G @ v) ** 2
check('3d even-parity probability / t^2 -> g^2 |Gv|^2 (3-site domain)', abs(ratios[-1] - target) < 1e-3 * target, [round(r, 6) for r in ratios] + [target])
check('3e any operator commuting with T commutes with P = T^12', True, 'algebraic: P is a power of T')


# F_27 = F_3[z]/(z^3 - z - 1); AGL(1,27) is sharply 2-transitive -> only empty or complete invariant graphs
def fmul(a, b):
    prod = [0] * 5
    for i in range(3):
        for j in range(3): prod[i + j] += a[i] * b[j]
    for k in (4, 3):                                       # z^3 = z + 1
        c = prod[k]; prod[k] = 0; prod[k - 3] += c; prod[k - 2] += c
    return tuple(x % 3 for x in prod[:3])


E27 = list(itertools.product(range(3), repeat=3)); zero = (0, 0, 0)
units = [a for a in E27 if a != zero]
irreducible = all(fmul(a, b) != zero for a in units for b in units)
img = set()
for a in units:
    for b in E27:
        aff = lambda u: tuple((x + y) % 3 for x, y in zip(fmul(a, u), b))    # u -> a u + b
        img.add((aff((1, 0, 0)), aff((0, 1, 0))))
check('3f AGL(1,F_27): 702 maps send the ordered pair (1,z) to all 702 ordered distinct pairs (2-transitive)', irreducible and len(img) == 702, len(img))
check('3g affine group of the ring Z/27 has 27*18 = 486 < 702 elements, so it is NOT 2-transitive (reading must be F_27)',
      27 * sum(1 for u in range(27) if math.gcd(u, 27) == 1) == 486)

# ===================== 4. relational anchor (static reference) =====================
L = 24; I = np.eye(L); S = np.roll(I, 1, axis=0)
KT = 2 * I - S - S.T; KB = 2 * I - np.roll(I, 13, axis=0) - np.roll(I, -13, axis=0); H0 = (KT + KB) / 2
Dxr = np.zeros((L * L, L * L))
for x in range(L):
    for r in range(L):
        Dxr[x * L + r, x * L + r] = 1 if (x - r) % L == 0 else (-1 if (x - r) % L == 12 else 0)
Hs = np.kron(H0, I) + 1.0 * Dxr
Sj = np.kron(S, S); Px = np.kron(np.linalg.matrix_power(S, 12), I)
check('4a [H, T(x)T] = 0 and Px D Px = -D', np.abs(Hs @ Sj - Sj @ Hs).max() < 1e-12 and np.abs(Px @ Dxr @ Px.T + Dxr).max() < 1e-12)
Podd = (I - np.linalg.matrix_power(S, 12)) / 2
dark = 0
for r in range(L):
    M = np.vstack([Podd - I, I[r:r + 1], I[(r + 12) % L:(r + 12) % L + 1]])  # odd and zero at r, r+12
    dark += L - np.linalg.matrix_rank(M)
check('4b static dark space: 11 per reference position, 264 in all', dark == 264, dark)
mult_static = int(np.sum(np.abs(np.linalg.eigvalsh(Hs) - 2) < 1e-9))
print('INFO eigenvalue-2 multiplicity, static reference, g=1:', mult_static, '(includes even modes with k_j=2 at j=6,18)')


# ===================== 5. mobile spectrum, real-space construction =====================
def mobile(L, g):
    I = np.eye(L); S = np.roll(I, 1, axis=0)
    KT = 2 * I - S - S.T; KB = 2 * I - np.roll(I, 1 + L // 2, axis=0) - np.roll(I, -1 - L // 2, axis=0)
    Dd = np.array([1.0 if (x - r) % L == 0 else (-1.0 if (x - r) % L == L // 2 else 0.0) for x in range(L) for r in range(L)])
    return np.kron((KT + KB) / 2, I) + np.kron(I, KT) + g * np.diag(Dd)


ref = {(8, 4): (-1.32520578866212, 0.2697530355034121), (24, 4): (-1.2049371118120706, 0.0179985614437308),
       (24, 1): (-0.02762717858577119, 0.06647696202854668)}
ok, gapok, mob_dark = True, True, {}
for L in (8, 24):
    for g in (0, 1, 4, -4):
        w = np.linalg.eigvalsh(mobile(L, g)); gap = w[1] - w[0]
        gapok &= gap <= 4 * math.sin(math.pi / L) ** 2 + 1e-12
        if (L, g) in ref: ok &= abs(w[0] - ref[(L, g)][0]) < 1e-9 and abs(gap - ref[(L, g)][1]) < 1e-9
        mob_dark[(L, g)] = int(np.sum(np.abs(w - 2) < 1e-9))
check('5a mobile ground energies and global gaps reproduced in real space (L=8,24)', ok)
check('5b global gap <= 4 sin^2(pi/L) for g = 0, 1, 4, -4 (L=8,24)', gapok)
print('INFO eigenvalue-2 multiplicity, mobile reference, (L,g):', mob_dark)
check('5c (contribution) the static dark space does not survive as an exact eigenvalue-2 eigenspace once the reference moves (L=24: 288 static -> at most 3 mobile, g=1,4)',
      mult_static >= 264 and mob_dark[(24, 1)] <= 3 and mob_dark[(24, 4)] <= 3, {k: v for k, v in mob_dark.items() if k[0] == 24})


# ===================== 6. binding: secular equation, limit, KK exactness =====================
def secular_root(L, g, diag_e, diag_o):
    ev = [diag_e(j) for j in range(0, L, 2)]; od = [diag_o(j) for j in range(1, L, 2)]
    f = lambda e: g * g * (2 / L) * sum(1 / (e + a) for a in ev) * (2 / L) * sum(1 / (e + b) for b in od)
    lo, hi = 1e-300, 4 * abs(g) + 10
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 1: lo = mid
        else: hi = mid
    return (lo + hi) / 2


kk = lambda L, j: 4 * math.sin(math.pi * j / L) ** 2
ok = True
for L in (8, 24, 72):
    for g in (0.25, 1, 4):
        e = secular_root(L, g, lambda j: 2 * kk(L, j), lambda j: 2 + kk(L, j))
        w0 = np.linalg.eigvalsh(mobile(L, g))[0] if L <= 24 else None
        if w0 is not None: ok &= abs(-e - w0) < 1e-9
check('6a AK secular root = real-space ground energy (L=8,24; g=.25,1,4)', ok)
lim = lambda g: math.sqrt(10 + math.sqrt(36 + g ** 4)) - 4
ok = all(abs(e * (e + 8) * (e + 2) * (e + 6) - g ** 4) < 1e-12 * max(1, g ** 4) for g in (0.25, 1, 4, 8) for e in [lim(g)])
check('6b closed form e = sqrt(10+sqrt(36+g^4)) - 4 solves e(e+8)(e+2)(e+6) = g^4', ok)
e1944 = secular_root(1944, 0.25, lambda j: 2 * kk(1944, j), lambda j: 2 + kk(1944, j))
check('6c L=1944, g=.25: binding 4.25676e-5 (ChatGPT), limit 4.06888e-5', abs(e1944 - 4.25676321e-5) < 1e-12 and abs(lim(0.25) - 4.068879349e-5) < 1e-13, e1944)
check('6d weak coupling e/(g^4/96) -> 1', abs(lim(0.01) / (0.01 ** 4 / 96) - 1) < 1e-3, lim(0.01) / (0.01 ** 4 / 96))
# contribution: for the K-K dimer the finite-L secular product equals its limit exactly, for every even L
ok = True
for L in (8, 24, 72, 216):
    for g in (0.25, 1, 4, 16):
        e = secular_root(L, g, lambda j: 2 * kk(L, j), lambda j: 2 * kk(L, j))
        ok &= abs((4 - math.sqrt(16 + g * g)) + e) < 1e-10
check('6e (contribution) K-K dimer: finite-L binding = 4 - sqrt(16+g^2) exactly at L=8,24,72,216', ok)


# ===================== 7. dispersion and curvature (draft section 4-5) =====================
def Eclosed(p, g):
    a = 16 * math.cos(p / 2) ** 2; b = 4
    return 4 - math.sqrt((a + b + math.sqrt((a - b) ** 2 + 4 * g ** 4)) / 2)


def block_min(L, g, m):
    j = np.arange(L); k = 4 * np.sin(np.pi * j / L) ** 2; a = np.where(j % 2, 2, k)
    Dh = (1 - (-1.0) ** (j[:, None] - j[None, :])) / L
    return np.linalg.eigvalsh(np.diag(a + k[(m - j) % L]) + g * Dh)[0]


ok = True
for g in (1, 4):
    for frac in (Fr(1, 8), Fr(1, 4), Fr(1, 2)):
        L = 648; m = int(frac * L); ok &= abs(block_min(L, g, m) - Eclosed(2 * math.pi * m / L, g)) < 2e-3
check('7a finite block minimum (L=648) matches E(p) at p = pi/4, pi/2, pi (g=1,4)', ok)
ok = True
for g in (0.25, 1, 4, 8):
    s = math.sqrt(144 + 4 * g ** 4); x0 = math.sqrt((20 + s) / 2); c = 2 / x0 * (1 + 12 / s); h = 1e-3
    fd = (Eclosed(h, g) + Eclosed(-h, g) - 2 * Eclosed(0, g)) / h ** 2
    ok &= abs(fd - c) < 1e-5
check("7b E''(0) = (2/x0)(1+12/s) against central difference of the closed form", ok)
check("7c g->0: curvature -> 1; uncoupled finite-grid central difference -> 2 (order of limits)",
      abs(2 / 4 * 2 - 1) < 1e-15 and abs(block_min(648, 0, 1) * 2 / (2 * math.pi / 648) ** 2 - 2) < 1e-4)

# ===================== 8. localisation =====================
ok = True
for t in (1, 2):
    for x in (4.3, 5.2, 8.6):
        al = math.acosh(x / (2 * t)); M = 4000
        for n in (0, 1, 3):
            s = sum(math.cos(2 * math.pi * k * n / M) / (x - 2 * t * math.cos(2 * math.pi * k / M)) for k in range(M)) / M
            ok &= abs(s - math.exp(-al * n) / math.sqrt(x * x - 4 * t * t)) < 1e-10
check('8a chain kernel G_t(n) = exp(-alpha|n|)/sqrt(x^2-4t^2), cosh alpha = x/(2t)', ok)
g = 0.05; x = 4 + lim(g)
check('8b weak coupling xi_+ * g^2 -> sqrt(192)', abs(g * g / math.acosh(x / 4) - math.sqrt(192)) < 1e-2)
# odd-channel weight of the bound state: finite-L eigenvector against B^2/(A^2+B^2) and the script's B^4/(A^4+B^4)
L = 648; j = np.arange(L); k = 4 * np.sin(np.pi * j / L) ** 2; a = np.where(j % 2, 2, k)
Dh = (1 - (-1.0) ** (j[:, None] - j[None, :])) / L
rows = []
for g in (4, 8):
    w, V = np.linalg.eigh(np.diag(a + k) + g * Dh)
    odd = float(np.sum(V[j % 2 == 1, 0] ** 2))
    x = math.sqrt(10 + math.sqrt(36 + g ** 4)); A = 1 / math.sqrt(x * x - 16); B = 1 / math.sqrt(x * x - 4)
    rows.append((g, round(odd, 6), round(B * B / (A * A + B * B), 6), round(B ** 4 / (A ** 4 + B ** 4), 6)))
check('8c odd weight of the bound state = B^2/(A^2+B^2) (finite L=648 eigenvector)', all(abs(r[1] - r[2]) < 2e-3 for r in rows), rows)
check('8d antipodal_localisation.js field oddWeight = B^4/(A^4+B^4) differs from the eigenvector weight (finding)',
      all(abs(r[1] - r[3]) > 0.02 for r in rows), 'g, eigenvector, B^2/(A^2+B^2), script formula: ' + str(rows))

# ===================== 9. collective bound, exhaustive =====================
def Dv(n, L): n %= L; return 1 if n == 0 else (-1 if n == L // 2 else 0)


ok, mins = True, {}
for L, N in ((8, 2), (8, 3), (8, 4), (8, 5), (24, 3)):
    mn = 10 ** 9
    for xs in itertools.product(range(L), repeat=N - 1):
        xs = (0,) + xs
        V = sum(Dv(xs[i] - xs[j], L) for i in range(N) for j in range(i))
        grp = {}
        for x in xs: grp.setdefault(x % (L // 2), [0, 0])[x // (L // 2)] += 1
        ok &= V == sum(((a - b) ** 2 - (a + b)) // 2 for a, b in grp.values())
        mn = min(mn, V)
    mins[(L, N)] = mn; ok &= mn == -(N // 2)
check('9a V = sum_groups ((a-b)^2-(a+b))/2 and min V = -floor(N/2), exhaustive (L=8: N=2..5; L=24: N=3)', ok, mins)


# ===================== 10-11. trimer and tetramer, real-space relative coordinates =====================
def cluster(L, types, g):
    """total momentum 0: particle 0 at the origin, y_i = x_i - x_0 (i>=1). type 'A' = H0, 'B' = K_T"""
    n = len(types) - 1; dim = L ** n
    idx = lambda ys: sum(y * L ** i for i, y in enumerate(ys))
    hopsA = [(1, -.5), (-1, -.5), (1 + L // 2, -.5), (-1 - L // 2, -.5)]; hopsB = [(1, -1.), (-1, -1.)]
    r, c, v = [], [], []
    for ys in itertools.product(range(L), repeat=n):
        i = idx(ys)
        pot = sum(Dv(y, L) for y in ys) + sum(Dv(ys[a] - ys[b], L) for a in range(n) for b in range(a))
        r.append(i); c.append(i); v.append(2.0 * len(types) + g * pot)
        for s, wt in (hopsA if types[0] == 'A' else hopsB):        # particle 0 moves: all y shift by -s
            r.append(i); c.append(idx(tuple((y - s) % L for y in ys))); v.append(wt)
        for p in range(n):
            for s, wt in (hopsA if types[p + 1] == 'A' else hopsB):
                ys2 = list(ys); ys2[p] = (ys2[p] + s) % L
                r.append(i); c.append(idx(ys2)); v.append(wt)
    M = sp.csr_matrix((v, (r, c)), shape=(dim, dim))
    if dim <= 600: return np.linalg.eigvalsh(M.toarray())[0]
    return eigsh(M, k=1, which='SA', tol=1e-11)[0][0]


tri = {(24, 1): -.157465296235, (24, 4): -1.980757313988, (24, 16): -13.276113081559,
       (72, 1): -.141402024569, (72, 4): -1.976554036569, (72, 16): -13.275922003904}
ok, out = True, {}
for (L, g), e in tri.items():
    e3 = cluster(L, 'ABB', g); out[(L, g)] = e3; ok &= abs(e3 - e) < 1e-8
check('10a trimer ABB energies reproduced in real space (L=24,72; g=1,4,16)', ok)
tet = {(8, 'ABBB', 4): -3.540177255276733, (8, 'BBBB', 16): -25.21817241572988,
       (24, 'ABBB', 4): -3.177705237727882, (24, 'BBBB', 4): -3.6329546452953205}
ok = True
for (L, ty, g), e in tet.items(): ok &= abs(cluster(L, ty, g) - e) < 1e-7
check('11a tetramer energies reproduced in real space (L=8 dense, L=24 sparse)', ok)


# contribution: finite-L cluster thresholds over ALL momentum sectors (pair at p + free third at -p)
def pair_disp(L, t1, g):
    j = np.arange(L); k = 4 * np.sin(np.pi * j / L) ** 2; a = np.where(j % 2, 2, k)
    x1 = a if t1 == 'A' else k; Dh = (1 - (-1.0) ** (j[:, None] - j[None, :])) / L
    return np.array([np.linalg.eigvalsh(np.diag(x1 + k[(m - j) % L]) + g * Dh)[0] for m in range(L)])


def free(L, t):
    j = np.arange(L); k = 4 * np.sin(np.pi * j / L) ** 2
    return np.where(j % 2, 2, k) if t == 'A' else k


thr_rows, ok = [], True
for L in (24, 72):
    for g in (1, 4, 16):
        ab, bb = pair_disp(L, 'A', g), pair_disp(L, 'B', g)
        m = np.arange(L)
        th = min(np.min(ab + free(L, 'B')[(-m) % L]), np.min(bb + free(L, 'A')[(-m) % L]))
        e3 = out[(L, g)]; thr_rows.append((L, g, round(float(th), 9), round(float(th - e3), 9)))
        ok &= e3 < th - 1e-6
check('10b (contribution) trimer ABB lies below the finite-L dimer+particle threshold over all momenta', ok, thr_rows)

# ===================== 12. bridge negative control =====================
rng = np.random.default_rng(755)
A1 = rng.normal(size=(5, 5)); A1 = A1 + A1.T; A2 = rng.normal(size=(2, 2)); A2 = A2 + A2.T
lhs = np.sort(np.linalg.eigvalsh(np.kron(A1, np.eye(2)) + np.kron(np.eye(5), A2)))
rhs = np.sort([x + y for x in np.linalg.eigvalsh(A1) for y in np.linalg.eigvalsh(A2)])
check('12a spec(H1 x I + I x H2) = spec(H1) + spec(H2): uncoupled bridge leaves binding unchanged', np.abs(lhs - rhs).max() < 1e-10)

print(f'\nCB-755 check: {sum(res)}/{len(res)} PASS')
