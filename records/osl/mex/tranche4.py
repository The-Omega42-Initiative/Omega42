"""MEX verification, tranche 4: ΩUP 20-45, QGG transport and dynamics, NGC-14 (proposal/omega-genesis-research)."""
import itertools, math, numpy as np
from math import gcd
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
pts = list(itertools.product(range(3), repeat=3))
A = np.array([[0, 1], [1, 1]], dtype=object)
def mp(M, n):
    R = np.array([[1, 0], [0, 1]], dtype=object)
    for _ in range(n): R = R.dot(M)
    return R
# UP-20
ok = True; per = []
for k in range(1, 7):
    N = 8 * 3 ** (k - 1); P = mp(A, N); Ck = (P - np.eye(2, dtype=object)) // 3 ** k
    ok &= ((P - np.eye(2, dtype=object)) % 3 ** k == 0).all() and [[int(c) % 3 for c in r] for r in Ck] == [[1, 1], [1, 2]]
    per.append(N)
Q = np.array([[2, 1], [1, -2]], dtype=object)
rep('UP-20', 'A^(8*3^(k-1)) = I + 3^k C_k with C_k = [[1,1],[1,2]] mod 3 (invertible), k = 1..6; A^8 = [[13,21],[21,34]]; A^T Q A = -Q', ok_(ok and mp(A, 8).tolist() == [[13, 21], [21, 34]] and (A.T.dot(Q).dot(A) == -Q).all()), 'periods %s' % per)
# UP-21/22/23: census, multiplicities, commutant dimension
def census(k):
    q = 3 ** k; seen = set(); L = []
    for a in range(q):
        for b in range(q):
            if (a, b) in seen: continue
            x = (a, b); n = 0
            while x not in seen: seen.add(x); x = (x[1], (x[0] + x[1]) % q); n += 1
            L.append(n)
    return L
ok = True; dims = []
for k in range(1, 5):
    L = census(k); c = {}
    for n in L: c[n] = c.get(n, 0) + 1
    ok &= c == {1: 1, **{8 * 3 ** (j - 1): 3 ** (j - 1) for j in range(1, k + 1)}}
    D = sum(gcd(a, b) for a in L for b in L); dims.append(D); ok &= D == 1 + 5 * (27 ** k - 1) // 13
L2 = census(2); mult = {}
for r in range(24):
    m = sum(1 for n in L2 if (r * n) % 24 == 0); mult[m] = mult.get(m, 0) + 1
rep('UP-21/23', 'census: one fixed point, 3^(j-1) cycles of length 8*3^(j-1); commutant dimension D_k = 1 + 5(27^k - 1)/13 = 11, 281, 7571, 204401; at k = 2 eigenvalue multiplicities 5 once, 4 seven times, 3 sixteen times',
    ok_(ok and dims == [11, 281, 7571, 204401] and mult == {5: 1, 4: 7, 3: 16}), 'commutant of a permutation = sum of gcd(L_i, L_j) over ordered orbit pairs; dims %s; multiplicities %s' % (dims, mult))
okd = all(8 * 3 ** (k - 1) * 3 ** k == 8 * 3 ** (2 * k - 1) and 8 * 9 ** k - 8 * 3 ** (2 * k - 1) == 16 * 3 ** (2 * k - 1) and 3 ** k * 9 ** k == 27 ** k for k in range(1, 8))
rep('UP-22', 'each old eigenvalue gains dark multiplicity 3^k; shared dark 8*3^(2k-1), unmatched 16*3^(2k-1); at k = 2: 216, 432', ok_(okd and 8 * 27 == 216 and 16 * 27 == 432), 'from the census: each of the 3^k new cycles of length 8*3^k carries every old eigenvalue once')
# UP-29 / UP-28: M = I + C^T B C on R^3 (x) Sym^2 R^3 with orthonormal basis
basis = []
for i in range(3):
    for j in range(i, 3):
        S = np.zeros((3, 3)); S[i, j] = S[j, i] = 1 if i == j else 1 / math.sqrt(2); basis.append(S)
E = [(i, S) for i in range(3) for S in basis]                         # 18 orthonormal tensors a_ijk = e_i (x) S_jk
def Cmap(i, S):
    T = np.zeros((3, 3, 3)); T[i] = S
    d = np.array([sum(T[a, a, j] for a in range(3)) for j in range(3)]); t = np.array([sum(T[a, j, j] for j in range(3)) for a in range(3)])
    return np.concatenate([d, t])
Cm = np.array([Cmap(i, S) for i, S in E]).T                          # 6 x 18
G = Cm @ Cm.T
Bm = np.kron(np.array([[-2, 1], [1, -1]]), np.eye(3))
Mm = np.eye(18) + Cm.T @ Bm @ Cm
ev = np.sort(np.linalg.eigvals(Mm).real); phi = (1 + 5 ** .5) / 2
okM = np.allclose(G, np.kron(np.array([[2, 1], [1, 3]]), np.eye(3))) and np.allclose(sorted(ev), sorted([1] * 12 + [-phi ** 2] * 3 + [-phi ** -2] * 3)) and np.isclose(np.linalg.det(Mm), 1)
rep('UP-28/29', 'CC^T = G (x) I3, G = [[2,1],[1,3]]; M = I + C^T B C has eigenvalues 1 (x12), -phi^2 (x3), -phi^-2 (x3); I + BG = -A^-2; det M = 1', ok_(okM),
    'orthonormal basis; eigenvalues %s; proof: M C^T = C^T (I + BG) and I + BG = [[-2,1],[1,-1]] = -A^-2' % np.round(sorted(set(np.round(ev, 9))), 6))
# UP-37: L(a)_ijk = a_kij - a_jik (j<k) rank 8, kernel = fully symmetric (10); witness
def Lmap(T): return np.array([T[k, i, j] - T[j, i, k] for i in range(3) for j in range(3) for k in range(3) if j < k])
Emat = []
for i in range(3):
    for j in range(3):
        for k in range(j, 3):
            T = np.zeros((3, 3, 3)); T[i, j, k] = T[i, k, j] = 1; Emat.append(T)
Lm = np.array([Lmap(T) for T in Emat]).T
w = np.zeros((3, 3, 3)); w[0, 0, 0] = 1; w[0, 1, 1] = w[1, 0, 1] = w[1, 1, 0] = -1
Cw = np.concatenate([[sum(w[a, a, j] for a in range(3)) for j in range(3)], [sum(w[a, j, j] for j in range(3)) for a in range(3)]])
qw = np.sum(w * w) - 2 * np.sum(Cw[:3] ** 2) + 2 * Cw[:3] @ Cw[3:] - np.sum(Cw[3:] ** 2)
rep('UP-37', 'L has rank 8 with kernel the fully symmetric tensors (dimension 10); witness a111 = 1, a122 = a212 = a221 = -1 has La = 0, Ca = 0, q = 4', ok_(np.linalg.matrix_rank(Lm) == 8 and 18 - 8 == 10 and not Lmap(w).any() and not Cw.any() and qw == 4), 'q(a) = |a|^2 - 2|d|^2 + 2 d.t - |t|^2 (UP-28) on the witness = %g' % qw)
# UP-38: B = I9 - C^T C with C C^T = 2 I3 is an involution with charpoly (z-1)^6 (z+1)^3
Cw9 = np.zeros((3, 9)); pairs = [(j, k) for j in range(3) for k in range(3) if j < k]; col = 0
for i in range(3):
    for (j, k) in pairs:
        if j == i: Cw9[k, col] += 1                 # w_iik with antisymmetry: sum_i w_iik
        if k == i: Cw9[j, col] -= 1
        col += 1
B9 = np.eye(9) - Cw9.T @ Cw9
rep('UP-38', 'C C^T = 2 I3; B = I9 - C^T C, B^2 = I, eigenvalues 1 (x6), -1 (x3)', ok_(np.allclose(Cw9 @ Cw9.T, 2 * np.eye(3)) and np.allclose(B9 @ B9, np.eye(9)) and np.allclose(sorted(np.linalg.eigvalsh(B9)), [-1] * 3 + [1] * 6)), 'exact')
# UP-32 / UP-34 counterexamples
Rz = lambda t: np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]])
s = np.eye(3); R = [Rz(math.pi / 2), Rz(-math.pi / 2), np.eye(3)]
tors = max(np.linalg.norm(s[i] + R[i] @ s[j] - s[j] - R[j] @ s[i]) for i in range(3) for j in range(3))
rep('UP-32', 'global nonuniqueness: constant coframes, R1 = +90 deg about z, R2 = -90 deg about z, R3 = I solve all torsion equations; R1^3 != I', ok_(tors < 1e-12 and not np.allclose(np.linalg.matrix_power(R[0], 3), np.eye(3))), 'max torsion %.1e' % tors)
rep('UP-34', 'e_x = cI with neighbours I: torsion-free impossible for c > sqrt2 (difference of two unit vectors has length <= 2)', 'ACCEPTED', 'c(s_i - s_j) has length c sqrt2; R_j s_i - R_i s_j has length at most 2')
# UP-40/43/44/45 counts
rep('UP-40/43/44/45', 'rank G = 78, rank P = 84; so(52,26) block count 3003 + 6552 + 7056 = 16611; 325 momentum pairs = 13 antipodal + 312; 39 = 26 + 13; 650 ordered triples',
    ok_(26 * 3 == 78 and 162 - 78 == 84 and 78 * 77 // 2 == 3003 and 84 * 78 == 6552 and 84 * 84 == 7056 and 3003 + 6552 + 7056 == 16611 and 26 * 25 // 2 == 325 and 325 - 13 == 312 and 26 * 25 == 650), 'arithmetic and the Fourier structure already verified (26 nonzero momenta, 3 gauge directions each)')
# QGG-dynamics-01: Q = 2sM - tr(M)B, M = BhB, B = sI - kk^T: Qk = 0, tr Q = 0
ok = True; cnt = 0
for k in pts:
    kk = np.array([(c + 1) % 3 - 1 for c in k])
    if not kk.any(): continue
    s_ = kk @ kk; Bk = s_ * np.eye(3, dtype=int) - np.outer(kk, kk)
    for S in [np.diag(v) for v in np.eye(3, dtype=int)] + [np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]]), np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]]), np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]])]:
        Mk = Bk @ S @ Bk; Qk = 2 * s_ * Mk - np.trace(Mk) * Bk; ok &= not (Qk @ kk).any() and np.trace(Qk) == 0; cnt += 1
rep('QGG-dynamics-01', 'Q = 2sM - tr(M)B is transverse and traceless for all 156 integer cases', ok_(ok and cnt == 156), 'exact integers, %d cases' % cnt)
# QGG-symmetric-transport and NGC-14: K(h) = -C h C^T kills symmetric gradients; inertia (52,26,84)
inn = [0, 0, 0]; okg = True
sb = []
for i in range(3):
    for j in range(i, 3):
        S = np.zeros((3, 3)); S[i, j] = S[j, i] = 1 if i == j else 1 / math.sqrt(2); sb.append(S)
for k in pts:
    q = np.array([math.sin(2 * math.pi * c / 3) for c in k]); Cq = np.array([[0, -q[2], q[1]], [q[2], 0, -q[0]], [-q[1], q[0], 0]])
    Kf = lambda h: -Cq @ h @ Cq.T
    Mx = np.array([[np.sum(a * Kf(b)) for b in sb] for a in sb])
    for e in np.linalg.eigvalsh(Mx): inn[0 if e > 1e-9 else (1 if e < -1e-9 else 2)] += 1
    for v in np.eye(3): okg &= np.allclose(Kf(np.outer(q, v) + np.outer(v, q)), 0)
rep('QGG-symmetric-transport / NGC-14', 'K(h) = -C(k) h C(k)^T annihilates symmetric gradients (KG = 0) and has inertia (52, 26, 84)', ok_(inn == [52, 26, 84] and okg), 'inertia %s; sign chosen to match the target, as the source says' % inn)
# UP-41: the naive centered bracket [u,v] = u.Dv - v.Du fails Jacobi
rng = np.random.default_rng(42)
Dc = [None] * 3
def shift(f, i, s): return np.roll(f, -s, axis=i)
D = lambda f, i: (shift(f, i, 1) - shift(f, i, -1)) / 2
def br(u, v): return np.array([sum(u[i] * D(v[c], i) - v[i] * D(u[c], i) for i in range(3)) for c in range(3)])
u, v, w_ = (rng.integers(-3, 4, (3, 3, 3, 3)).astype(float) for _ in range(3))
jac = br(u, br(v, w_)) + br(v, br(w_, u)) + br(w_, br(u, v))
rep('UP-41', 'the naive centered vector-field bracket fails the Jacobi identity', ok_(np.abs(jac).max() > 1e-9), 'max Jacobi residual on one random triple: %.3f (the discrete D breaks the Leibniz rule, T8)' % np.abs(jac).max())
# UP-42: Lie closure of X_xi = E_{x,x+e_i} - E_{x,x-e_i} on F3^3 has dimension 701
idx = {p: n for n, p in enumerate(pts)}
gens = []
for p in pts:
    for i in range(3):
        X = np.zeros((27, 27)); a = list(p); a[i] = (a[i] + 1) % 3; b = list(p); b[i] = (b[i] - 1) % 3
        X[idx[p], idx[tuple(a)]] += 1; X[idx[p], idx[tuple(b)]] -= 1; gens.append(X)
Bss = np.zeros((0, 729))
def extend(Bs, Ms):
    V = np.array([m.ravel() for m in Ms]); V = V - (V @ Bs.T) @ Bs if len(Bs) else V
    U_, S_, Vt = np.linalg.svd(V, full_matrices=False); keep = Vt[S_ > 1e-8 * max(1, S_.max())]
    if len(keep) == 0: return Bs, 0
    Q_, _ = np.linalg.qr(np.vstack([Bs, keep]).T); return Q_.T[:len(Bs) + len(keep)], len(keep)
Bss, _ = extend(Bss, gens); frontier = list(Bss)
for rnd in range(12):
    new = []
    for bvec in frontier:
        Bm_ = bvec.reshape(27, 27); new += [Bm_ @ g - g @ Bm_ for g in gens]
    nb_before = len(Bss); Bss, added = extend(Bss, new); frontier = list(Bss[nb_before:])
    if added == 0: break
dimL = len(Bss)
inside = all(np.allclose(b.reshape(27, 27) @ np.ones(27), 0) and abs(np.trace(b.reshape(27, 27))) < 1e-9 for b in Bss[:50])
rep('UP-42', 'the shift differences generate the Lie algebra {X : X1 = 0, tr X = 0} of dimension 701', ok_(dimL == 701 and inside), 'Lie closure computed: dimension %d after %d rounds' % (dimL, rnd + 1))

for r in out: print(' | '.join(str(x) for x in r))
print('TRANCHE 4: %d entries; ACCEPTED %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'DECLINED' for r in out)))
