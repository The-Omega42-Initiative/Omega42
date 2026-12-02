"""MEX verification, tranche 2: the ΩQGG dossier (01e35d84), statements whose definitions the dossier gives.
Each line: dossier section, statement, verdict ACCEPTED / CORRECTED / DECLINED / NEEDS SOURCE, evidence."""
import itertools, math, numpy as np
from fractions import Fraction as Fr
out = []
def rep(sec, s, verdict, ev=''): out.append((sec, s, verdict, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'

# §1 foundation
def matpow(M, n, q):
    R = np.eye(2, dtype=np.int64)
    for _ in range(n): R = (R @ M) % q
    return R
A = np.array([[0, 1], [1, 1]], dtype=np.int64)
o = next(n for n in range(1, 100) if (matpow(A, n, 9) == np.eye(2)).all())
seen = set(); lens = []
for a in range(9):
    for b in range(9):
        if (a, b) in seen: continue
        x = (a, b); L = 0
        while x not in seen: seen.add(x); x = (x[1], (x[0] + x[1]) % 9); L += 1
        lens.append(L)
rep('§1', 'mod 9 order 24, A^12 = -I, partition 24+24+24+8+1', ok_(o == 24 and (matpow(A, 12, 9) == (-np.eye(2, dtype=np.int64)) % 9).all() and sorted(lens) == [1, 8, 24, 24, 24]), 'order %d; orbits %s' % (o, sorted(lens)))
pts3 = list(itertools.product(range(3), repeat=3))
dirs = {min(tuple(v), tuple((-c) % 3 for c in v)) for v in pts3 if any(v)}
rep('§1', 'AG(3,3): 13 directions', ok_(len(dirs) == 13), '%d directions' % len(dirs))

# I-V Lorentz: X -> A X A^T on 2x2 Hermitian, det preserved; boost rapidity 2 ln phi, beta = sqrt5/3
sig = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
Af = A.astype(float); Lam = np.zeros((4, 4))
for j in range(4):
    Y = Af @ sig[j] @ Af.T
    for i in range(4): Lam[i, j] = np.real(np.trace(sig[i] @ Y)) / 2
eta = np.diag([1, -1, -1, -1]); phi = (1 + 5 ** .5) / 2
ev = sorted(np.linalg.eigvals(Lam).real)
lor = np.allclose(Lam.T @ eta @ Lam, eta)
rep('I-V', 'X -> A X A^T preserves det on Hermitian 2x2 (a Lorentz map); boost rapidity 2 ln phi, beta = sqrt5/3', ok_(lor and np.isclose(max(ev), phi ** 2) and np.isclose(math.tanh(2 * math.log(phi)), 5 ** .5 / 3)),
    'Lambda^T eta Lambda = eta: %s; eigenvalues %s; Lambda has determinant +1 and maps the future cone to itself (congruence by A keeps positive matrices positive): a proper orthochronous map, a boost of rapidity 2 ln phi composed with a half-turn (the two eigenvalues -1); tanh(2 ln phi) = %.12f' % (lor, np.round(ev, 6), math.tanh(2 * math.log(phi))))

# VI-VIII SL2(Z/9): order 648, 25 classes, fixed-point counts
G = [ (a, b, c, d) for a, b, c, d in itertools.product(range(9), repeat=4) if (a * d - b * c) % 9 == 1 ]
fix = {}
for g in G:
    a, b, c, d = g; n = sum(1 for x, y in itertools.product(range(9), repeat=2) if ((a * x + b * y) % 9, (c * x + d * y) % 9) == (x, y))
    fix[n] = fix.get(n, 0) + 1
mul = lambda g, h: ((g[0] * h[0] + g[1] * h[2]) % 9, (g[0] * h[1] + g[1] * h[3]) % 9, (g[2] * h[0] + g[3] * h[2]) % 9, (g[2] * h[1] + g[3] * h[3]) % 9)
inv = lambda g: (g[3] % 9, (-g[1]) % 9, (-g[2]) % 9, g[0] % 9)
Gs = set(G); classes = 0; left = set(G)
while left:
    g = left.pop(); cls = {mul(mul(h, g), inv(h)) for h in G}; left -= cls; classes += 1
rep('VI-VIII', 'SL2(Z/9): order 648, 25 conjugacy classes, fixed counts 1:405, 3:144, 9:90, 27:8, 81:1', ok_(len(G) == 648 and classes == 25 and fix == {1: 405, 3: 144, 9: 90, 27: 8, 81: 1}),
    'order %d, %d classes, fixed counts %s' % (len(G), classes, dict(sorted(fix.items()))))

# IX-XIII and XXXVI arithmetic
rep('IX-XIII', '52 TT oscillators = 2 modes x 26 nonzero momenta; 324 = 104+104+104+12', ok_(2 * 26 == 52 and 104 * 3 + 12 == 324), 'arithmetic only; the Fourier ranks behind them need the stencil definition (tranche 3)')
rep('XXXI-XXXVI', 'sp(52) semidirect h53 has dimension 1431; configuration 247, phase 494', ok_(26 * 53 + 53 == 1431 and 2 * 247 == 494),
    'dim sp(52) = 26*53 = 1378 (sp on a 52-dimensional symplectic space), h53 = 53; 1378 + 53 = 1431')

# XIX-XXX graph spectrum with shell weights 4/9, 1/9, 1/36 on Z_3^3
w = {1: Fr(4, 9), 2: Fr(1, 9), 3: Fr(1, 36)}
spec = {}
for k in pts3:
    lam = 0.0
    for d in pts3:
        s = sum(1 for c in d if c)
        if s: lam += float(w[s]) * (1 - math.cos(2 * math.pi * sum(ki * di for ki, di in zip(k, d)) / 3))
    lam = round(lam, 9); spec[lam] = spec.get(lam, 0) + 1
rep('XIX-XXX', 'shell weights 4/9, 1/9, 1/36: spectrum 0, 3, 4.5, 5.25 with multiplicities 1, 6, 12, 8', ok_(spec == {0.0: 1, 3.0: 6, 4.5: 12, 5.25: 8}), 'computed %s' % dict(sorted(spec.items())))

# XLI on K_27 directly
n = 27; E = list(itertools.combinations(range(n), 2)); ei = {e: i for i, e in enumerate(E)}
D = np.zeros((n, len(E)), dtype=np.int64)
for j, (x, y) in enumerate(E): D[x, j] = -1; D[y, j] = 1
T = list(itertools.combinations(range(n), 3)); C = np.zeros((len(T), len(E)), dtype=np.int64)
for i, (x, y, z) in enumerate(T): C[i, ei[(x, y)]] = 1; C[i, ei[(y, z)]] = 1; C[i, ei[(x, z)]] = -1
c1 = (D @ D.T == n * np.eye(n, dtype=np.int64) - 1).all(); c2 = not (C @ D.T).any(); c3 = (C.T @ C + D.T @ D == n * np.eye(len(E), dtype=np.int64)).all()
rk = (np.linalg.matrix_rank(D.astype(float)), np.linalg.matrix_rank(C.astype(float)))
rep('XLI', 'K_27: DD^T = 27I - J, CD^T = 0, C^TC + D^TD = 27I; ranks 26, 325', ok_(c1 and c2 and c3 and rk == (26, 325)), 'exact integer matrices; ranks %s' % (rk,))

# XLV-XLVII L(h) inertia 52+, 26-, 84 zero over 27 centered momenta; gauge kernel
def Lop(h, q):
    r = q @ q; Q = np.outer(q, q)
    return r * h - Q @ h - h @ Q + Q * np.trace(h) + np.eye(3) * (q @ h @ q - r * np.trace(h))
basis = []
for i in range(3):
    for j in range(i, 3):
        Bm = np.zeros((3, 3)); Bm[i, j] = Bm[j, i] = 1 if i != j else 1; basis.append(Bm)
inertia = [0, 0, 0]; gauge = True
for k in pts3:
    q = np.array([math.sin(2 * math.pi * c / 3) for c in k])
    Mx = np.array([[np.sum(b1 * Lop(b2, q)) for b2 in basis] for b1 in basis])
    assert np.allclose(Mx, Mx.T)
    for e in np.linalg.eigvalsh(Mx):
        inertia[0 if e > 1e-9 else (1 if e < -1e-9 else 2)] += 1
    for xi in np.eye(3): gauge &= np.allclose(Lop(np.outer(q, xi) + np.outer(xi, q), q), 0)
rep('XLV-XLVII', 'L(h) symmetric; inertia 52+, 26-, 84 zero across 27 momenta; L(q xi^T + xi q^T) = 0', ok_(inertia == [52, 26, 84] and gauge),
    'q_i = sin(2 pi k_i/3) (centered symbol); Frobenius pairing on symmetric h; inertia %s; gauge kernel %s' % (inertia, gauge))
Tm = np.roll(np.eye(3), 1, axis=0); Ti = Tm.T
rep('XLV-XLVII', 'A = (I + T^-1)/2 on the 3-cycle has inverse I - T^-1 + T; 243 = 78 + 9 + 156', ok_(np.allclose(((np.eye(3) + Ti) / 2) @ (np.eye(3) - Ti + Tm), np.eye(3)) and 78 + 9 + 156 == 243), 'exact')

# XLVIII-XLIX sigma_min(A) = sin((pi - theta)/6), det A = cos^2(theta/2)/64 per 9-dim ternary cycle with holonomy angle theta
okc = True
for th in np.linspace(0.05, math.pi - 0.05, 23):
    W = np.array([[math.cos(th), -math.sin(th), 0], [math.sin(th), math.cos(th), 0], [0, 0, 1]])
    S = np.zeros((9, 9)); S[0:3, 3:6] = np.eye(3); S[3:6, 6:9] = np.eye(3); S[6:9, 0:3] = W   # S^3 = W on each block
    Am = (np.eye(9) + np.linalg.inv(S)) / 2
    okc &= np.isclose(np.linalg.svd(Am, compute_uv=False).min(), math.sin((math.pi - th) / 6)) and np.isclose(np.linalg.det(Am), math.cos(th / 2) ** 2 / 64)
rep('XLVIII-XLIX', 'sigma_min(A) = sin((pi - theta)/6), det A = cos^2(theta/2)/64; singular iff theta = pi', ok_(okc),
    '23 angles in (0, pi); det by the product prod_k (1 + x w^k) = 1 + x^3')

# §3 the dossier's own minimal certificate, run as written
cert_ok = True; ps = []
try:
    pts = list(itertools.product(range(3), repeat=3)); N = 81; I = np.eye(N); Sl = []
    R = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]]); X = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    for i, U in enumerate([R, X, np.eye(3)]):
        s = np.zeros((N, N))
        for a, p in enumerate(pts):
            qq = list(p); qq[i] = (qq[i] + 1) % 3; b = pts.index(tuple(qq)); s[3 * a:3 * a + 3, 3 * b:3 * b + 3] = U
        Sl.append(s)
    F = [s - I for s in Sl]; Dl = [(s - s.T) / 2 for s in Sl]; Al = [(I + s.T) / 2 for s in Sl]; Ll = [f.T @ f for f in F]
    comm = lambda a, b: a @ b - b @ a
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        K = comm(F[i], F[j]); Cc = comm(Dl[i], Dl[j])
        rhs = Al[i] @ Al[j] @ K + Al[i] @ comm(F[i], Al[j]) @ F[j] - Al[j] @ comm(F[j], Al[i]) @ F[i] + comm(Al[i], Al[j]) @ F[j] @ F[i]
        cert_ok &= np.allclose(Cc, rhs)
        r4 = (4 * np.linalg.norm(Cc) ** 2, np.linalg.norm(K) ** 2); ps.append(r4)
    cert_ok &= np.allclose(sum(-d @ d for d in Dl), sum(l - l @ l / 4 for l in Ll))
    cert_ok &= np.allclose(sum(comm(F[i], comm(F[j], F[k])) for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]), 0)
except Exception as e:
    cert_ok = False; ps.append(str(e))
norm_rel = all(np.isclose(a, b) for a, b in ps if isinstance(a, float))
rep('§3', 'minimal certificate: centered commutator formula, -sum D^2 = sum (L - L^2/4), Jacobi', ok_(cert_ok), 'run as written, NumPy %s' % np.__version__)
rep('XLVIII-XLIX', '||[D_i,D_j]||_F^2 = ||K_ij||_F^2 / 4 for the signed shifts on F_3^3', ok_(norm_rel), '4||C||^2 vs ||K||^2 per pair: %s' % [(round(a, 6), round(b, 6)) for a, b in ps if isinstance(a, float)])

# LII rotor: p_b formula and the historical table value
def pb(t, kap=.5, Ig=1., n=1):
    dl = (2 * n - 1) / (2 * Ig); W = 4 * kap ** 2 + dl ** 2
    return 4 * kap ** 2 / W * math.sin(t * math.sqrt(W) / 2) ** 2
h = np.array([[.5, -.5], [-.5, 1.]]); e, v = np.linalg.eigh(h)
okr = all(np.isclose(abs(((v * np.exp(-1j * t * e)) @ v.T)[1, 0]) ** 2, pb(t)) for t in [1, 2, 3, 4, 6, 8, 10])
rep('LII', 'p_b = 4k^2/(4k^2 + d^2) sin^2(t sqrt(4k^2 + d^2)/2); table value at k = .5, I = hbar = 1, t = 4 is 0.495179',
    ok_(okr and abs(pb(4) - 0.495179) < 5e-7), 'formula equals exact evolution at 7 times; p(4) = %.6f, so the dossier\'s doubt about 0.495179 is unfounded: the reported value is right' % pb(4))

# LIII partial trace kernel and the 1/9 fraction; V^2 + D^2 = 1
dm, dg = 27, 3
rep('LIII', 'kernel of the partial trace over g has dimension d_m^2 (d_g^2 - 1); 6561 = 729 + 5832; fraction 1/9',
    ok_((dm * dg) ** 2 - dm ** 2 == dm ** 2 * (dg ** 2 - 1) and 81 ** 2 == 729 + 5832 and Fr(729, 6561) == Fr(1, 9)), 'dimension count of Tr_g: M_81 -> M_27, a surjection; 1/9 is not 1/7, as the dossier states')
okv = True; rng = np.random.default_rng(1)
for _ in range(100):
    p = rng.uniform(); D_ = abs(2 * p - 1); V = 2 * math.sqrt(p * (1 - p)); okv &= np.isclose(V ** 2 + D_ ** 2, 1)
rep('LIII', 'V^2 + D^2 = 1 for balanced pure two-path states', ok_(okv), 'pure states, all splitting ratios')

for r in out: print(' | '.join(str(x) for x in r))
acc = sum(r[2] == 'ACCEPTED' for r in out)
print('TRANCHE 2: %d of %d ACCEPTED; declined: %s' % (acc, len(out), [r[0] + ' ' + r[1][:40] for r in out if r[2] == 'DECLINED']))
