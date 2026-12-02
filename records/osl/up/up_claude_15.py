"""ΩUP-C15 (Claude): independent check of ChatGPT's XLV (proposed BT-DZ-037, native spectral response organisation).

Equilibrium: XL source a, gamma = 1, lambda = 0.05 (UP-C14). Fixed-magnitude source tangent space V = {x : sum x = 0, x.a = 0},
dimension 25. Response operator S = -K^-1 Q^T M V (74 x 25), M = d(grad U)/d rho by central differences in rho (UP-C14 functions).
Instead of XLV's Fourier projectors I use an explicit harmonic basis built from my own T3 orbit order: the dipole b (invariant)
and, for each frequency j = 1..6 and each 13-cycle, cos(2 pi j n/13) and sin(2 pi j n/13) along the cycle (4 dimensions per j).
Representation theory: the equilibrium is T3-symmetric and T3 acts on deformations by relabelling plus a rotation, so S
intertwines and G = S^T S commutes with T3; it is block diagonal in this basis (1 + 6 blocks of 4) and each 4-block has two
doubly degenerate singular values. Tests: block-diagonality, commutator, pairing, the XLV singular values, and a negative
control where the equilibrium itself is asymmetric (source a + 0.3 d)."""
import os, sys, numpy as np
from scipy.linalg import null_space
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_14 as m
c7, c9, c11, c12 = m.c7, m.c9, m.c11, m.c12
a, b = m.a, m.b
cyc = [np.array([c7.ix[p] for p in c9.Ov]), np.array([c7.ix[p] for p in c9.Ow])]
def harmonic_basis():
    B = [b]; fam = [0]
    for j in range(1, 7):
        for c in cyc:
            for f in (np.cos, np.sin):
                v = np.zeros(27); v[c] = f(2 * np.pi * j * np.arange(13) / 13); B.append(v / np.linalg.norm(v)); fam.append(j)
    return np.array(B).T, np.array(fam)
Pm = np.zeros((27, 27))                                  # (P rho)(T3 v) = rho(v): permutation of sources by the native law
for i, p in enumerate(c7.pts): Pm[c7.ix[tuple(c9.T3 @ np.array(p) % 3)], i] = 1
def response(X0, base, h=1e-6):
    x0 = X0.ravel(); Q, K = m.hessQ(X0); Bv, fam = harmonic_basis(); cols = []
    for k in range(Bv.shape[1]):
        m.set_rho(h, base, Bv[:, k]); gp = m.fz(x0)[1]; m.set_rho(-h, base, Bv[:, k]); gm = m.fz(x0)[1]
        cols.append(-np.linalg.solve(K, Q.T @ (gp - gm) / (2 * h)))
    return np.array(cols).T, Bv, fam, K
if __name__ == "__main__":
    Bv, fam = harmonic_basis()
    orth = np.abs(Bv.T @ Bv - np.eye(25)).max(); inV = max(abs(Bv.sum(0)).max(), abs(a @ Bv).max())
    print('harmonic basis: 25 vectors, orthonormal to %.1e, inside V (sum, a-component) to %.1e' % (orth, inV))
    X = m.c12.native(1); m.P['rho'] = a; x = X.ravel()
    for gam in (0.1, 1.0): m.P['gamma'] = gam; X = m.relax(x); x = X.ravel()
    print('equilibrium E = %.13f, gradient %.1e, C = %.1e' % (m.fz(x)[0], np.linalg.norm(m.fz(x)[1]), c11.coherence(X)[0]))
    S, Bv, fam, K = response(X, a); G = S.T @ S
    print('smallest K eigenvalue %.11f' % np.linalg.eigvalsh(K)[0])
    off = sum(np.linalg.norm(G[np.ix_(fam == i, fam == j)]) ** 2 for i in range(7) for j in range(7) if i != j) ** 0.5 / np.linalg.norm(G)
    T = Bv.T @ Pm @ Bv; comm = np.linalg.norm(G @ T - T @ G) / np.linalg.norm(G)
    want = {0: [.00534751], 1: [.00400238, .00198887], 2: [.00285084, .00214701], 3: [.00161188, .00125292], 4: [.00108369, .00089456], 5: [.00085356, .00072190], 6: [.00076279, .00065101]}
    ok = True; pairs = []
    for j in range(7):
        sv = np.sort(np.sqrt(np.abs(np.linalg.eigvalsh(G[np.ix_(fam == j, fam == j)]))))[::-1]
        if j: pairs.append(max(abs(sv[0] - sv[1]), abs(sv[2] - sv[3])) / sv[0]); dist = [sv[0], sv[2]]
        else: dist = [sv[0]]
        ok &= all(abs(u - w) < 5e-8 for u, w in zip(dist, want[j]))
        print('family %d: singular values %s' % (j, ['%.8f' % s for s in sv]))
    allsv = np.linalg.svd(S, compute_uv=False)
    print('block off-diagonal norm (relative) %.1e; commutator [G, T3] relative %.1e; max relative pair splitting %.1e; rank %d; condition %.2f' % (off, comm, max(pairs), int(sum(allsv > 1e-9)), allsv[0] / allsv[-1]))
    # negative control: an asymmetric equilibrium (source a + 0.3 d) gives a response that does not commute with T3
    dv = np.zeros(27); dv[1], dv[2] = 1, -1; dv /= np.sqrt(2); base = (a + 0.3 * dv) / np.sqrt(1.09)
    m.P['rho'] = base; Xa = m.relax(x); Sa, _, _, _ = response(Xa, base); Ga = Sa.T @ Sa
    comm_neg = np.linalg.norm(Ga @ T - T @ Ga) / np.linalg.norm(Ga)
    print('negative control (asymmetric equilibrium, C = %.1e): commutator relative %.2e' % (c11.coherence(Xa)[0], comm_neg))
    print('UP-C15 summary | XLV singular values reproduced: %s | G block-diagonal in the harmonic basis: %s | pairing within 1e-6: %s | negative control commutator > 1e-3: %s'
          % (ok, off < 1e-6, max(pairs) < 1e-6, comm_neg > 1e-3))
