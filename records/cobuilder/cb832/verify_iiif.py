#!/usr/bin/env python3
"""CB-832: recompute ChatGPT OmegaPHYSICS III-F (a43d3c36).
(1) relabeling control: a local relabeling S conjugating A to any permutation of cycle type (1,8), applied to drive, interactions,
    initial state and observable, gives the identical TC6 signal (n = 3, 200 steps);
(2) min cut <= min weighted degree <= 2W/N on random weighted graphs;
(3) Potts bonds J*[s_i != s_j]: minimum nonconstant energy = min cut, independent of q (q = 8, 24; n = 4)."""
import numpy as np, itertools, math, sys
sys.path.insert(0, '../cb831')
rng = np.random.default_rng(11); bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
pts = [(a, b) for a in range(3) for b in range(3)]; idx = {p: i for i, p in enumerate(pts)}
P = np.zeros((9, 9))
for (a, b) in pts: P[idx[(b, (a + b) % 3)], idx[(a, b)]] = 1
cyc = [idx[(1, 0)]]
while len(cyc) < 8: cyc.append(int(np.argmax(P[:, cyc[-1]])))
def HA_for(cyc):
    H = np.zeros((9, 9), complex)
    for k in range(-3, 5):
        v = np.zeros(9, complex)
        for j, c in enumerate(cyc): v[c] = np.exp(2j * np.pi * j * k / 8) / math.sqrt(8)
        H += (2 * np.pi * k / 8) * np.outer(v, v.conj())
    return H
def expm_h(H, s):
    e, v = np.linalg.eigh(H); return (v * np.exp(-1j * s * e)) @ v.conj().T
def signal(H, E1, E0, s0, n=3, err=0.03, T=200):
    D = 9 ** n; Pe = expm_h(H, 1 - err); st = np.array(list(itertools.product(range(9), repeat=n)))
    E = np.zeros(D)
    for i in range(n - 1): E += E1[i][st[:, i], st[:, i + 1]]
    for i in range(n): E += E0[i][st[:, i]]
    phd = np.exp(-1j * E); psi = np.zeros(D, complex); psi[np.ravel_multi_index([s0] * n, [9] * n)] = 1; r = []
    for t in range(T):
        pr = np.abs(psi) ** 2; r.append(np.mean([pr[st[:, i] == s0].sum() for i in range(n)]))
        x = psi.reshape([9] * n)
        for i in range(n): x = np.moveaxis(np.tensordot(Pe, x, axes=([1], [i])), 0, i)
        psi = phd * x.reshape(D)
    return np.array(r)
E1 = [rng.uniform(0, 2 * np.pi, (9, 9)) for _ in range(2)]; E0 = [rng.uniform(0, 2 * np.pi, 9) for _ in range(3)]
s = rng.permutation(9)                       # relabeling x -> s[x]
cyc2 = [int(s[c]) for c in cyc]
E1s = [np.empty((9, 9)) for _ in range(2)]; E0s = [np.empty(9) for _ in range(3)]
for i in range(2):
    for x in range(9):
        for y in range(9): E1s[i][s[x], s[y]] = E1[i][x, y]
for i in range(3):
    for x in range(9): E0s[i][s[x]] = E0[i][x]
r1 = signal(HA_for(cyc), E1, E0, idx[(1, 0)]); r2 = signal(HA_for(cyc2), E1s, E0s, int(s[idx[(1, 0)]]))
check('III-F relabeling control: conjugated drive, interactions, initial state and observable give the identical signal', np.allclose(r1, r2, atol=1e-12), 'max difference %.1e' % np.abs(r1 - r2).max())
def mincut(n, W):
    best = None
    for r in range(1, n):
        for S in itertools.combinations(range(n), r):
            S = set(S); c = sum(W[i, j] for i in range(n) for j in range(i + 1, n) if (i in S) != (j in S))
            best = c if best is None else min(best, c)
    return best
ok = True
for _ in range(200):
    n = int(rng.integers(3, 8)); W = np.triu(rng.uniform(0, 1, (n, n)) * (rng.uniform(0, 1, (n, n)) < 0.6), 1); W = W + W.T
    if W.sum() == 0: continue
    mc = mincut(n, W); deg = W.sum(1).min(); tot = W.sum() / 2
    ok &= mc <= deg + 1e-12 <= 2 * tot / n + 2e-12
check('III-F min cut <= min weighted degree <= 2W/N (200 random weighted graphs)', ok)
ok = True
for q in (8, 24):
    n = 4; W = np.triu(rng.uniform(0.2, 1, (n, n)), 1); W = W + W.T; mc = mincut(n, W); m = None
    for sv in itertools.product(range(q), repeat=n - 1):
        sv = (0,) + sv
        if len(set(sv)) == 1: continue
        e = sum(W[i, j] for i in range(n) for j in range(i + 1, n) if sv[i] != sv[j]); m = e if m is None else min(m, e)
    ok &= abs(m - mc) < 1e-12
check('III-F Potts bonds: minimum nonconstant energy = min cut, independent of q (q = 8, 24; complete weighted graph, n = 4)', ok)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
