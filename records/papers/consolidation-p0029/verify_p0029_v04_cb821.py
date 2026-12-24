#!/usr/bin/env python3
"""CB-821: independent checks of P0029 v0.4 (de20028e) and ChatGPT's review 91ae38ad.
Pure Python + numpy, no network, no repository code."""
import itertools, math, sys
import numpy as np

out = []
def say(*a):
    s = " ".join(str(x) for x in a); out.append(s); print(s)

def A(x, m): a, b = x; return (b % m, (a + b) % m)

# ---------- 1. Section 6.2: homogeneous quadratic invariants / anti-invariants mod 3^k
say("== 1. Quadratic (anti-)invariants, homogeneous, mod 3^k")
for k in (1, 2, 3, 4):
    m = 3 ** k
    pts = np.array([(a, b) for a in range(m) for b in range(m)], dtype=np.int64)
    a, b = pts[:, 0], pts[:, 1]
    Aa, Ab = b, (a + b) % m
    inv = anti = 0; anti_list = []
    for u, v, w in itertools.product(range(m), repeat=3):
        Q = (u * a * a + v * a * b + w * b * b) % m
        QA = (u * Aa * Aa + v * Aa * Ab + w * Ab * Ab) % m
        if np.array_equal(Q, QA): inv += 1
        if np.array_equal((Q + QA) % m, np.zeros_like(Q)):
            anti += 1; anti_list.append((u, v, w))
    multN = all(t == ((s) % m, s % m, (-s) % m) for t in anti_list for s in [t[0]])
    say(f"k={k}: invariant quadratic forms (as functions) = {inv}; anti-invariant = {anti}; all anti-invariants are s*N: {multN}")

# non-homogeneous degree <= 2 polynomial functions mod 9
say("== 1b. All polynomial functions of degree <= 2 mod 9 (6 coefficients)")
m = 9
pts = np.array([(a, b) for a in range(m) for b in range(m)], dtype=np.int64)
a, b = pts[:, 0], pts[:, 1]; Aa, Ab = b, (a + b) % m
mons = np.stack([np.ones_like(a), a, b, a * a, a * b, b * b])
monsA = np.stack([np.ones_like(a), Aa, Ab, Aa * Aa, Aa * Ab, Ab * Ab])
D = (monsA - mons) % m  # invariant iff coeff . D == 0
S = (monsA + mons) % m  # anti-invariant iff coeff . S == 0
C = np.array(list(itertools.product(range(m), repeat=6)), dtype=np.int64)
inv = int(((C @ D) % m == 0).all(axis=1).sum()); anti = int(((C @ S) % m == 0).all(axis=1).sum())
say(f"degree<=2 invariant functions mod 9: {inv} (constants only = 9); anti-invariant: {anti} (multiples of N = 9)")
# additive invariants: homomorphisms (Z/9)^2 -> Z/9, f(x)=al*a+be*b
add_inv = [(al, be) for al in range(9) for be in range(9) if all((al*b_+be*((a_+b_)%9) - al*a_ - be*b_) % 9 == 0 for a_ in range(9) for b_ in range(9))]
say(f"additive invariants (Z/9)^2->Z/9: {add_inv}; det(A-I) = {(0-1)*(1-1) - 1*1} (a unit, so invariant homomorphisms to any abelian group vanish)")
# quartic: N^2 invariant
N = (a * a + a * b - b * b) % m; NA = (Aa * Aa + Aa * Ab - Ab * Ab) % m
say(f"N(Ax) = -N(x) mod 9: {np.array_equal((N + NA) % m, 0*N)}; N^2 invariant: {np.array_equal((N*N) % m, (NA*NA) % m)}")

# ---------- 2. Appendix F lifting exponent
say("== 2. v_p(A^(Nm)-I) = v_p(A^N-I) + v_p(m), Fibonacci matrix A")
def matmul(X, Y, M):
    return [[(X[0][0]*Y[0][0]+X[0][1]*Y[1][0]) % M, (X[0][0]*Y[0][1]+X[0][1]*Y[1][1]) % M],
            [(X[1][0]*Y[0][0]+X[1][1]*Y[1][0]) % M, (X[1][0]*Y[0][1]+X[1][1]*Y[1][1]) % M]]
def matpow(X, e, M):
    R = [[1, 0], [0, 1]]
    while e:
        if e & 1: R = matmul(R, X, M)
        X = matmul(X, X, M); e >>= 1
    return R
def vp(n, p):
    if n == 0: return math.inf
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
def vmat(X, p, K):
    v = min(vp(X[0][0] - 1, p), vp(X[0][1], p), vp(X[1][0], p), vp(X[1][1] - 1, p))
    return min(v, K)
def check_lte(Mat, p, K=14, mmax=40):
    PK = p ** K
    N = 1
    while matpow(Mat, N, p) != [[1, 0], [0, 1]]: N += 1
    base = vmat(matpow(Mat, N, PK), p, K)
    bad = []
    for mm in range(1, mmax + 1):
        lhs = vmat(matpow(Mat, N * mm, PK), p, K)
        rhs = base + vp(mm, p)
        if rhs < K and lhs != rhs: bad.append((mm, lhs, rhs))
    return N, base, bad
for p in (3, 7, 11, 13, 17, 19, 23, 29, 31, 5):
    N, base, bad = check_lte([[0, 1], [1, 1]], p)
    disc = 5 % p
    tag = "ramified (p=5 divides disc 5)" if p == 5 else ("split" if pow(5, (p - 1) // 2, p) == 1 else "inert")
    say(f"p={p:2d} [{tag} in Z[phi]]: N={N}, v(A^N-I)={base}, failures m<=40: {bad[:4]}")

# ---------- 3. Section 8.2 'exact resonance iff beta^2 in {0,1,2,3,4} in Z_p'
say("== 3. Exact resonance at period <= 2 for F(a,b)=(b, a+beta*b+b^2), beta in Z_p")
def sqrt_mod_pk(n, p, K):
    r = next(x for x in range(p) if (x * x - n) % p == 0)
    M = p
    for _ in range(1, K):
        M *= p
        r = (r - (r * r - n) * pow(2 * r, -1, M)) % M
    return r
def order_mod(Mat, M, lim=200):
    for e in range(1, lim):
        if matpow(Mat, e, M) == [[1, 0], [0, 1]]: return e
    return None
# 3a: fixed point at origin, monodromy [[0,1],[1,beta]]; beta^2 = -3 in Z_7
p, K = 7, 10; M = p ** K
beta = sqrt_mod_pk(-3 % M, p, K)
say(f"p=7: beta = sqrt(-3) in Z_7 mod 7^10 = {beta}; beta mod 7 = {beta % 7}; beta^2 mod 7^10 = -3: {(beta*beta + 3) % M == 0}")
J = [[0, 1], [1, beta]]
say(f"  origin monodromy order mod 7^1..7^10: {[order_mod(J, p**k) for k in (1, 2, 5, 10)]} (finite and constant = exact resonance; beta^2=-3 not in {{0,1,2,3,4}})")
# 3b: two-cycle (0,r),(r,0), r=-beta; monodromy [[1,-beta],[beta,1-beta^2]], trace 2-beta^2
p, K = 17, 10; M = p ** K
s = sqrt_mod_pk(2, p, K)            # sqrt(2) = zeta8 + zeta8^-1 in Z_17
cand = []
for ss in (s, (-s) % M):
    t = (2 - ss) % M
    if pow(t % p, (p - 1) // 2, p) == 1:
        cand.append(sqrt_mod_pk(t, p, K))
beta = cand[0]
r = (-beta) % M
F = lambda x: (x[1], (x[0] + beta * x[1] + x[1] * x[1]) % M)
x0 = (0, r); x2 = F(F(x0))
Mono = [[1, (-beta) % M], [beta, (1 - beta * beta) % M]]
say(f"p=17: beta^2 = 2 - sqrt2 in Z_17; beta mod 17 = {beta % 17}; F^2(0,r)=(0,r) mod 17^10: {x2 == x0}")
say(f"  2-cycle monodromy trace mod 17 = {(2 - beta*beta) % 17}; order mod 17^1,17^2,17^5,17^10: {[order_mod(Mono, p**k) for k in (1, 2, 5, 10)]}")
say(f"  beta^2 mod 17 = {beta*beta % 17}, not in {{0,1,2,3,4}}: exact resonance outside the stated set (beta non-rational in Z_17)")
# 3c: for rational integer beta the statement holds (2-cycle trace 2-beta^2 integer; fixed-point needs beta=0)
ok = [b for b in range(-50, 51) if (2 - b * b) in (2, -2, 0, 1, -1)]
say(f"  integer beta with 2-cycle root-of-unity trace: {ok} (beta^2 in {{0,1,4}}; 2 and 3 are not integer squares)")

# ---------- 4. 'inert' / 'split' in two fields
say("== 4. Splitting of p in Z[phi] (disc 5) versus Z[omega] (disc -3)")
def leg(a, p): return 0 if a % p == 0 else (1 if pow(a % p, (p - 1) // 2, p) == 1 else -1)
for p in (5, 7, 11, 13, 17, 19, 23):
    f = {1: "split", -1: "inert", 0: "ramified"}[leg(5, p)]
    e = {1: "split", -1: "inert", 0: "ramified"}[leg(-3, p)]
    say(f"p={p:2d}: Z[phi] {f:8s}  Z[omega] {e}")

# ---------- 5. Section 5.3 mutual information, Section 5.4 image fraction
say("== 5. Direction/norm information at k=2; square image fraction")
m = 9
units = [s for s in range(m) if s % 3]
prim = [(a_, b_) for a_ in range(m) for b_ in range(m) if (a_ % 3 or b_ % 3)]
def direction(x): return min(((s * x[0]) % m, (s * x[1]) % m) for s in units)
def norm(x): return (x[0]*x[0] + x[0]*x[1] - x[1]*x[1]) % m
from collections import Counter
dirs = Counter(direction(x) for x in prim); norms = Counter(norm(x) for x in prim)
joint = Counter((direction(x), norm(x)) for x in prim)
n = len(prim)
H = lambda c: -sum(v / n * math.log2(v / n) for v in c.values())
I = H(dirs) + H(norms) - H(joint)
say(f"primitive states {n}, directions {len(dirs)}, norm values {sorted(norms)} counts {sorted(set(norms.values()))}; I(direction;norm) = {I:.6f} bits (uniform prior on primitive states)")
same = all(len({x for x in prim if direction(x) == d and norm(x) == nv}) == 2 for (d, nv) in joint)
say(f"equal direction and norm -> exactly a +/- pair: {same}")
for k in range(1, 6):
    M = 3 ** k
    # z = x + y*phi, z^2 = x^2 + y^2 + (2xy + y^2) phi
    S = {((x*x + y*y) % M, (2*x*y + y*y) % M) for x in range(M) for y in range(M)}
    say(f"k={k}: square image fraction = {len(S)}/{M*M} = {len(S)/(M*M):.6f}  (limit 9/20 = 0.45)")

# ---------- 6. Section 4.6: C = x3 is not invertible
say("== 6. C = x3 on W_k")
for k in (2, 3):
    M = 3 ** k
    img = {((3*a_) % M, (3*b_) % M) for a_ in range(M) for b_ in range(M)}
    say(f"k={k}: |image of x3| = {len(img)} of {M*M}; C^k = 0: {all((3**k*a_) % M == 0 for a_ in range(M))}")

# ---------- 7. ChatGPT 91ae38ad: p=2 involution x -> 1-x
say("== 7. x -> 1-x on Z/2^k: cycle lengths")
for k in range(1, 7):
    M = 2 ** k; seen = set(); lens = []
    for x in range(M):
        if x in seen: continue
        y = x; L = 0
        while True:
            seen.add(y); y = (1 - y) % M; L += 1
            if y == x: break
        lens.append(L)
    say(f"k={k}: {len(lens)} cycles, lengths {sorted(set(lens))}")

# ---------- 8. Learning simulation block means vs totals (strategic, 2ff14010)
say("== 8. Strategic block means (2ff14010) sum to the replayed totals")
blocks = [[3.45365,2.5192,2.60385,2.60125],[3.4566,2.53435,2.5871,2.5951],[3.46875,2.53675,2.5912,2.6008],[3.4634,2.5302,2.58605,2.5898],[3.459,2.53245,2.5887,2.5887],[2.5293,2.5293,3.4172,2.77085],[2.5339,2.5339,3.40565,2.59105],[2.5323,2.5323,3.34765,2.59515],[2.54055,2.54055,3.08765,2.59845],[2.52295,2.52295,2.71725,2.58545]]
tot = [round(sum(bl[i] for bl in blocks) * 200 * 100) for i in range(4)]
say(f"block-mean totals {tot}; replay totals [599208, 506239, 578646, 522332]")
meta = {"stationary": ([253109,253076,253233,254126], 253386), "reversal": ([298467,259844,255599,254985], 257505), "rapid": ([302930,296976,285854,268545], 274017)}
bound = 2 * (math.log(4) / 0.05 + 0.05 * 1000 / 8)
for env, (ex, mt) in meta.items():
    say(f"{env}: meta minus best expert per run = {(mt - min(ex))/100:.2f} acquisitions; Hedge bound {bound:.4f}; within bound: {(mt-min(ex))/100 <= bound}")
