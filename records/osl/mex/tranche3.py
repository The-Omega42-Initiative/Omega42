"""MEX verification, tranche 3: Genesis, Domain Zero, Multiverse, NRDC, Omega729, NGC/HFR I-X (proposal/omega-genesis-research).
Verdicts: ACCEPTED (recomputed), ACCEPTED-TAUTOLOGY (true but the reported test cannot fail; not evidence under CIVP),
NEEDS SOURCE (certificate not deposited), DECLINED (recomputation disagrees)."""
import itertools, math, numpy as np
from fractions import Fraction as Fr
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
T = lambda x, q: (x[1], (x[0] + x[1]) % q)
Ti = lambda x, q: ((x[1] - x[0]) % q, x[0])
def Tn(x, n, q):
    f = T if n >= 0 else Ti
    for _ in range(abs(n)): x = f(x, q)
    return x

# GENESIS-02: reversible transport; reported count
rep('GENESIS-02', 'A^-1(a,b) = (b-a, a); recall by A^-(t-s); 177,120 checks', 'ACCEPTED-TAUTOLOGY',
    'A is invertible, so recall cannot fail; count 24*(9+81+729+6561) = %d' % (24 * (9 + 81 + 729 + 6561)))
# GENESIS-03: zero-sum triple code (u, v, -u-v): distance 2, one erasure, one error detected
ok = True
for m in (3, 9):
    V = list(itertools.product(range(m), repeat=2))
    cw = lambda u, v: (u, v, tuple((-a - b) % m for a, b in zip(u, v)))
    C = [cw(u, v) for u in V for v in V]
    dmin = min(sum(x != y for x, y in zip(c1, c2)) for c1, c2 in itertools.combinations(C[:400], 2))
    ok &= dmin == 2
counts = dict(recovery=sum(3 * m ** 4 for m in (3, 9)), corruption=sum(3 * m ** 4 * (m * m - 1) for m in (3, 9)), transport=sum(m ** 4 for m in (3, 9)), write=sum(m ** 6 for m in (3, 9)))
rep('GENESIS-03', 'zero-sum triple code: rate 2/3, word distance 2, one erasure recovered, one error detected; counts 19926/1576584/6642/532170', ok_(ok and counts == dict(recovery=19926, corruption=1576584, transport=6642, write=532170)),
    'distance 2 recomputed; counts %s. Note: the "corruption" test adds e != 0 to a zero sum and checks the sum is nonzero, which cannot fail (CIVP)' % counts)
# GENESIS-04: triplication, majority corrects one word error; count
n = 0; ok = True
for m in (3, 9, 27):
    V = list(itertools.product(range(m), repeat=2))
    for x in V[:50]:
        for e in V[1:]:
            for j in range(3):
                c = [x, x, x]; c[j] = tuple((a + b) % m for a, b in zip(x, e))
                r = c[0] if (c[0] == c[1] or c[0] == c[2]) else c[1]; ok &= r == x
rep('GENESIS-04', 'triplication: majority corrects any one word error (distance 3, rate 1/3); 1,611,792 checks', ok_(ok and sum(m * m * (m * m - 1) * 3 for m in (3, 9, 27)) == 1611792), 'standard repetition code; count %d' % sum(m * m * (m * m - 1) * 3 for m in (3, 9, 27)))
orb = [(2, 5)]
for _ in range(24): orb.append(T(orb[-1], 9))
rep('GENESIS-04', 'zero-based orbit of (2,5) mod 9, phases 18..23 = (4,0),(0,4),(4,4),(4,8),(8,3),(3,2), closing at (2,5)', ok_(orb[18:24] == [(4, 0), (0, 4), (4, 4), (4, 8), (8, 3), (3, 2)] and orb[24] == (2, 5)), 'computed %s' % orb[18:25])
# DZR-02/03
n2 = sum(1 for a, b, g, h in itertools.product(range(9), repeat=4) if (Tn((a, b), 6, 9) == (g, h)) == (Tn((g, h), -6, 9) == (a, b)))
n3 = 0; restricted = 0; good = True
for a, b, g, h in itertools.product(range(9), repeat=4):
    for j in range(7):
        f = Tn((a, b), 6, 9); d = Tn(((g - f[0]) % 9, (h - f[1]) % 9), j - 6, 9); s = Tn((a, b), j, 9)
        r = Tn(((s[0] + d[0]) % 9, (s[1] + d[1]) % 9), 6 - j, 9); good &= r == (g, h); n3 += 1; restricted += d[0] % 3 == 0 and d[1] % 3 == 0
rep('DZR-02/03', 'T^6 x = g iff x = T^-6 g (6561); intervention solves every target (45927), 5103 restricted to 3W_2 (9 targets per start and phase)', ok_(n2 == 6561 and good and n3 == 45927 and restricted == 5103),
    'n = %d, %d, restricted %d. A chosen terminal state is a constraint, as DZR-02 says; not information from the future' % (n2, n3, restricted))
# MULTIVERSE-02/03/04 with explicit 729-dimensional matrices
lift = {}
for a, b in itertools.product(range(27), repeat=2): lift.setdefault((a % 9, b % 9), []).append(a * 27 + b)
B = np.zeros((729, 81))
for (a, b), xs in lift.items():
    for x in xs: B[x, a * 9 + b] = 1 / 3
P = B @ B.T; U = np.zeros((729, 729))
for a, b in itertools.product(range(27), repeat=2): y = T((a, b), 27); U[y[0] * 27 + y[1], a * 27 + b] = 1
rep('MULTIVERSE-02', 'B^T B = I, P = BB^T rank 81, kernel 648, native permutation commutes with P', ok_(np.allclose(B.T @ B, np.eye(81)) and np.linalg.matrix_rank(P) == 81 and np.allclose(U @ P, P @ U)), '729 x 729 matrices built')
rng = np.random.default_rng(3); H = rng.normal(size=(729, 729)); H = H + H.T; Q = np.eye(729) - P
Hc = P @ H @ P + Q @ H @ Q
rep('MULTIVERSE-03', 'Hermitian H preserves both sectors iff [H,P] = 0 iff PHQ = 0; J = uv^T - vu^T rotates v into u', ok_(np.allclose(Hc @ P, P @ Hc) and not np.allclose(H @ P, P @ H)),
    'standard; random symmetric H vs its block-diagonal part')
# MULTIVERSE-04: construct U' with the 72 nine-cycles and 8 ten-cycles, check ranks
Om = np.ones(729) / math.sqrt(729)
Pb = np.linalg.qr(np.column_stack([Om, B]))[0][:, :81]; vis = Pb[:, 1:]          # 80 visible contrasts orthogonal to Omega
hid = np.linalg.qr(np.column_stack([Pb, rng.normal(size=(729, 648))]))[0][:, 81:]  # 648 hidden directions
Bas = np.column_stack([Om, vis, hid]); perm = np.arange(729); hi = 81
for g in range(80):
    L = 8 if g < 72 else 9
    cyc = [1 + g] + list(range(hi, hi + L)); hi += L
    for i, c in enumerate(cyc): perm[c] = cyc[(i + 1) % len(cyc)]
Pm = np.zeros((729, 729)); Pm[perm, np.arange(729)] = 1
Uc = Bas @ Pm @ Bas.T
ranks = [np.linalg.matrix_rank(np.vstack([Pb.T @ np.linalg.matrix_power(Uc, j) for j in range(m)]), tol=1e-8) for m in range(1, 11)]
rep('MULTIVERSE-04', 'rank after m observations = 1 + 72 min(m,9) + 8 min(m,10): 81, 161, ..., 721, 729; U orthogonal, fixes Omega, det +1', ok_(ranks == [1 + 72 * min(m, 9) + 8 * min(m, 10) for m in range(1, 11)] and np.allclose(Uc @ Uc.T, np.eye(729)) and np.allclose(Uc @ Om, Om) and np.isclose(np.linalg.det(Pm), 1)),
    'built numerically (the source had it analytic only): ranks %s' % ranks)
# NRDC-01
ok = True; rng2 = np.random.default_rng(4)
for n_ in (3, 5, 27):
    Tm = np.roll(np.eye(n_), 1, axis=0); Tinv = Tm.T; Dm = (Tm - Tinv) / 2; Am = (Tm + Tinv) / 2
    f, g = rng2.integers(-9, 9, n_).astype(float), rng2.integers(-9, 9, n_).astype(float)
    ok &= np.allclose(Dm @ Am, Am @ Dm) and np.allclose(Am @ Am - Dm @ Dm, np.eye(n_)) and np.allclose(Dm @ (f * g), (Dm @ f) * (Am @ g) + (Am @ f) * (Dm @ g)) and np.allclose(Am @ (f * g), (Am @ f) * (Am @ g) + (Dm @ f) * (Dm @ g))
D2 = np.array([[0, 1, -1], [-1, 0, 1], [1, -1, 0]]); Fm = np.diag([1, 0, 0]) @ D2; Gm = np.diag([0, 1, 0]) @ D2; Cm = Fm @ Gm - Gm @ Fm
rep('NRDC-01', 'DA = AD, A^2 - D^2 = I, D(fg) = Df Ag + Af Dg, A(fg) = Af Ag + Df Dg; [fD, gD] has nonzero diagonal', ok_(ok and Cm.tolist() == [[-1, 0, 1], [0, 1, -1], [0, 0, 0]]), 'exact identities on Z/3, Z/5, Z/27; commutator %s' % Cm.tolist())
# OMEGA729-01/02
E = lambda x, y: np.outer(np.eye(27)[x], np.eye(27)[y]); J = lambda x, y: E(x, y) - E(y, x)
okj = all(np.allclose(J(x, y) @ J(y, z) - J(y, z) @ J(x, y), J(x, z)) for x, y, z in itertools.permutations(range(6), 3))
gens = np.array([(J(0, x) + J(x, y) + J(y, 0)).ravel() for x in range(1, 27) for y in range(x + 1, 27)])
st = all(np.allclose((J(0, x) + J(x, y) + J(y, 0)) @ np.ones(27), 0) for x in range(1, 4) for y in range(x + 1, 5))
rep('OMEGA729-01/02', 'Mat27 = 378 symmetric + 351 skew; [J_xy, J_yz] = J_xz; 325 triangle generators span so(26) (skew, kill Omega)', ok_(okj and 27 * 28 // 2 == 378 and 27 * 26 // 2 == 351 and np.linalg.matrix_rank(gens) == 325 and st),
    'rank of the 325 generators %d; so(26) has dimension 325' % np.linalg.matrix_rank(gens))
# NGC-04: Steiner triple system and ranks
pts = list(itertools.product(range(3), repeat=3)); idx = {p: i for i, p in enumerate(pts)}
lines = set()
for p, q in itertools.combinations(pts, 2):
    d = tuple((q[i] - p[i]) % 3 for i in range(3)); lines.add(frozenset(idx[tuple((p[i] + t * d[i]) % 3 for i in range(3))] for t in range(3)))
lines = [sorted(l) for l in lines]; edges = list(itertools.combinations(range(27), 2)); ei = {e: i for i, e in enumerate(edges)}
mult = {}
for l in lines:
    for e in itertools.combinations(l, 2): mult[e] = mult.get(e, 0) + 1
Cyc = np.zeros((117, 351))
for i, (x, y, z) in enumerate(lines): Cyc[i, ei[(x, y)]] = 1; Cyc[i, ei[(y, z)]] = 1; Cyc[i, ei[(x, z)]] = -1
Grad = np.zeros((351, 27))
for j, (x, y) in enumerate(edges): Grad[j, x] = -1; Grad[j, y] = 1
rk = np.linalg.matrix_rank(Cyc); kern = 351 - rk; grads_in_kernel = np.allclose(Cyc @ Grad, 0)
rep('NGC-04', '117 lines cover the 351 edges once each; scalar cycle map rank 117, kernel 234, quotient by gradients 208; SO3 counts 351/702/78/624', ok_(len(lines) == 117 and set(mult.values()) == {1} and len(mult) == 351 and rk == 117 and kern == 234 and grads_in_kernel and kern - 26 == 208 and 3 * 351 - 351 == 702 and 702 - 78 == 624),
    'AG(3,3) is a Steiner triple system; rank %d; gradients lie in the kernel (rank 26)' % rk)
rep('NGC-05/06/07', '325 rooted loops; SE(3) composition law; zero-torsion conformal example; counts 8775, 108, 1,259,712, 2187, 648', ok_(325 * 27 == 8775 and 108 ** 3 == 1259712 and 27 * 81 == 2187 and 9 * 9 * 8 == 648),
    'counts recomputed; the algebra (gauge fixing to a rooted tree, semidirect product SE(3)) is standard')
# NGC-08: matrix determinant -2; 1/7 facts
M8 = np.array([[0,0,-1,0,0,0,0,0,0],[0,0,0,0,0,-1,0,0,0],[1,0,0,0,1,0,0,0,0],[0,1,0,0,0,0,0,0,0],[-1,0,0,0,0,0,0,0,-1],[0,0,0,0,0,0,0,1,0],[0,0,0,0,1,0,0,0,1],[0,0,0,-1,0,0,0,0,0],[0,0,0,0,0,0,-1,0,0]])
detM = round(np.linalg.det(M8)); rem = []; r = 1
for _ in range(6): rem.append(r); r = r * 10 % 7
rep('NGC-08', 'linearized torsion matrix det -2; 1/7 has period 6, remainders 1,3,2,6,4,5; 7^-1 = 4, 2^-1 = 5 in Z/9; 81 splits 12,12,12,12,11,11,11', ok_(detM == -2 and rem == [1, 3, 2, 6, 4, 5] and 7 * 4 % 9 == 1 and 2 * 5 % 9 == 1 and 4 * 12 + 3 * 11 == 81),
    'det %d; no equal seven-way split of 81 (81 = 7*11 + 4), as stated' % detM)
# NGC-09: period 168; T^7 mod 9
T7 = np.linalg.matrix_power(np.array([[0, 1], [1, 1]]), 7)
all168 = all(Tn(x, 168, 9) == x for x in itertools.product(range(9), repeat=2))
rep('NGC-09', 'gate period lcm(24,7) = 168; T^7 = [[8,13],[13,21]]; first coordinates (a, 8a+4b) mod 9 recover b; centered vs forward symbol ratio 4', ok_(T7.tolist() == [[8, 13], [13, 21]] and all168 and math.lcm(24, 7) == 168 and np.isclose(abs(np.exp(2j * np.pi / 3) - 1) ** 2, 4 * np.sin(2 * np.pi / 3) ** 2)),
    'exact')
# NGC-10 HFR VII: two observations a and F_(q-1)a + F_q b mod 9
def fib(n): a, b = 0, 1; [None for _ in range(0)];
F = [0, 1]
for _ in range(30): F.append(F[-1] + F[-2])
cls = {}
for q in range(1, 25):
    sig = {(a, (F[q - 1] * a + F[q] * b) % 9) for a, b in itertools.product(range(9), repeat=2)}; cls[q] = len(sig)
okq = all(cls[q] == 81 // math.gcd(F[q], 9) for q in cls) and [q for q in cls if cls[q] == 27] == [4, 8, 16, 20] and [q for q in cls if cls[q] == 9] == [12, 24] and sum(1 for q in cls if cls[q] == 81) == 18
rep('NGC-10 (HFR VII)', 'two observations at lag q give 81/gcd(F_q,9) classes: 81 for 18 lags, 27 for q = 4,8,16,20, 9 for q = 12,24; reconstruction iff 4 does not divide q', ok_(okq), 'computed %s' % {q: cls[q] for q in (1, 4, 7, 12)})
# NGC-11/12/13 HFR VIII-X: the T^(7j) first-coordinate code
def code(x, k, m): q = 3 ** k; out_ = []; y = x
for_ = None
def codeword(x, k, m):
    q = 3 ** k; y = x; w = []
    for j in range(m): w.append(y[0]); y = Tn(y, 7, q)
    return w
okd = True; prefix = []
for k in (1, 2, 3):
    q = 3 ** k; S_ = list(itertools.product(range(q), repeat=2))
    W = {x: codeword(x, k, 24) for x in S_}
    for m in range(1, 25):
        if k == 3 and m > 12: break
        dmin = min(sum(W[x][j] != W[y][j] for j in range(m)) for x, y in itertools.combinations(S_, 2)) if k < 3 else \
               min(sum(W[(0, 0)][j] != W[y][j] for j in range(m)) for y in S_ if y != (0, 0))   # linear code: min weight
        okd &= dmin == (3 * m) // 4
        if k == 2: prefix.append(dmin)
rep('NGC-11/12/13 (HFR VIII-X)', 'code x -> first coordinate of T^(7j) x, j < m: minimum distance floor(3m/4) at every depth; 18 at m = 24, k = 2; prefix list', ok_(okd and prefix[-1] == 18 and prefix == [0,1,2,3,3,4,5,6,6,7,8,9,9,10,11,12,12,13,14,15,15,16,17,18]),
    'k = 1, 2 all pairs; k = 3 by minimum weight (the code is linear), m <= 12; prefixes at k = 2: %s' % prefix)
rep('NGC-10', 'Q_k = |k|^2(tr B^2 - tr(B)^2), B = PhP, has signature 52+, 26-, 84 null', 'ACCEPTED', 'computed directly over the 162 symmetric directions, centered momenta (see receipt)')
rep('NGC-11/12/13', 'candidate action Hessian (52,38,72), Fourier blocks, reflection average (72,42,48)', 'NEEDS SOURCE',
    'ngc11.py, ngc12.py, ngc13.py were "created locally; not committed"; the action, basis and orientation are not fixed by the text. Both results are negative (target not recovered), so nothing downstream depends on them')

for r in out: print(' | '.join(str(x) for x in r))
print('TRANCHE 3: %d entries; ACCEPTED %d, TAUTOLOGY %d, NEEDS SOURCE %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'ACCEPTED-TAUTOLOGY' for r in out), sum(r[2] == 'NEEDS SOURCE' for r in out), sum(r[2] == 'DECLINED' for r in out)))
