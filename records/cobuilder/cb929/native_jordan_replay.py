"""native_jordan_replay.py -- independent replay of ChatGPT's native Jordan qualification R169
(records/investigation_archive/2026-12-31_native_jordan_qualification.md, source 58116e3e), CB-929.
Python 3, standard library, exact arithmetic. My own construction of the product (from the cubic norm by the standard
sharp map), not ChatGPT's product formula.

Domain basis: D_a = sum_chi zeta^(e_chi) w^(<a, chi>) v_chi for a in F27, with ChatGPT's published phase exponents
e = [4,2,0,0,2,0,0,2,2,0,0,0,0] (basis-correction convention, signs on -chi), v_chi the Weyl basis of the complex Tits
model (as in CB-926). Checks:
 1. every polarized coefficient Tri(D_a, D_b, D_c) is a real integer (the basis is real for the cubic);
 2. G+ covariance: the cubic is invariant under the 27 translations and under multiplication by h = g^2;
    and NOT invariant under negation (the orientation obstruction);
 3. the unit is proportional to the all-ones vector; the trace form is a multiple of the dot product;
 4. the Jordan algebra built from the norm: commutativity, the Jordan identity, the adjoint identity (x#)# = N(x) x,
    and T(x, x#) = 3 N(x), on random integer vectors.
"""
import random, sys
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, permutations
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/cb926')
import exceptional_phase_replay as E   # Eisenstein arithmetic, Tits cubic, Weyl basis, F27 indexing (CB-926)

chat = [4, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 0]
def phase_of(i):
    vv = E.var(i)
    return 0 if vv is None else (vv[1] * chat[vv[0]]) % 6
def scal(c, x): return [[[E.mul(c, v) for v in row] for row in A] for A in x]
D = []
for a in E.IDX:
    acc = [E.ZERO, E.ZERO, E.ZERO]
    for i, chi in enumerate(E.IDX):
        c = E.mul(E.ROOTS6[phase_of(i)], E.W3[sum(x * y for x, y in zip(a, chi)) % 3])
        acc = E.vadd(acc, scal(c, E.V[i]))
    D.append(acc)

# 1. polarized coefficients (pol = 6 Tri for distinct-index sums; use the symmetric trilinear Tri = pol/6)
Tri = {}
nonreal = 0
for a, b, c in combinations_with_replacement(range(27), 3):
    v = E.pol(D[a], D[b], D[c])
    if v[1] != 0: nonreal += 1
    Tri[(a, b, c)] = Fr(v[0], 6)
print("polarized coefficients: %d, non-real: %d" % (len(Tri), nonreal))
def T3(a, b, c): return Tri[tuple(sorted((a, b, c)))]

# 2. covariance under translations, h, and negation
def perm_of(f): return [E.idx(f(E.IDX[i])) for i in range(27)]
def invariant(p): return all(T3(p[a], p[b], p[c]) == v for (a, b, c), v in Tri.items())
trans = [perm_of(lambda x, t=t: tuple((x[k] + t[k]) % 3 for k in range(3))) for t in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
hmul = perm_of(lambda x: ((-x[1]) % 3, (x[1] - x[2]) % 3, (x[0] + x[2]) % 3))
negp = perm_of(lambda x: tuple((-v) % 3 for v in x))
print("invariant under the three generating translations:", [invariant(p) for p in trans])
print("invariant under multiplication by h = g^2:", invariant(hmul), "| under negation:", invariant(negp))

# 3. the Jordan algebra from the norm, in the 27 domain coordinates
n = 27
TT = [[[T3(a, b, c) for c in range(n)] for b in range(n)] for a in range(n)]
def tri_vec(x, y):
    """the vector k -> Tri(x, y, e_k)"""
    out = [Fr(0)] * n
    for a in range(n):
        if x[a] == 0: continue
        for b in range(n):
            if y[b] == 0: continue
            f = x[a] * y[b]; row = TT[a][b]
            for k in range(n):
                if row[k]: out[k] += f * row[k]
    return out
def tri(x, y, z): return sum(u * v for u, v in zip(tri_vec(x, y), z))
def Nx(x): return tri(x, x, x)
ones = [Fr(1)] * n
N1 = Nx(ones)
scale = 1 / N1
def Nn(x): return scale * Nx(x)
def trin(x, y, z): return scale * tri(x, y, z)
def trin_vec(x, y): return [scale * v for v in tri_vec(x, y)]
e = ones
Tr = lambda x: 3 * sum(u * v for u, v in zip(trin_vec(e, e), x))
basis = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
TE = trin_vec(e, e); EV = [trin_vec(e, basis[a]) for a in range(n)]
G = [[9 * TE[a] * TE[b] - 6 * EV[a][b] for b in range(n)] for a in range(n)]
print("N(ones) =", N1, "| trace form diagonal values:", sorted({G[i][i] for i in range(n)}), "off-diagonal:", sorted({G[i][j] for i in range(n) for j in range(n) if i != j}))
def solve(Gm, rhs):
    M = [row[:] + [r] for row, r in zip(Gm, rhs)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [v / pv for v in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]; M[i] = [u - f * v for u, v in zip(M[i], M[c])]
    return [M[i][n] for i in range(n)]
def sharp(x): return solve(G, [3 * v for v in trin_vec(x, x)])
def S(x): return 3 * trin(e, x, x)
def square(x):
    xs = sharp(x); t = Tr(x); s = S(x)
    return [xs[i] + t * x[i] - s * e[i] for i in range(n)]
def jp(x, y):
    xy = [a + b for a, b in zip(x, y)]
    q = square(xy); a = square(x); b = square(y)
    return [(q[i] - a[i] - b[i]) / 2 for i in range(n)]
rnd = random.Random(929)
cnt = {"unit": 0, "commutative": 0, "jordan": 0, "adjoint": 0, "norm_trace": 0}
TRIALS = 12
for _ in range(TRIALS):
    x = [Fr(rnd.randint(-2, 2)) for _ in range(n)]; y = [Fr(rnd.randint(-2, 2)) for _ in range(n)]
    cnt["unit"] += jp(e, x) == x
    xy = jp(x, y); cnt["commutative"] += xy == jp(y, x)
    x2 = square(x)
    cnt["jordan"] += jp(jp(x2, y), x) == jp(x2, jp(y, x))
    xs = sharp(x); cnt["adjoint"] += sharp(xs) == [Nn(x) * v for v in x]
    Txs = sum(xs[i] * G[i][j] * x[j] for i in range(n) for j in range(n))
    cnt["norm_trace"] += Txs == 3 * Nn(x)
print("on %d random integer pairs:" % TRIALS, cnt)

# 5. the coefficients on the 12 G+ orbits of cubic monomials (R168), from the representatives in sorted order
F = E.IDX
SQ = set()
g = (0, 1, 0); pw = [(1, 0, 0)]
def fmul(a, b):
    c = [0] * 5
    for i in range(3):
        for j in range(3): c[i + j] += a[i] * b[j]
    for k in (4, 3): c[k - 2] += c[k]; c[k - 3] -= c[k]
    return tuple(x % 3 for x in c[:3])
for _ in range(26): pw.append(fmul(pw[-1], g))
squares = [pw[2 * k] for k in range(13)]
Gp = [(u, v) for u in squares for v in F]
seen, coeffs = set(), []
for t in sorted(Tri):
    if t in seen: continue
    orb = {tuple(sorted(E.idx(tuple((fmul(u, F[x])[k] + v[k]) % 3 for k in range(3))) for x in t)) for (u, v) in Gp}
    vals = {Tri[o] for o in orb}
    seen |= orb; coeffs.append((t, len(orb), sorted(vals)))
print("orbit coefficients (representative, orbit size, values of Tri on the orbit):")
for c in coeffs: print("  ", c[0], c[1], [str(v) for v in c[2]])
print("every coefficient constant on its orbit:", all(len(c[2]) == 1 for c in coeffs), "| orbits:", len(coeffs))
