"""MEX tranche 12 (Claude): independent verification of ChatGPT's XXVIII (balanced sources), XXIX (relational
diffusion) and XXX / BT-DZ-030 (reciprocal coupling obstruction). Own code; reuses only the independent energy of
up_claude_07.py. Negative controls included. Run from records/osl/mex/ on cobuilder/mailbox."""
import itertools, os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'up'))
import up_claude_07 as c7
from scipy.optimize import minimize
I, Jx = c7.I, c7.Jx; out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'ACCEPT' if ok else 'DECLINE', ev))
H = np.eye(27) - 1 / 27
def green(L): return np.linalg.inv(L + 1 / 27) - 1 / 27     # exact pseudoinverse of a connected Laplacian; np.linalg.pinv with default rcond can invert the numerical zero mode
# ---------- XXVIII
def logjac(X):                       # rows: gradient of log d_e^2 - mean_e log d^2 (centred), 351 x 81
    d = X[I] - X[Jx]; ds = np.sum(d * d, 1); B = np.zeros((351, 27, 3))
    B[np.arange(351), I] = 2 * d / ds[:, None]; B[np.arange(351), Jx] = -2 * d / ds[:, None]
    B = B.reshape(351, 81); return B - B.mean(0), B
def generators(X):
    T = [np.tile(e, 27) for e in np.eye(3)]
    R = [np.cross(np.eye(3)[k], X).ravel() for k in range(3)]
    return np.array(T + R + [X.ravel()]).T          # 81 x 7
rng = np.random.default_rng(12); Xr = rng.normal(size=(27, 3))
Bc, B = logjac(Xr); Gn = generators(Xr)
ranks = (np.linalg.matrix_rank(Bc, tol=1e-9), np.linalg.matrix_rank(logjac(c7.grid)[0], tol=1e-9))
ann = np.abs(Bc @ Gn).max(); ctrl = B[0] @ Xr.ravel()            # single edge: radial derivative 2
rep('T12.1', 'XXVIII: centred log-distance sources annihilate translations, rotations and scale; rank 74 = 81 - 7, nullity 277 on the 351 sources',
    ann < 1e-10 and ranks == (74, 74) and abs(ctrl - 2) < 1e-12, 'max |B G| %.1e; rank random/grid %s; negative control single edge radial derivative %.12f' % (ann, tuple(int(x) for x in ranks), ctrl))
# ---------- XXIX
def lap(X, p, normalise=True):
    d = np.sqrt(np.sum((X[:, None] - X[None]) ** 2, 2)); W = np.where(np.eye(27) > 0, 0, 1.0)
    W[W > 0] = d[W > 0] ** (-p)
    if normalise: W = W * 27 / W.sum()
    return np.diag(W.sum(1)) - W, d
L0, _ = lap(c7.grid, 0); G0 = green(L0)
rep('T12.2', 'XXIX: p = 0 normalised to mean degree 1 gives L = 27H/26, pseudoinverse 26H/27, gap 27/26 (no distance information)',
    np.allclose(L0, 27 * H / 26) and np.allclose(G0, 26 * H / 27), 'gap %.9f' % np.linalg.eigvalsh(L0)[1])
grid1 = np.array(list(itertools.product(range(3), repeat=3)), float) - 1
iu = np.triu_indices(27, 1); vals = []
for p in range(1, 5):
    L, d = lap(grid1, p); G = green(L); vals.append((np.corrcoef(1 / d[iu], G[iu])[0, 1], np.linalg.eigvalsh(L)[1]))
want_c = [.989394716, .976787225, .964056467, .955293536]; want_g = [.824907289, .641231825, .502240223, .408104914]
rep('T12.3', 'XXIX: grid correlations between 1/d and the Green function, and spectral gaps, p = 1..4',
    all(abs(v[0] - a) < 1e-8 and abs(v[1] - b) < 1e-8 for v, a, b in zip(vals, want_c, want_g)), 'corr %s; gaps %s' % ([round(float(v[0]), 9) for v in vals], [round(float(v[1]), 9) for v in vals]))
r = np.random.default_rng(42); r.normal(size=81); z = r.normal(size=81)
eq, Xe = c7.relax(z)
ge = [np.linalg.eigvalsh(lap(Xe, p)[0])[1] for p in range(5)]
want_e = [1.038461538, .201940955, .019092964, .001110058, .000050430721]
rep('T12.4', 'XXIX: equilibrium from ChatGPT seed 42; spectral gaps p = 0..4 (the gap collapses with p: nearly disconnected diffusion)',
    all(abs(a - b) / b < 1e-4 for a, b in zip(ge, want_e)), 'E = %.13f; gaps %s' % (eq, ['%.9g' % g for g in ge]))
# ---------- XXX / BT-DZ-030
rho = np.zeros(27); rho[0] = 1; rho[26] = -1
def field(X, p=1, normalise=True, alpha=0.0):
    L, _ = lap(X, p, normalise); L = (1 - alpha) * L + alpha * 27 * H / 26
    return -0.5 * rho @ green(L) @ rho, L
rows = []; bound_ok = True
for eps in (1e-2, 1e-4, 1e-6):
    Y = grid1.copy(); Y[2] = Y[1] + eps * np.array([1.0, 0, 0]); Yn = c7.norm(Y.ravel())
    e, L = field(Yn); Eg = c7.energy(Yn)
    Reff = -2 * e; bound_ok &= Reff >= 1 / L[0, 0] - 1e-9
    eu, _ = field(Yn, normalise=False); ea, _ = field(Yn, alpha=0.1)
    rows.append((eps, Eg + 0.001 * e, eu, ea))
want = [.772397961, .719457792, -4.577085535]
rep('T12.5', 'XXX: collapsing a non-source pair drives the coupled energy to -infinity under mean-degree-normalised inverse-power weights; R_eff(s,t) >= 1/deg(s)',
    all(abs(r_[1] - w) < 1e-6 for r_, w in zip(rows, want)) and bound_ok, 'coupled energies %s' % [round(float(r_[1]), 9) for r_ in rows])
# refinement: the cause is the normalisation. Unnormalised weights d^-p >= 2^-p on the unit-norm centred sphere (|x_i| <= 1).
bnd = 2 ** 1 * (rho @ rho) / 27 / 2; bnda = 26 / (27 * 0.1) * (rho @ rho) / 2
rep('T12.6', 'refinement: without the mean-degree normalisation the field energy is bounded below by -2^p |rho|^2/54 (here -%.4f) for every configuration; the floor alpha = 0.1 bounds it by -26|rho|^2/(54 alpha) (here -%.4f), and that bound is approached' % (bnd, bnda)
    , all(r_[2] >= -bnd - 1e-12 for r_ in rows) and all(r_[3] >= -bnda - 1e-9 for r_ in rows) and rows[-1][3] < -0.99 * bnda, 'unnormalised field energies %s; alpha = 0.1 field energies %s' % ([round(float(r_[2]), 6) for r_ in rows], [round(float(r_[3]), 6) for r_ in rows]))
# ---------- T12.7 (new): does the floor remedy keep points apart in practice?
Xs = Xe * np.linalg.norm(Xe); dd = np.sum((Xs[I] - Xs[Jx]) ** 2, 1)
k = next(k for k in np.argsort(dd) if not {I[k], Jx[k]} & {0, 26}); i_, j_ = I[k], Jx[k]
Yc = Xs.copy(); Yc[j_] = Yc[i_] + 1e-6 * (Yc[j_] - Yc[i_]) / np.linalg.norm(Yc[j_] - Yc[i_]); Yc = c7.norm(Yc.ravel())
cmp = {}
for lab_, kw in (('alpha=0.1', dict(alpha=0.1)), ('alpha=0.5', dict(alpha=0.5)), ('alpha=1 (uniform)', dict(alpha=1.0)), ('unnormalised', dict(normalise=False))):
    cmp[lab_] = (c7.energy(Yc) + 0.001 * field(Yc, **kw)[0], c7.energy(Xe) + 0.001 * field(Xe, **kw)[0])
ok7 = cmp['alpha=0.1'][0] < cmp['alpha=0.1'][1] and cmp['alpha=0.5'][0] < cmp['alpha=0.5'][1] and cmp['unnormalised'][0] > cmp['unnormalised'][1] and cmp['alpha=1 (uniform)'][0] > cmp['alpha=1 (uniform)'][1]
rep('T12.7', 'new: with the floor alpha = 0.1 or 0.5 (gamma = 0.001), merging the closest non-source pair of the equilibrium to separation 1e-6 lowers the coupled energy below the separated equilibrium, so the minimiser exists but its separation is set by the weak log barrier (order exp(-10^3)); without normalisation, or at alpha = 1, the separated equilibrium wins',
    ok7, 'pair (%d,%d); (collapsed, separated): %s' % (i_, j_, {a: (round(float(b[0]), 7), round(float(b[1]), 7)) for a, b in cmp.items()}))
for o in out: print(' | '.join(o))
print('TRANCHE 12: %d of %d ACCEPT, DECLINED %d' % (sum(o[2] == 'ACCEPT' for o in out), len(out), sum(o[2] == 'DECLINE' for o in out)))
