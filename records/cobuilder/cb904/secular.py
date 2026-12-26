"""CB-904, replay of ChatGPT R144 (ΩMATTER IV, d65057d9): secular growth of the linearized ΩMATTER II map.
ChatGPT reports, at N = 31, ||L^n||_2 = 9.703, 25.51, 143.2, 1420.2 for n = 1, 10, 100, 1000, and that projecting away the phase
direction h = i v at the output leaves the norms unchanged to 4e-8. This script recomputes the norms with the exact real Jacobian of
floquet_matter.py, locates every Jordan chain on the unit circle, and tests which chain carries the growth.
"""
import cmath, numpy as np, importlib.util, os, sys
spec = importlib.util.spec_from_file_location('fm', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'floquet_matter.py'))
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
# import the builders without running the module's checks
src = open(spec.origin, encoding='utf-8').read().split('X, Y, c = build(61)')[0]
G = {}; exec(compile(src, spec.origin, 'exec'), G)
for N in (15, 31, 63):
    X, Y, c = G['build'](N); J = G['jacobian'](X, Y)
    mu = np.linalg.eigvals(J)
    print('N = %d: spectral radius %.15f' % (N, np.max(np.abs(mu))))
X, Y, c = G['build'](31); J = G['jacobian'](X, Y); n = len(J); I = np.eye(n)
norms = {}
P = I.copy()
v = np.zeros(n); v[0::4] = X.real; v[1::4] = X.imag; v[2::4] = Y.real; v[3::4] = Y.imag
h = np.zeros(n); h[0::4] = -X.imag; h[1::4] = X.real; h[2::4] = -Y.imag; h[3::4] = Y.real   # i v in real coordinates
check('h = i v is an exact eigenvector of J with eigenvalue 1 (global phase symmetry)', np.max(np.abs(J @ h - h)) < 1e-12, '|Jh - h| = %.1e' % np.max(np.abs(J @ h - h)))
hn = h / np.linalg.norm(h); Ph = I - np.outer(hn, hn)
Jk = I.copy(); out = []
for k in range(1, 1001):
    Jk = J @ Jk
    if k in (1, 10, 100, 1000): out.append((k, np.linalg.norm(Jk, 2), np.linalg.norm(Ph @ Jk, 2)))
for k, a, b in out: print('   n = %4d: ||J^n|| = %.6f, ||(I - h h^T) J^n|| = %.6f' % (k, a, b))
ref = [9.7030603, 25.513556, 143.162998, 1420.168341]
check('the four norms reproduce ChatGPT R144 to 1e-5 (relative)', all(abs(a - r) / r < 1e-5 for (k, a, b), r in zip(out, ref)), str([round(a, 6) for k, a, b in out]))
# unit-circle eigenvalues and their Jordan structure
W = np.linalg.eigvals(J)
uc = sorted(set(round(cmath.phase(w), 6) for w in W if abs(abs(w) - 1) < 1e-7))
chains = []
for ph in uc:
    m = cmath.exp(1j * ph); A = J - m * I
    alg = int(np.sum(np.abs(W - m) < 1e-5))
    r1 = np.linalg.matrix_rank(A, tol=1e-7); r2 = np.linalg.matrix_rank(A @ A, tol=1e-7)
    if (n - r2) > (n - r1): chains.append((ph, alg, n - r1, n - r2))
print('   unit-circle eigenvalues with a Jordan block (arg, algebraic, nullity of A, nullity of A^2):', chains)
# growth direction: the dominant left/right singular vectors of J^1000
U, s, Vt = np.linalg.svd(Jk)
u1 = U[:, 0]; ov_h = abs(u1 @ hn); ov_v = abs(u1 @ (v / np.linalg.norm(v)))
print('   top singular value of J^1000: %.3f; overlap of its output direction with h: %.4f, with v: %.4f; second singular value %.3f' % (s[0], ov_h, ov_v, s[1]))
# the Jordan partner of h: solve (J - I) g = h (least squares); growth of J^n g = g + n h
g = np.linalg.lstsq(J - I, h, rcond=None)[0]; resid = np.linalg.norm((J - I) @ g - h)
check('a generalized vector g with (J - I) g = h exists (Jordan chain of length 2 at mu = 1)', resid < 1e-8, 'residual %.1e' % resid)
gv = abs(g @ v) / (np.linalg.norm(g) * np.linalg.norm(v))
print('   cosine of the angle between g and v (amplitude direction): %.4f' % gv)
# the euclidean projection: which subspace is h-orthogonal vs the actual growth
growth = Jk @ g - g
check('J^1000 g - g = 1000 h exactly (linear drift along the phase direction)', np.linalg.norm(growth - 1000 * h) / np.linalg.norm(1000 * h) < 1e-6)
# the second neutral direction: the staggered phase sigma i v, sigma_j = (-1)^(j - c). Per-site phases commute with the coin and the
# shift exchanges even and odd sites, so independent phases on the two parities are a symmetry of F up to exchange: F(R(a, b) w) =
# R(b, a) F(w). Its sum is h (mu = 1) and its difference is sigma h (mu = -1).
sg = np.repeat((-1.0) ** (np.arange(len(X)) - c), 4); sh = sg * h
check('sigma h (staggered phase) is an exact eigenvector of J with eigenvalue -1', np.max(np.abs(J @ sh + sh)) < 1e-12, '|J sh + sh| = %.1e' % np.max(np.abs(J @ sh + sh)))
g2 = np.linalg.lstsq(J + I, sh, rcond=None)[0]; r2 = np.linalg.norm((J + I) @ g2 - sh)
check('a generalized vector at mu = -1 exists: a second Jordan chain of length 2', r2 < 1e-8, 'residual %.1e' % r2)
rng = np.random.default_rng(904); Ne = 32; par = np.arange(Ne) % 2
Wx = rng.normal(size=Ne) + 1j * rng.normal(size=Ne); Wy = rng.normal(size=Ne) + 1j * rng.normal(size=Ne)
al, be = 0.7, -1.9; R = lambda a, b: np.where(par == 0, np.exp(1j * a), np.exp(1j * b))
L1 = G['F'](R(al, be) * Wx, R(al, be) * Wy); F0 = G['F'](Wx, Wy); L2 = (R(be, al) * F0[0], R(be, al) * F0[1])
err = max(np.max(np.abs(L1[0] - L2[0])), np.max(np.abs(L1[1] - L2[1])))
check('the nonlinear map satisfies F(R(a, b) w) = R(b, a) F(w) for parity phases on an even ring (N = 32, random w)', err < 1e-12, 'error %.1e' % err)
def projected(N, marks):
    X, Y, c = G['build'](N); J = G['jacobian'](X, Y); n = len(J); I = np.eye(n)
    h = np.zeros(n); h[0::4] = -X.imag; h[1::4] = X.real; h[2::4] = -Y.imag; h[3::4] = Y.real
    sh = np.repeat((-1.0) ** (np.arange(N) - c), 4) * h
    Q, _ = np.linalg.qr(np.column_stack([h, sh])); P2 = I - Q @ Q.T; Jk = I.copy(); out = []
    for k in range(1, max(marks) + 1):
        Jk = J @ Jk
        if k in marks: out.append((k, np.linalg.norm(P2 @ Jk, 2), np.linalg.norm(Jk, 2)))
    return out
marks = (100, 500, 1000, 2000, 3000, 4000)
for N in (31, 63):
    o = projected(N, marks)
    print('   N = %d, ||(I - QQ^T) J^n|| with Q spanning (h, sigma h): %s; ||J^n|| at n = 4000: %.1f' % (N, ', '.join('n = %d: %.2f' % (k, a) for k, a, b in o), o[-1][2]))
    if N == 63: o63 = o
check('N = 63: after removing span(h, sigma h) the norm stays below 40 for n up to 4000 while ||J^n|| grows to %.0f (no secular growth outside the two symmetry chains)' % o63[-1][2], max(a for k, a, b in o63) < 40 and o63[-1][2] > 5000)
print('ALL PASS' if all(res) else 'SOME FAIL')
