"""exceptional_albert.py -- the exceptional geometry pathway as an executable PenTOME instrument (CB-930).
Standard library only; exact Eisenstein-integer and rational arithmetic.

It consolidates, without a new law, the qualified results of ChatGPT's native Adinkra I to XII and exceptional records
and Claude's replays (CB-926, CB-929, CB-930), consolidated in the living paper OMEGA42-P0115:

  tits_cubic()            the complex first Tits cubic N(A,B,C) = det A + det B + det C - tr(ABC) on the Weyl basis
                          v_chi (27 characters of E = 3^3); its 144 nonzero polarized coefficients
  lifts(H)                whether a linear map H of the characters lifts to a cubic-preserving phased monomial map
                          (determinant 1: always; determinant -1: never, the orientation obstruction)
  domain_basis()          the real basis of the 27 domains of F27 from the solved phases (ChatGPT, fd928988)
  domain_cubic()          the cubic in domain coordinates: real integer coefficients, invariant under the 351 even
                          affine maps (translations and multiplication by squares), not under negation
  jordan(x, y)            the Jordan product built from the norm by the sharp map; the trace form is the dot product / 9

Class of each statement (P0115): the orbit structure of the Fibonacci law is native; F27, the phases and the transport
are constructed choices; the Clifford classification, Hurwitz, F4 and the Euclidean classification are external.
"""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, permutations, product

def _add(a, b): return (a[0] + b[0], a[1] + b[1])
def _neg(a): return (-a[0], -a[1])
def _mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])
Z = (0, 0)
W3 = [(1, 0), (0, 1), (-1, -1)]
ROOTS6 = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
def _mat(f): return [[f(i, j) for j in range(3)] for i in range(3)]
def _madd(A, B): return _mat(lambda i, j: _add(A[i][j], B[i][j]))
def _mmul(A, B): return _mat(lambda i, j: _add(_add(_mul(A[i][0], B[0][j]), _mul(A[i][1], B[1][j])), _mul(A[i][2], B[2][j])))
def _tr(A): return _add(_add(A[0][0], A[1][1]), A[2][2])
def _det(A):
    s = Z
    for i in range(3):
        s = _add(s, _mul(_mul(A[0][i], A[1][(i + 1) % 3]), A[2][(i + 2) % 3]))
        s = _add(s, _neg(_mul(_mul(A[0][i], A[1][(i + 2) % 3]), A[2][(i + 1) % 3])))
    return s
_ZERO = _mat(lambda i, j: Z)
def _weyl(p, q): return _mat(lambda i, j: W3[(2 * p * q + q * j) % 3] if i == (j + p) % 3 else Z)
IDX = [(i % 3, (i // 3) % 3, i // 9) for i in range(27)]
def idx(a): return (a[0] % 3) + 3 * (a[1] % 3) + 9 * (a[2] % 3)
V = [[_weyl(b, (-a) % 3) if k == c else _ZERO for k in range(3)] for (a, b, c) in IDX]
def _vadd(x, y): return [_madd(x[k], y[k]) for k in range(3)]
def N(x): return _add(_add(_add(_det(x[0]), _det(x[1])), _det(x[2])), _neg(_tr(_mmul(_mmul(x[0], x[1]), x[2]))))
def _pol(x, y, z):
    s = N(_vadd(_vadd(x, y), z))
    for t in (_vadd(x, y), _vadd(x, z), _vadd(y, z)): s = _add(s, _neg(N(t)))
    for t in (x, y, z): s = _add(s, N(t))
    return s

_T = None
def tits_cubic():
    """{sorted triple: polarized coefficient} of the nonzero coefficients on the character basis."""
    global _T
    if _T is None:
        _T = {}
        for a, b, c in combinations_with_replacement(range(27), 3):
            v = _pol(V[a], V[b], V[c])
            if v != Z: _T[(a, b, c)] = v
    return _T

REPS = sorted({min(i, idx([-x for x in IDX[i]])) for i in range(1, 27)})
def _var(i):
    if i == 0: return None
    j = idx([-x for x in IDX[i]]); r = min(i, j)
    return REPS.index(r), (1 if i == r else -1)

def _solve_mod(rows, p):
    A = [[x % p for x in r] for r in rows]; rank = 0
    for j in range(13):
        i = next((i for i in range(rank, len(A)) if A[i][j]), None)
        if i is None: continue
        A[i], A[rank] = A[rank], A[i]
        inv = pow(A[rank][j], -1, p); A[rank] = [x * inv % p for x in A[rank]]
        for k in range(len(A)):
            if k != rank and A[k][j]:
                f = A[k][j]; A[k] = [(x - f * y) % p for x, y in zip(A[k], A[rank])]
        rank += 1
    return not any(all(x == 0 for x in r[:13]) and r[13] for r in A)

def lifts(H):
    """Does v_chi -> mu_chi v_{H chi} preserve N for sixth-root phases mu (mu_0 = 1, mu_{-chi} = conj mu_chi)?"""
    T = tits_cubic()
    perm = [idx([sum(H[r][s] * IDX[i][s] for s in range(3)) for r in range(3)]) for i in range(27)]
    inv = {perm[i]: i for i in range(27)}
    if any(tuple(sorted((inv[a], inv[b], inv[c]))) not in T for (a, b, c) in T): return False
    rows = []
    for (a, b, c), u in T.items():
        v = T.get(tuple(sorted((perm[a], perm[b], perm[c]))))
        if v is None: return False
        k = next((k for k in range(6) if _mul(v, ROOTS6[k]) == u), None)
        if k is None: return False
        row = [0] * 13
        for i in (a, b, c):
            vv = _var(i)
            if vv: row[vv[0]] += vv[1]
        rows.append(row + [k])
    return _solve_mod(rows, 2) and _solve_mod(rows, 3)

PHASES = [4, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 0]   # ChatGPT's solution for h = g^2 (fd928988), basis-correction form
def _phase(i):
    vv = _var(i)
    return 0 if vv is None else (vv[1] * PHASES[vv[0]]) % 6
_D = None
def domain_basis():
    global _D
    if _D is None:
        _D = []
        for a in IDX:
            acc = [_ZERO, _ZERO, _ZERO]
            for i, chi in enumerate(IDX):
                c = _mul(ROOTS6[_phase(i)], W3[sum(x * y for x, y in zip(a, chi)) % 3])
                acc = _vadd(acc, [[[_mul(c, v) for v in row] for row in A] for A in V[i]])
            _D.append(acc)
    return _D

_C = None
def domain_cubic():
    """Symmetric trilinear coefficients Tri(a, b, c) of the cubic in domain coordinates (rationals); None if non-real."""
    global _C
    if _C is None:
        D = domain_basis(); _C = {}
        for a, b, c in combinations_with_replacement(range(27), 3):
            v = _pol(D[a], D[b], D[c])
            if v[1] != 0: return None
            _C[(a, b, c)] = Fr(v[0], 6)
    return _C

def _fmul(a, b):
    c = [0] * 5
    for i in range(3):
        for j in range(3): c[i + j] += a[i] * b[j]
    for k in (4, 3): c[k - 2] += c[k]; c[k - 3] -= c[k]
    return tuple(x % 3 for x in c[:3])
def affine_perm(u, v):
    """The permutation x -> u x + v of the 27 domains (u nonzero in F27)."""
    return [idx(tuple((_fmul(u, IDX[i])[k] + v[k]) % 3 for k in range(3))) for i in range(27)]
def invariant(perm):
    C = domain_cubic()
    return all(C[tuple(sorted((perm[a], perm[b], perm[c])))] == val for (a, b, c), val in C.items())

class Albert:
    """The Jordan algebra on R^27 (domain coordinates) defined by the cubic: unit = all-ones, sharp from the trace form."""
    def __init__(self):
        C = domain_cubic(); n = 27
        self.TT = [[[C[tuple(sorted((a, b, c)))] for c in range(n)] for b in range(n)] for a in range(n)]
        ones = [Fr(1)] * n
        self.scale = 1 / self._tri(ones, ones, ones)
        self.e = ones
        TE = self._vec(ones, ones)
        basis = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
        EV = [self._vec(ones, b) for b in basis]
        self.G = [[9 * TE[a] * TE[b] - 6 * EV[a][b] for b in range(n)] for a in range(n)]
    def _vec(self, x, y):
        out = [Fr(0)] * 27
        for a in range(27):
            if x[a] == 0: continue
            for b in range(27):
                if y[b] == 0: continue
                f = x[a] * y[b]; row = self.TT[a][b]
                for k in range(27):
                    if row[k]: out[k] += f * row[k]
        return [self.scale * v for v in out] if hasattr(self, "scale") else out
    def _tri(self, x, y, z): return sum(u * v for u, v in zip(self._vec(x, y), z))
    def norm(self, x): return self._tri(x, x, x)
    def trace(self, x): return 3 * sum(u * v for u, v in zip(self._vec(self.e, self.e), x))
    def _solve(self, rhs):
        n = 27; M = [row[:] + [r] for row, r in zip(self.G, rhs)]
        for c in range(n):
            p = next(i for i in range(c, n) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
            pv = M[c][c]; M[c] = [v / pv for v in M[c]]
            for i in range(n):
                if i != c and M[i][c] != 0:
                    f = M[i][c]; M[i] = [u - f * v for u, v in zip(M[i], M[c])]
        return [M[i][n] for i in range(n)]
    def sharp(self, x): return self._solve([3 * v for v in self._vec(x, x)])
    def square(self, x):
        xs = self.sharp(x); t = self.trace(x); s = 3 * self._tri(self.e, x, x)
        return [xs[i] + t * x[i] - s * self.e[i] for i in range(27)]
    def jordan(self, x, y):
        q = self.square([a + b for a, b in zip(x, y)]); a = self.square(x); b = self.square(y)
        return [(q[i] - a[i] - b[i]) / 2 for i in range(27)]
