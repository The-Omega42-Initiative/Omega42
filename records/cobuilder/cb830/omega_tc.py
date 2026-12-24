#!/usr/bin/env python3
"""CB-830 TC5: an Omega42 Floquet clock. Each site is two qutrits (9 levels) driven by the native law A on (Z/3)^2, a permutation of order 8
(one fixed point, one 8-cycle). Drive error: P_err = exp(-i (1 - err) H_A) with exp(-i H_A) = P_A. Between drives: disordered diagonal
interactions between neighbouring sites and random on-site energies. Observable: return probability of each site to its initial state
at times t = 0 mod 8 versus otherwise -> the period-8 (subharmonic) response. Compares interacting and free chains."""
import numpy as np, itertools, sys, math
rng = np.random.default_rng(3)
pts = [(a, b) for a in range(3) for b in range(3)]; idx = {p: i for i, p in enumerate(pts)}
P = np.zeros((9, 9))
for (a, b) in pts: P[idx[(b, (a + b) % 3)], idx[(a, b)]] = 1
# H_A with P = exp(-i H_A), built from the 8-cycle: v_k = sum_j exp(2 pi i j k/8) c_j / sqrt 8 has P v_k = exp(-2 pi i k/8) v_k
cyc = [idx[(1, 0)]]
while len(cyc) < 8:
    cyc.append(int(np.argmax(P[:, cyc[-1]])))
H_A = np.zeros((9, 9), complex)
for k in range(-3, 5):
    v = np.zeros(9, complex)
    for j, c in enumerate(cyc): v[c] = np.exp(2j * np.pi * j * k / 8) / math.sqrt(8)
    H_A += (2 * np.pi * k / 8) * np.outer(v, v.conj())
assert np.allclose(np.linalg.matrix_power(P, 8), np.eye(9))
def expm_h(H, s):
    e, v = np.linalg.eigh(H); return (v * np.exp(-1j * s * e)) @ v.conj().T
assert np.allclose(expm_h(H_A, 1), P)
def run(n, err, Jon, nsamp=8, T=480):
    D = 9 ** n; Pe = expm_h(H_A, 1 - err)
    st = np.array(list(itertools.product(range(9), repeat=n)))
    s0 = idx[(1, 0)]; init = np.ravel_multi_index([s0] * n, [9] * n)
    out = []
    for s in range(nsamp):
        E = np.zeros(D)
        for i in range(n - 1):
            Jm = rng.uniform(0, 2 * np.pi, (9, 9)) * Jon; E += Jm[st[:, i], st[:, i + 1]]
        for i in range(n): E += rng.uniform(0, 2 * np.pi, 9)[st[:, i]]
        phd = np.exp(-1j * E); psi = np.zeros(D, complex); psi[init] = 1; ret = []
        for t in range(T):
            pr = np.abs(psi) ** 2
            ret.append(np.mean([pr[st[:, i] == s0].sum() for i in range(n)]))
            x = psi.reshape([9] * n)
            for i in range(n): x = np.moveaxis(np.tensordot(Pe, x, axes=([1], [i])), 0, i)
            psi = phd * x.reshape(D)
        ret = np.array(ret[T // 2:]); tt = np.arange(T)[T // 2:]
        out.append(ret[tt % 8 == 0].mean() - ret[tt % 8 != 0].mean())   # period-8 contrast: 1 for a perfect clock, 0 for none
    return round(float(np.mean(out)), 3)
res = {}
for n in (2, 3, 4, 5):
    ns = 8 if n < 5 else 4
    res[n] = (run(n, 0.0, 1, nsamp=1), run(n, 0.02, 1, nsamp=ns), run(n, 0.05, 1, nsamp=ns), run(n, 0.02, 0, nsamp=2), run(n, 0.05, 0, nsamp=2))
    print(n, res[n], flush=True)
ok = all(v[0] > 0.999 for v in res.values()) and all(v[2] > 0.15 and v[2] > 5 * abs(v[4]) and v[1] > v[3] for v in res.values())
print('TC5', 'PASS' if ok else 'FAIL', 'contrast (err 0, int 0.02, int 0.05, free 0.02, free 0.05) by number of 9-level sites:', res)
sys.exit(0 if ok else 1)
