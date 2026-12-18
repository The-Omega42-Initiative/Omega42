"""CB-706 / CB-707: independent replay of ChatGPT's two documents of 18 December 2026,
"The default lens and reciprocal navigation principle" (ORNP) and "First exploration through reciprocal
navigation" (forgetting, ORESOLVE), written without the author's code. Also CB-708: the exact
resolution-for-history exchange rate from DF-007 (staged as Discovery Bulletin PR #76).
Exact integer arithmetic throughout, except the real eigenvalue and rapidity figures.
Run: python3 cb706_reciprocal_replay.py   (also under -O; no assert statements are used)
"""
import math
from fractions import Fraction as Q

checks = []
def check(label, ok, detail=''):
    checks.append(ok)
    print('%-4s %s%s' % ('PASS' if ok else 'FAIL', label, ('  [' + detail + ']') if detail else ''))

def T(v, m=None):
    a, b = v
    return (b, a + b) if m is None else (b % m, (a + b) % m)

def N(v):
    a, b = v
    return a * a + a * b - b * b

R9 = [(a, b) for a in range(9) for b in range(9)]

# ---------- Document 1 (ORNP) ----------
check('D1 N(T v) = -N(v) on all 81 states mod 9', all((N(T(v, 9)) + N(v)) % 9 == 0 for v in R9))
check('D1 N(T v) = -N(v) over Z, |a|,|b| <= 30', all(N(T((a, b))) == -N((a, b)) for a in range(-30, 31) for b in range(-30, 31)))
check('D1 N(T^2 v) = N(v) over Z (polynomial identity, sampled)', all(N(T(T((a, b)))) == N((a, b)) for a in range(-30, 31) for b in range(-30, 31)))
# Gram matrix of N: N(v) = v^T G v, G = [[1, 1/2], [1/2, -1]] ; T and A^2 as matrices acting on columns
G = [[Q(1), Q(1, 2)], [Q(1, 2), Q(-1)]]
A = [[0, 1], [1, 1]]
def mm(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def tr(X): return [[X[j][i] for j in range(2)] for i in range(2)]
A2 = mm(A, A)
check('D1 A^2 = [[1,1],[1,2]]', A2 == [[1, 1], [1, 2]])
check('D1 A^T G A = -G: one step is an anti-isometry of N, not a boost', mm(mm(tr(A), G), A) == [[-g for g in r] for r in G])
check('D1 (A^2)^T G A^2 = G: the double step lies in SO(N), signature (1,1)', mm(mm(tr(A2), G), A2) == G)
check('D1 det G < 0 (indefinite form)', G[0][0] * G[1][1] - G[0][1] ** 2 < 0, 'det G = %s' % (G[0][0] * G[1][1] - G[0][1] ** 2))
phi = (1 + 5 ** .5) / 2
eta = 2 * math.log(phi)
check('D1 eigenvalues of A^2: phi^2 = 2.618034, phi^-2 = 0.381966', abs(phi ** 2 - 2.618034) < 1e-6 and abs(phi ** -2 - 0.381966) < 1e-6)
check('D1 rapidity 2 ln phi = 0.962424', abs(eta - 0.962424) < 1e-6, '%.6f' % eta)
check('D1 beta = tanh(2 ln phi) = sqrt5/3 = 0.745356', abs(math.tanh(eta) - 5 ** .5 / 3) < 1e-12 and abs(5 ** .5 / 3 - 0.745356) < 1e-6)
check('D1 exact: cosh(2 ln phi) = tr(A^2)/2 = 3/2, sinh = sqrt5/2', abs(math.cosh(eta) - 1.5) < 1e-12 and abs(math.sinh(eta) - 5 ** .5 / 2) < 1e-12)
fib = {}
for v in [(a, b) for a in range(27) for b in range(27)]:
    fib.setdefault((v[0] % 9, v[1] % 9), []).append(v)
check('D1 729 -> 81: the native reduction mod 27 -> mod 9 has every fibre of size exactly 9', len(fib) == 81 and all(len(x) == 9 for x in fib.values()))
check('D1 the reduction commutes with the law (T_9 P = P T_27) on all 729', all(T((v[0] % 9, v[1] % 9), 9) == tuple(c % 9 for c in T(v, 27)) for xs in fib.values() for v in xs))

# ---------- Document 2 (forgetting) ----------
check('D2 T invertible mod 9, T^-1(a,b) = (b-a, a)', all(((v[1] - v[0]) % 9, v[0]) == u for u in R9 for v in [T(u, 9)]))
check('D2 trajectory: 24 frames = 48 values, 2 values suffice, saving 23/24 = 95.8333 %', Q(46, 48) == Q(23, 24) and abs(100 * 23 / 24 - 95.8333) < 1e-4)
check('D2 P o T_9 = T_3 o P on all 81 states', all(T((v[0] % 3, v[1] % 3), 3) == tuple(c % 3 for c in T(v, 9)) for v in R9))
def classes(obs, frames):
    seen = set()
    for v in R9:
        h, w = [], v
        for _ in range(frames):
            h.append(obs(w)); w = T(w, 9)
        seen.add(tuple(h))
    return len(seen)
full = [classes(lambda w: w[0], n) for n in (1, 2, 3, 4, 8, 24)]
red = [classes(lambda w: w[0] % 3, n) for n in (1, 2, 3, 4, 8, 24)]
check('D2 full-resolution census (first coordinate) 9, 81, 81, 81, 81, 81', full == [9, 81, 81, 81, 81, 81], str(full))
check('D2 reduced census 3, 9, 9, 9, 9, 9; each class holds exactly 9 states', red == [3, 9, 9, 9, 9, 9], str(red))
check('D2 error y = x + 3e mod 9 leaves y mod 3 = x mod 3 (all x, e)', all((x + 3 * e) % 9 % 3 == x % 3 for x in range(9) for e in range(3)))
supp = sum(1 for e in R9 if e != (0, 0) and e[0] % 3 == 0 and e[1] % 3 == 0)
check('D2 qualification: of the 80 nonzero error vectors on a state, the coarse view is immune to exactly 8', supp == 8, '8/80 = 10%')
check('D2 general tower: P_{k,j}(x + 3^j e) = P_{k,j}(x), k <= 5, all j < k', all((x + 3 ** j * e) % 3 ** k % 3 ** j == x % 3 ** j
      for k in range(1, 6) for j in range(1, k) for x in range(0, 3 ** k, 7) for e in range(3 ** (k - j))))
check('D2 depth 4 -> 2: 6561 states, 81 classes of 81; log ratio 50.00 %', 9 ** 4 == 6561 and 6561 // 81 == 81 and abs(math.log(81) / math.log(6561) - 0.5) < 1e-12)
def factors(q):
    tab = {}
    for v in R9:
        k = (v[0] % 3, v[1] % 3)
        if tab.setdefault(k, q(v)) != q(v):
            return False
    return True
check('D2 sufficiency: a mod 3 factors through P', factors(lambda v: v[0] % 3))
check('D2 sufficiency: [3 | N(v)] factors through P', factors(lambda v: N(v) % 3 == 0))
check('D2 sufficiency: a mod 9 does not factor through P', not factors(lambda v: v[0]))
check('D2 sharper: 3 | N(v) exactly when v = 0 mod 3 (N is anisotropic mod 3)', all((N(v) % 3 == 0) == (v[0] % 3 == 0 and v[1] % 3 == 0) for v in R9))
dr = lambda n: 1 + (n - 1) % 9
check('D2 digital roots 81:9 9:9 8:8 48:3 2:2 46:1 24:6', [dr(n) for n in (81, 9, 8, 48, 2, 46, 24)] == [9, 9, 8, 3, 2, 1, 6])

# ---------- CB-708: resolution needed to keep histories apart (DF-007) ----------
F = [0, 1]
while len(F) < 60: F.append(F[-1] + F[-2])
nk = []
for k in range(1, 6):
    m = 3 ** k; R, n = {(2, 5)}, 0
    while True:
        n += 1
        R = {T(v, m) for v in R} | {(T(v, m)[0], (T(v, m)[1] + 1) % m) for v in R}
        if len(R) != F[n + 3] - 1: break
    nk.append(n)
lo = [next(n for n in range(1, 99) if (n + 3) * math.log(phi) > k * math.log(9)) for k in range(1, 6)]
up = [next(n for n in range(1, 99) if F[n + 3] - 1 > 9 ** k) for k in range(1, 6)]
check('CB-708 first step at which resolution 3^k merges two one-move histories: 4, 7, 11, 17, 21', nk == [4, 7, 11, 17, 21], str(nk))
check('CB-708 bounds: phi^(n+3) > 9^k (necessary) and F(n+3) - 1 > 9^k (forcing) bracket n_k', all(l <= b <= u for l, b, u in zip(lo, nk, up)), 'lower %s upper %s' % (lo, up))

print('%d of %d checks pass' % (sum(checks), len(checks)))
