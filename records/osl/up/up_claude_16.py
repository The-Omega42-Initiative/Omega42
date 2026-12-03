"""ΩUP-C16 (Claude): native dynamics at the integrated equilibrium (F-15/F-16): vibration spectrum, native frequency
classification, selection rules and oscillator strengths. Instrument ΩNDYN (created on the fly).

Linearised motion on the 74-dimensional quotient: q'' + D q' + K q = Q^T M drho(t), with the minimal inertia M = I
(stated assumption, not derived). T3 acts on deformations by (U dX)(T3 v) = R dX(v), R the optimal Procrustes rotation;
U fixes X0 and commutes with K. Its eigenvalues are 13th roots of unity, giving native frequency families j = 0..6.
Facts tested: (1) U is orthogonal on the quotient and commutes with K; (2) the dimension of each family; (3) each K
eigenvalue lies in one family (pairs for j >= 1); (4) selection rule: a source of family j excites only deformation
modes of family j (Schur); (5) oscillator strengths: the share of each source family's forcing carried by each mode;
(6) dynamic and static hierarchies compared: softest mode per family against the response singular values of F-16.
OmegaSL (provisional): NDYN.MODES, NDYN.FAMILY, NDYN.STRENGTH."""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_14 as m, up_claude_15 as r15
c7, c9, c11 = m.c7, m.c9, m.c11
if __name__ == "__main__":
    X = m.c12.native(1); m.P['rho'] = m.a; x = X.ravel()
    for gam in (0.1, 1.0): m.P['gamma'] = gam; X = m.relax(x); x = X.ravel()
    Qb, K = m.hessQ(X); R = c11.coherence(X)[2]; g3 = c11.g3
    def U(dx):
        d = dx.reshape(27, 3); out = np.zeros_like(d); out[g3] = d @ R.T; return out.ravel()
    Um = np.column_stack([U(e) for e in np.eye(81)]); Ut = Qb.T @ Um @ Qb
    fix = np.linalg.norm(U(x) - x); orth = np.linalg.norm(Ut.T @ Ut - np.eye(74)); comm = np.linalg.norm(Ut @ K - K @ Ut) / np.linalg.norm(K)
    print('U X0 = X0 to %.1e; U orthogonal on the quotient to %.1e; [U, K] relative %.1e' % (fix, orth, comm))
    Pj = [sum(np.linalg.matrix_power(Ut, n) for n in range(13)) / 13] + [sum(2 * np.cos(2 * np.pi * j * n / 13) * np.linalg.matrix_power(Ut, n) for n in range(13)) / 13 for j in range(1, 7)]
    dims = [int(round(np.trace(P))) for P in Pj]
    print('family dimensions on the 74-dimensional quotient (j = 0..6): %s, total %d' % (dims, sum(dims)))
    w, V = np.linalg.eigh(K); fam = []; purity = []
    for k in range(74):
        sh = [np.linalg.norm(P @ V[:, k]) ** 2 for P in Pj]; fam.append(int(np.argmax(sh))); purity.append(max(sh))
    fam = np.array(fam); print('mode family purity: min %.6f (degenerate pairs mixed within a family are still pure)' % min(purity))
    omega = np.sqrt(w)
    for j in range(7):
        om = np.sort(omega[fam == j]); print('family %d: %2d modes; omega from %.5f to %.5f; softest %s' % (j, len(om), om[0], om[-1], ['%.5f' % o for o in om[:4]]))
    # forcing of each source family: columns of Q^T M on the harmonic basis
    Bv, sfam = r15.harmonic_basis(); h = 1e-6; F = []
    for k in range(25):
        m.set_rho(h, m.a, Bv[:, k]); gp = m.fz(x)[1]; m.set_rho(-h, m.a, Bv[:, k]); gm = m.fz(x)[1]; F.append(Qb.T @ (gp - gm) / (2 * h))
    F = np.array(F).T                                                   # 74 x 25 forcing
    leak = 0.0
    for j in range(7):
        Fj = F[:, sfam == j]; leak = max(leak, np.linalg.norm(Fj - Pj[j] @ Fj) / np.linalg.norm(Fj))
    print('selection rule: forcing of source family j outside deformation family j, max relative %.1e' % leak)
    strongest = []
    for j in range(7):
        Fj = V.T @ F[:, sfam == j]; s = np.sum(Fj ** 2, 1); s /= s.sum(); resp = np.sum((Fj / w[:, None]) ** 2, 1); resp /= resp.sum()
        k1 = int(np.argmax(resp)); strongest.append((j, omega[k1], resp[k1], s[k1]))
        print('source family %d: dominant static-response mode omega %.5f carries %.1f %% of the static response (%.1f %% of the forcing)' % (j, omega[k1], 100 * resp[k1], 100 * s[k1]))
    soft = [np.sort(omega[fam == j])[0] for j in range(7)]
    jj = np.arange(1, 7); A = np.vstack([np.ones(6), np.sin(np.pi * jj / 13) ** 2]).T; cf, res, _, _ = np.linalg.lstsq(A, np.array(soft[1:]) ** 2, rcond=None)
    print('native dispersion of the softest mode per family: omega^2 = %.4f + %.4f sin^2(pi j/13), rms residual %.4f (fit j = 1..6); j = 0 observed %.4f, fit %.4f'
          % (cf[0], cf[1], np.sqrt(res[0] / 6), soft[0] ** 2, cf[0]))
    print('softest omega per family j = 0..6: %s; strictly increasing: %s' % (['%.5f' % o for o in soft], bool(np.all(np.diff(soft) > 0))))
    mono = all(np.diff([s_[1] for s_ in strongest[1:]]) > 0)
    print('UP-C16 summary | U symmetry of K: %s | families %s | selection rule exact (< 1e-6): %s | dominant-mode omega rises with source frequency j = 1..6: %s | softest omega increases with j: %s'
          % (comm < 1e-6, dims, leak < 1e-6, mono, bool(np.all(np.diff(soft) > 0))))
