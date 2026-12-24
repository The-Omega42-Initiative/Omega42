#!/usr/bin/env python3
"""CB-829: OmegaPHYSICS II, III, III-B recomputed; exact proof of the two-qutrit entanglement rhythm in Z[zeta_9];
eigenphase multiplicities of the two-qutrit Weil unitary; the coupled worlds as a qutrit circuit (mod 3: four qutrits). numpy + stdlib."""
import numpy as np, itertools, math, sys
from fractions import Fraction
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
# ---------- PHYSICS II: synchronized refinement I: coarse Fourier j -> fine Fourier j; S_f^3 I = I S_c; images of I and J orthogonal for j != 0
L = 24
def fourier(n, j): return np.exp(2j * np.pi * j * np.arange(n) / n) / math.sqrt(n)
S = lambda n: np.roll(np.eye(n), 1, axis=0)
js = list(range(-L // 2, L // 2))
Fc = np.array([fourier(L, j) for j in js]).T; Ff = np.array([fourier(3 * L, j) for j in js]).T
I = Ff @ Fc.conj().T
J = np.zeros((3 * L, L)); [J.__setitem__((r + t * L, r), 1 / math.sqrt(3)) for r in range(L) for t in range(3)]
ok = np.allclose(I.conj().T @ I, np.eye(L)) and np.allclose(np.linalg.matrix_power(S(3 * L), 3) @ I, I @ S(L)) and np.allclose(S(3 * L) @ J, J @ S(L))
# for nonzero j, I e_j and J e_j are orthogonal
okorth = all(abs(np.vdot(I @ fourier(L, j), J @ fourier(L, j))) < 1e-12 for j in js if j != 0)
check('P2 synchronized refinement: I isometry, S_f^3 I = I S_c; native J: S_f J = J S_c; images orthogonal for every nonzero signed j', ok and okorth, 'L = 24 -> 72')
# ---------- PHYSICS III: exact arithmetic in Z[zeta_9] (group ring of C9, reduced mod Phi_9 = x^6 + x^3 + 1)
def cmul(x, y):
    z = [0] * 9
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b: z[(i + j) % 9] += a * b
    return z
def cadd(x, y): return [a + b for a, b in zip(x, y)]
def conj(x): return [x[(-i) % 9] for i in range(9)]
def reduce_phi9(x):   # reduce a polynomial of degree < 9 modulo x^6 + x^3 + 1 (cyclic relation x^9 = 1 already applied)
    c = list(x) + [0] * (9 - len(x))
    for deg in range(8, 5, -1):
        a = c[deg]
        if a: c[deg] -= a; c[deg - 3] -= a; c[deg - 6] -= a
    return c[:6]
def is_int(x, n):     # x equals the integer n in Q(zeta_9)
    r = reduce_phi9(x); return r[0] == n and all(v == 0 for v in r[1:])
N = 9
K = [[[0] * 9 for _ in range(N)] for _ in range(N)]
for q in range(N):
    for p in range(N):
        K[q][p][(q * q - q * p + 5 * p * p) % 9] = 1          # U = K / 3, U(q,p) = exp(2 pi i (q^2 - q p + 5 p^2)/9)/3
def matmul(A, B):
    C = [[[0] * 9 for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for k in range(N):
            if any(A[i][k]):
                for j in range(N): C[i][j] = cadd(C[i][j], cmul(A[i][k], B[k][j]))
    return C
P = [[[1 if (i == j and t == 0) else 0 for t in range(9)] for j in range(N)] for i in range(N)]
pur, ok12 = [], True
for t in range(13):
    # purity of column p of U^t = (K^t)/3^t under q = 3a + b: sum_{a,c} |sum_b V[3a+b,p] conj V[3c+b,p]|^2, with V = K^t; scale 3^(4t)
    row = []
    for p in range(N):
        tot = [0] * 9
        for a in range(3):
            for c in range(3):
                s = [0] * 9
                for b in range(3): s = cadd(s, cmul(P[3 * a + b][p], conj(P[3 * c + b][p])))
                tot = cadd(tot, cmul(s, conj(s)))
        scale = 3 ** (4 * t)
        row.append(Fraction(1) if is_int(tot, scale) else (Fraction(1, 3) if is_int(tot, scale // 3 if t else 0) and t else None))
    pur.append(row)
    if t == 12:
        c00 = P[0][0]; ok12 = all((reduce_phi9(P[i][j]) == [0] * 6 if i != j else reduce_phi9(P[i][i]) == reduce_phi9(c00)) for i in range(N) for j in range(N)) and is_int(cmul(c00, conj(c00)), 3 ** 24)
    P = matmul(P, K)
rhythm = all(all(v == (Fraction(1) if t % 2 == 0 else Fraction(1, 3)) for v in pur[t]) for t in range(13))
check('P3 exact (Z[zeta_9]): every basis input has reduced purity 1 at even t and 1/3 (maximal entanglement) at odd t, t = 0..12; U^12 = phase * I exactly, so the rhythm holds for all t', rhythm and ok12, [str(pur[t][0]) for t in range(13)])
# eigenphase multiplicities (numerical)
U = np.array([[np.exp(2j * np.pi * ((q * q - q * p + 5 * p * p) % 9) / 9) / 3 for p in range(9)] for q in range(9)])
ev = np.linalg.eigvals(U); ph = np.round((np.angle(ev) / (2 * np.pi)) * 24) % 24
mult = {int(k): int(v) for k, v in zip(*np.unique(ph, return_counts=True))}
check('P3b eigenphases of the two-qutrit unitary are 24th roots of unity times a global phase; multiplicities', abs(np.linalg.det(U)) - 1 < 1e-9 and sum(mult.values()) == 9 and all(abs(np.exp(2j*np.pi*np.round(np.angle(e)/(2*np.pi)*24)/24) - e) < 1e-6 for e in ev), mult)
# ---------- PHYSICS III-B: probability refinement
q = lambda x: x * x
p1 = q(.5) / (q(.5) + q(.5)); p1split = 3 * q(.5 / 3) / (3 * q(.5 / 3) + q(.5))
eps = .5; w = lambda x: x * (1 + eps * math.cos(2 * math.pi * math.log(x, 3)))
okb = math.isclose(p1, .5) and math.isclose(p1split, .25) and all(math.isclose(3 * w(x / 3), w(x)) for x in (.9, .5, .123, .01))
check('P3B quartic rule: 1/2 becomes 1/4 after a ternary split; w(x) = x[1 + eps cos(2 pi log_3 x)] is invariant under equal ternary refinement', okb, (p1, p1split))
# ---------- coupled worlds as a qutrit circuit: mod 3 needs four qutrits (a, b, c, d); gates: SWAP-SUM on each world and a product-add
def circuit(x, e, m):
    a, b, c, d = x
    t = (e * b * d) % m                       # product-add ancilla-free: computed from b, d before they move
    a, b = b, (a + b) % m                     # world 1: SWAP then SUM
    c, d = d, (c + d) % m                     # world 2
    return (a, (b + t) % m, c, (d + t) % m)   # PRODUCT-ADD of the old b*d into both second registers
def T(x, e, m):
    a, b, c, d = x; h = e * b * d; return (b, (a + b + h) % m, d, (c + d + h) % m)
okc = all(circuit(x, e, m) == T(x, e, m) for m in (3, 9) for e in (1, 3) for x in itertools.product(range(m), repeat=4))
# census mod 3 for e = 1: the five-cycle and the 40-cycle are visible on four qutrits
seen, cen = set(), {}
for s in itertools.product(range(3), repeat=4):
    if s in seen: continue
    x, n = s, 0
    while x not in seen: seen.add(x); x = T(x, 1, 3); n += 1
    cen[n] = cen.get(n, 0) + 1
check('C1 circuit (SWAP-SUM per world, then PRODUCT-ADD of b*d) equals T_e; on four qutrits (mod 3, e = 1) the census is {1:2, 2:1, 5:1, 8:4, 40:1}', okc and dict(sorted(cen.items())) == {1: 2, 2: 1, 5: 1, 8: 4, 40: 1}, dict(sorted(cen.items())))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
