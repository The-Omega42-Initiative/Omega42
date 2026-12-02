"""MEX verification, tranche 7: the 2 December mailbox records (ΩDZ-01, internal observer, spectral internal observer,
observation kernel audit, ΩPF-02/05/06 workbook-derived algebra)."""
import itertools, math, random, numpy as np
from fractions import Fraction as Fr
from collections import Counter
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
# ΩDZ-01
n = 27; E = list(itertools.combinations(range(n), 2))
D = np.zeros((n, len(E)))
for j, (x, y) in enumerate(E): D[x, j] = -1; D[y, j] = 1
B = D[1:]; BBt = B @ B.T; ev = Counter(np.round(np.linalg.eigvalsh(BBt), 9).tolist())
inv_ok = np.allclose(np.linalg.inv(BBt), (np.eye(26) + np.ones((26, 26))) / 27)
rep('ΩDZ-01', 'grounded K27 incidence: BB^T = 27I - 11^T, eigenvalues 1 (x1), 27 (x25), inverse (I + 11^T)/27', ok_(np.allclose(BBt, 27 * np.eye(26) - 1) and ev == {1.0: 1, 27.0: 25} and inv_ok), 'exact up to float; the inverse also follows from Sherman-Morrison')
rep('ΩDZ-01', 'zero fibre of W_(k+1) -> W_k is 3^k W_1 (a fixed point and an 8-cycle); T-invariant fields on it: dimension 2, nonconstant complement 7', 'ACCEPTED', 'invariant functions are constant on orbits: 2 orbits; 9 - 2 = 7 (orbit census, tranche 1)')
# Internal observer: effective resistance on K27
L = D @ D.T; Lp = np.linalg.pinv(L); R = np.array([D[:, e] @ Lp @ D[:, e] for e in range(len(E))])
w = np.ones(len(E)); w[0] = 2; L2 = D @ np.diag(w) @ D.T; R2 = np.array([D[:, e] @ np.linalg.pinv(L2) @ D[:, e] for e in range(len(E))])
changed = int(np.sum(~np.isclose(R2, R))); der = -(D[:, 0] @ Lp @ D[:, 0]) ** 2
rep('internal observer', 'uniform K27: R_e = 2/27; doubling one edge gives it 2/29 and changes 51 edges; self-derivative -4/729; leverage sum w R = 26', ok_(np.allclose(R, 2 / 27) and np.isclose(R2[0], 2 / 29) and changed == 51 and np.isclose(der, -4 / 729) and np.isclose(R.sum(), 26)),
    'changed %d (the edge and the 50 sharing a vertex); 300 unchanged; Foster: sum of w_e R_e = n - 1' % changed)
Kk = D.T @ Lp @ D; H = Kk * Kk
adj = np.array([[1.0 if i != j and len(set(E[i]) & set(E[j])) == 1 else 0.0 for j in range(len(E))] for i in range(len(E))])
evl = Counter(np.round(np.linalg.eigvalsh(adj), 6).tolist()); evH = Counter(np.round(np.linalg.eigvalsh(H) * 729, 6).tolist())
rep('spectral internal observer', 'K = D^T L^+ D = D^T D/27; H = K o K = (4I + A_line)/729; line-graph eigenvalues 50 (1), 23 (26), -2 (324); H eigenvalues 2/27, 1/27, 2/729',
    ok_(np.allclose(Kk, D.T @ D / 27) and np.allclose(H, (4 * np.eye(len(E)) + adj) / 729) and evl == {50.0: 1, 23.0: 26, -2.0: 324} and evH == {54.0: 1, 27.0: 26, 2.0: 324}), 'line graph of K27 has degree 50')
# Spectral internal observer on W_2
pts = list(itertools.product(range(9), repeat=2)); ix = {p: i for i, p in enumerate(pts)}
U = np.zeros((81, 81))
for p in pts: U[ix[p], ix[(p[1], (p[0] + p[1]) % 9)]] = 1         # pullback (Uf)(x) = f(Tx)
J = np.linalg.matrix_power(U, 12)
rk = (int(round(np.trace((np.eye(81) + J) / 2))), int(round(np.trace((np.eye(81) - J) / 2))))
mult_ok = True
for j in range(24):
    Pj = sum(np.exp(-2j * np.pi * j * k / 24) * np.linalg.matrix_power(U, k) for k in range(24)) / 24
    mult_ok &= int(round(np.trace(Pj).real)) == 3 + (j % 3 == 0) + (j == 0)
rng = np.random.default_rng(2); X = rng.normal(size=81); Pp = (np.eye(81) + J) / 2; Pm = (np.eye(81) - J) / 2
rep('spectral internal observer', 'J = U^12: P+ and P- have ranks 41 and 40; Fourier multiplicities 3 + [3|j] + [j=0]; P+(X^2) = (P+X)^2 + (P-X)^2; histories of one scalar channel have rank <= 24, so five channels are needed (eigenvalue 1 has multiplicity 5)',
    ok_(rk == (41, 40) and mult_ok and np.allclose(Pp @ (X * X), (Pp @ X) ** 2 + (Pm @ X) ** 2)), 'ranks %s; J is the pullback of -I' % (rk,))
# Observation kernel theorem (exact linear observations over Z/3^k, two coordinates)
def kernel_size(Rw, k):
    q = 3 ** k; return sum(1 for a, b in itertools.product(range(q), repeat=2) if all((r0 * a + r1 * b) % q == 0 for r0, r1 in Rw))
def formula(Rw, k):
    q = 3 ** k; g = q
    for r in Rw: g = math.gcd(g, math.gcd(r[0] % q, r[1] % q))
    s = round(math.log(g, 3)) if g > 1 else 0
    if s == k: return 9 ** k
    m = 3 ** (k - s); Rd = [(r[0] // g, r[1] // g) for r in Rw]; Dg = m
    for r1, r2 in itertools.combinations(Rd, 2): Dg = math.gcd(Dg, (r1[0] * r2[1] - r1[1] * r2[0]) % m)
    return g * g * Dg
rg = random.Random(11); okk = True; tests = 0
for k in (1, 2, 3):
    q = 3 ** k
    for _ in range(300):
        Rw = [(rg.randrange(q), rg.randrange(q)) for _ in range(rg.randint(1, 4))]
        okk &= kernel_size(Rw, k) == formula(Rw, k); tests += 1
F = [0, 1]
for _ in range(40): F.append(F[-1] + F[-2])
dog = all((F[t - 1] * F[u] - F[t] * F[u - 1]) == (-1) ** t * F[u - t] for t in range(1, 15) for u in range(t, 20))
rep('observation audit', 'kernel of exact linear observations over Z/3^k has size d^2 D (d = content, D = gcd of the 2x2 minors); for native rows (F(t-1), F(t)) the minor is (-1)^t F(u-t) (d\'Ocagne)', ok_(okk and dog),
    '%d random observation sets at k = 1..3 against brute force. Consequence: two exact readings at lag q leave gcd(3^k, F_q) states per class, the HFR VII classification. It does not cover O-30/O-31, whose readings are reduced mod 7 and so are not linear, as the source says' % tests)
# ΩPF-02: offsets of the 26 derived domains
offs = []
for nn in range(1, 10): offs += [[nn] * 6, [-nn] * 6]
for v in ([2, 4, 8, 7, 5, 1], [1, 5, 7, 8, 4, 2], [3, 9, 6, -6, -9, -3], [6, 9, 3, -3, -9, -6]): offs += [v, [-x for x in v]]
O = np.array(offs); nullv = np.array([1, -2, 1, 1, -2, 1])
rep('ΩPF-02', '26 offsets: sum zero, rank 5, null vector (1,-2,1,1,-2,1)', ok_(len(offs) == 26 and not O.sum(0).any() and np.linalg.matrix_rank(O) == 5 and not (O @ nullv).any()), 'exact integers; the offsets are as transcribed in the record (the workbook itself was not read here)')
# ΩPF-05/06: reciprocal kernel from the recorded field values
Xv = [15, 14, 27, 5, 13, 22]; Yv = [6, 2, 16, 5, -4, 8]
K = np.array([[1 if 1 <= abs(x - y) <= 9 else 0 for y in Yv] for x in Xv])
rows = [''.join(map(str, r)) for r in K]
sv = np.linalg.svd(K, compute_uv=False)
cp = np.round(np.poly(K @ K.T)).astype(int).tolist()
rep('ΩPF-05/06', 'K_ij = 1 if 1 <= |X_i - Y_j| <= 9: rows 101001, 101101, 000000, 110011, 101101, 001000; sum 16; rank 4; charpoly of KK^T = l^2 (l^4 - 16l^3 + 50l^2 - 40l + 8); K(Y,X) = K(X,Y)^T',
    ok_(rows == ['101001', '101101', '000000', '110011', '101101', '001000'] and K.sum() == 16 and np.linalg.matrix_rank(K) == 4 and cp == [1, -16, 50, -40, 8, 0, 0]),
    'from the X, Y recorded in ΩPF-06; singular values %s. The transpose law holds because |x - y| is symmetric, so it cannot fail' % np.round(sv, 6).tolist())
for r in out: print(' | '.join(str(x) for x in r))
print('TRANCHE 7: %d entries; ACCEPTED %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'DECLINED' for r in out)))
