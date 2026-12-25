#!/usr/bin/env python3
"""CB-859 (R79): how long the arrow of the forgetting observer lasts in a finite environment (k = 2).
Model: after each coupled step, X's fine digit pair is exchanged with the front register of a conveyor belt of E registers (each a stored
digit pair, no own dynamics); the belt then advances by one. The whole system is a permutation; X uniform, Y = (0, 1), registers uniform.
Measured: the gain g(t) of H(X, Y) in trits; a deep return is g < half of the fresh-bath limit (pair 16/9, unit 2).
V1 the fresh-bath limits are reached for E >= 2 (pair 16/9, unit 2); with E = 1 the pair force reaches only 14/9.
V2 first deep returns, pair: E = 1 at t = 156, E = 2 at t = 519, E = 3 none to t = 3000, E = 4 at t = 99;
   unit: E = 1 at t = 350, E = 2 and 3 none to t = 3000 (E = 4 none to 1500, E = 5 pair none to 330: e4_unit.txt, e5_pair.txt).
V3 pair, E = 2: a complete return of the observer-observed entropy, g = 0, at t = 1559.
V4 the duration of the arrow is not monotone in the size of the environment (pair: 99 at E = 4 < 156 at E = 1 < 519 at E = 2).
V5 register belt and native-world environment differ at E = 1 (native: whole system returns at t = 120 for the pair force, CB-858;
   registers: no return of g to 0 within 3000 steps): the environment's own dynamics matter."""
import numpy as np, math, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
L3 = math.log2(3)
def belt(kind, E, T, k=2):
    m = 3 ** k
    grid = np.indices((m, m) + (3, 3) * E).reshape(2 + 2 * E, -1).T.astype(np.int32); N = grid.shape[0]
    X = grid[:, 0:2].copy(); Y = np.zeros((N, 2), dtype=np.int32); Y[:, 1] = 1; Z = grid[:, 2:].reshape(N, E, 2).copy(); out = []
    for t in range(T):
        key = ((X[:, 0] * m + X[:, 1]) * m + Y[:, 0]) * m + Y[:, 1]
        p = np.bincount(key, minlength=m ** 4) / N; p = p[p > 0]; out.append(-(p * np.log2(p)).sum() / L3)
        a, b, c, d = (X[:, 0].astype(np.int64), X[:, 1].astype(np.int64), Y[:, 0].astype(np.int64), Y[:, 1].astype(np.int64))
        h1 = {'weak': 3 * b * d, 'unit': b * d}.get(kind); h2 = h1
        if kind == 'pair': h1 = (b - d) ** 4; h2 = -h1
        na, nb, nc, nd = b % m, (a + b + h1) % m, d % m, (c + d + h2) % m
        nZ = Z.copy(); fa, fb = na // 3, nb // 3; na = na % 3 + 3 * nZ[:, 0, 0]; nb = nb % 3 + 3 * nZ[:, 0, 1]; nZ[:, 0, 0] = fa; nZ[:, 0, 1] = fb
        Z = np.roll(nZ, -1, axis=1); X = np.stack([na, nb], 1).astype(np.int32); Y = np.stack([nc, nd], 1).astype(np.int32)
    return np.array(out) - out[0]
def first_dip(g, lim): return next((t for t in range(10, len(g)) if g[t] < 0.5 * lim), None)
G = {('pair', E): belt('pair', E, 3000 if E < 4 else 220) for E in (1, 2, 3, 4)}
G.update({('unit', E): belt('unit', E, 3000) for E in (1, 2, 3)})
for key, g in sorted(G.items()):
    lim = 16 / 9 if key[0] == 'pair' else 2.0
    print('   %-4s E = %d: max %.4f, first deep return %s, min after t = 10 %.4f' % (key + (g.max(), first_dip(g, lim), g[10:].min())))
check('V1 fresh-bath limits reached for E >= 2 (pair 16/9, unit 2); E = 1 pair reaches 14/9',
      all(abs(G[('pair', E)].max() - 16 / 9) < 1e-9 for E in (2, 3, 4)) and all(abs(G[('unit', E)].max() - 2) < 1e-9 for E in (1, 2, 3)) and abs(G[('pair', 1)].max() - 14 / 9) < 1e-9)
fd = {key: first_dip(g, 16 / 9 if key[0] == 'pair' else 2.0) for key, g in G.items()}
check('V2 first deep returns: pair 156, 519, none, 99 (E = 1 to 4); unit 350, none, none (E = 1 to 3)',
      [fd[('pair', E)] for E in (1, 2, 3, 4)] == [156, 519, None, 99] and [fd[('unit', E)] for E in (1, 2, 3)] == [350, None, None])
check('V3 pair, E = 2: complete return g = 0 at t = 1559', abs(G[('pair', 2)][1559]) < 1e-9 and all(abs(G[('pair', 2)][t]) > 1e-9 for t in range(1, 1559)))
check('V4 the arrow is not monotone in the environment size (pair: 99 at E = 4 < 156 at E = 1 < 519 at E = 2)', fd[('pair', 4)] < fd[('pair', 1)] < fd[('pair', 2)])
check('V5 register belt at E = 1 never returns to g = 0 within 3000 steps (the native-world environment returns at 120, CB-858)', all(abs(G[('pair', 1)][t]) > 1e-9 for t in range(1, 3000)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
