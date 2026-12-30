"""exceptional_phase_replay.py -- independent replay and extension of ChatGPT's exceptional phase solution
(records/investigation_archive/2026-12-31_exceptional_phase_solution.md, solver 52efe75c), CB-926.
Python 3, standard library, exact Eisenstein-integer arithmetic. Written from the archive's description; the conventions
(Weyl matrices, character index (a, b, c) -> W(b, -a) in slot c, the order-13 map h) follow ChatGPT's record so that
the results are comparable.

Model: the complex first Tits construction J = M3(C)^3 with cubic N(A, B, C) = det A + det B + det C - tr(ABC).
The elementary abelian group E = 3^3 acts diagonally on the 27 basis vectors v_chi (Weyl matrices in the three slots).
Question: for a linear map H of the character group F3^3, are there phases mu_chi (sixth roots of unity, mu_0 = 1,
mu_{-chi} = conj(mu_chi)) such that v_chi -> mu_chi v_{H chi} preserves N?

Checks:
 1. the polarized cubic T(v1, v2, v3) vanishes unless chi1 + chi2 + chi3 = 0 (E-invariance);
 2. ChatGPT's h (multiplication by g^2 on F27, dual H^-T): every nonzero ratio is a sixth root of unity, and the phase
    system over Z/6 is consistent; ChatGPT's exponents [4,2,0,0,2,0,0,2,2,0,0,0,0] are checked against it;
 3. extension: for EVERY invertible 3x3 matrix over F3 (11232 of them), is the phase system solvable? The existence
    theorem (Part X: N(E)/C(E) = SL3(F3)) predicts solvable exactly for determinant 1.
"""
from itertools import product, combinations_with_replacement
from collections import Counter
import json

# Eisenstein integers x + y w, w^2 = -1 - w
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def neg(a): return (-a[0], -a[1])
def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])
Z, ONE = (0, 0), (1, 0)
W3 = [(1, 0), (0, 1), (-1, -1)]   # 1, w, w^2
ROOTS6 = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]   # zeta^k, zeta = exp(i pi / 3) = 1 + w
assert all(mul(ROOTS6[1], ROOTS6[k]) == ROOTS6[(k + 1) % 6] for k in range(6))

def mat(f): return [[f(i, j) for j in range(3)] for i in range(3)]
def madd(A, B): return mat(lambda i, j: add(A[i][j], B[i][j]))
def mmul(A, B):
    return mat(lambda i, j: add(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])), mul(A[i][2], B[2][j])))
def tr(A): return add(add(A[0][0], A[1][1]), A[2][2])
def det(A):
    s = Z
    for i in range(3):
        s = add(s, mul(mul(A[0][i], A[1][(i + 1) % 3]), A[2][(i + 2) % 3]))
        s = add(s, neg(mul(mul(A[0][i], A[1][(i + 2) % 3]), A[2][(i + 1) % 3])))
    return s
ZERO = mat(lambda i, j: Z)
def weyl(p, q): return mat(lambda i, j: W3[(2 * p * q + q * j) % 3] if i == (j + p) % 3 else Z)

IDX = [(i % 3, (i // 3) % 3, i // 9) for i in range(27)]
def idx(a): return (a[0] % 3) + 3 * (a[1] % 3) + 9 * (a[2] % 3)
V = [[weyl(b, (-a) % 3) if k == c else ZERO for k in range(3)] for (a, b, c) in IDX]
def vadd(x, y): return [madd(x[k], y[k]) for k in range(3)]
def N(x): return add(add(add(det(x[0]), det(x[1])), det(x[2])), neg(tr(mmul(mmul(x[0], x[1]), x[2]))))
def pol(x, y, z):
    s = N(vadd(vadd(x, y), z))
    for t in (vadd(x, y), vadd(x, z), vadd(y, z)): s = add(s, neg(N(t)))
    for t in (x, y, z): s = add(s, N(t))
    return s

# 1. the polarized cubic on all unordered triples, and E-invariance
T = {}
viol = 0
for a, b, c in combinations_with_replacement(range(27), 3):
    v = pol(V[a], V[b], V[c])
    zs = all((IDX[a][i] + IDX[b][i] + IDX[c][i]) % 3 == 0 for i in range(3))
    if v != Z:
        T[(a, b, c)] = v
        viol += not zs
print("nonzero polarized coefficients:", len(T), "| nonzero off zero-sum triples (E-invariance violations):", viol)

def apply(Hm, i):
    a = IDX[i]
    return idx([sum(Hm[r][s] * a[s] for s in range(3)) for r in range(3)])
def det3(Hm):
    return (Hm[0][0] * (Hm[1][1] * Hm[2][2] - Hm[1][2] * Hm[2][1]) - Hm[0][1] * (Hm[1][0] * Hm[2][2] - Hm[1][2] * Hm[2][0])
            + Hm[0][2] * (Hm[1][0] * Hm[2][1] - Hm[1][1] * Hm[2][0])) % 3

REPS = sorted({min(i, idx([-x for x in IDX[i]])) for i in range(1, 27)})   # 13 representatives of +-chi
def var(i):
    """(representative index, sign) with mu_i = zeta^(sign * e_rep); mu_0 = 1."""
    if i == 0: return None
    j = idx([-x for x in IDX[i]])
    r = min(i, j)
    return REPS.index(r), (1 if i == r else -1)

def phase_system(perm):
    """For the map v_chi -> mu_chi v_{perm chi}, N is preserved iff mu_a mu_b mu_c T(v_pa, v_pb, v_pc) = T(v_a, v_b, v_c)
    on every triple: equations e_a + e_b + e_c = k (mod 6) with T(v_pa, v_pb, v_pc) * zeta^k = T(v_a, v_b, v_c), and
    the zero patterns must agree. Returns (rows, failures)."""
    rows, bad = [], 0
    for (a, b, c) in sorted({tuple(sorted(t)) for t in T}):
        u = T[(a, b, c)]
        v = T.get(tuple(sorted((perm[a], perm[b], perm[c]))), Z)
        if v == Z: bad += 1; continue
        k = next((k for k in range(6) if mul(v, ROOTS6[k]) == u), None)
        if k is None: bad += 1; continue
        row = [0] * 13
        for i in (a, b, c):
            vv = var(i)
            if vv: row[vv[0]] += vv[1]
        rows.append(row + [k])
    # coefficients that are zero for (a, b, c) but nonzero after the map are also failures
    inv = {perm[i]: i for i in range(27)}
    for (a, b, c) in T:
        pre = tuple(sorted((inv[a], inv[b], inv[c])))
        if pre not in T: bad += 1
    return rows, bad

def solve_mod(rows, p):
    A = [[x % p for x in r] for r in rows]; rank = 0; piv = []
    for j in range(13):
        i = next((i for i in range(rank, len(A)) if A[i][j]), None)
        if i is None: continue
        A[i], A[rank] = A[rank], A[i]
        inv = pow(A[rank][j], -1, p); A[rank] = [x * inv % p for x in A[rank]]
        for k in range(len(A)):
            if k != rank and A[k][j]:
                f = A[k][j]; A[k] = [(x - f * y) % p for x, y in zip(A[k], A[rank])]
        piv.append(j); rank += 1
    inconsistent = any(all(x == 0 for x in r[:13]) and r[13] for r in A)
    x = [0] * 13
    for i, j in enumerate(piv): x[j] = A[i][13]
    return rank, inconsistent, x

def solvable(Hm):
    """The map v_chi -> mu_chi v_{Hm chi} (Hm acting on the character index) preserves N for some phases."""
    perm = [apply(Hm, i) for i in range(27)]
    rows, bad = phase_system(perm)
    if bad: return False, bad, None
    r2, i2, x2 = solve_mod(rows, 2); r3, i3, x3 = solve_mod(rows, 3)
    if i2 or i3: return False, 0, (r2, r3)
    e = [next(k for k in range(6) if k % 2 == a and k % 3 == b) for a, b in zip(x2, x3)]
    assert all((sum(c * x for c, x in zip(r[:13], e)) - r[13]) % 6 == 0 for r in rows)
    return True, len(rows), {"rank_mod2": r2, "rank_mod3": r3, "exponents": e}

# 2. ChatGPT's map: multiplication by g^2 on F27 in coordinates (x0, x1, x2), g^3 = g - 1, acting on characters by H^-T
Hg = [[0, 2, 0], [0, 1, 2], [1, 0, 1]]           # x -> (-x1, x1 - x2, x0 + x2)
def inv3(M):
    for C in product(range(3), repeat=9):
        Cm = [list(C[0:3]), list(C[3:6]), list(C[6:9])]
        if all(sum(M[i][k] * Cm[k][j] for k in range(3)) % 3 == (i == j) for i in range(3) for j in range(3)): return Cm
Hdual = [list(r) for r in zip(*inv3(Hg))]       # H^-T
ok, n, info = solvable(Hdual)
print("ChatGPT's h (dual H^-T): solvable", ok, "| equations", n, "|", info)
# ChatGPT's formulation is a basis correction: new basis v'_chi = mu_chi v_chi, and the plain permutation
# v'_chi -> v'_{H chi} must preserve N: mu_Ha mu_Hb mu_Hc T(v_Ha, v_Hb, v_Hc) = mu_a mu_b mu_c T(v_a, v_b, v_c).
chat = [4, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 0]
perm = [apply(Hdual, i) for i in range(27)]
def ex(i):
    vv = var(i)
    return 0 if vv is None else vv[1] * chat[vv[0]]
checked = good = 0
for (a, b, c) in T:
    u = T[(a, b, c)]; v = T.get(tuple(sorted((perm[a], perm[b], perm[c]))), Z)
    lhs = (ex(perm[a]) + ex(perm[b]) + ex(perm[c])) % 6; rhs = (ex(a) + ex(b) + ex(c)) % 6
    checked += 1; good += mul(v, ROOTS6[lhs]) == mul(u, ROOTS6[rhs])
print("ChatGPT's basis-correction exponents: triples checked", checked, "| satisfied", good)

# 3. every invertible matrix over F3
tally = Counter()
for C in product(range(3), repeat=9):
    Hm = [list(C[0:3]), list(C[3:6]), list(C[6:9])]
    d = det3(Hm)
    if d == 0: continue
    s, _, _ = solvable(Hm)
    tally[(d, s)] += 1
print("GL3(F3) census (determinant, solvable): count", {str(k): v for k, v in sorted(tally.items())})
