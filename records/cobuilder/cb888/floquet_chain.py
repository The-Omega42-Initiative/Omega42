"""CB-888: recompute ChatGPT ΩMATTER IX (302e188d) and answer its next question: period-two backgrounds have
oscillatory Floquet bands.
Decorated periodic chain, N cells, twins X_c, Y_c, gates Z_c between cells c and c + 1, edges X_c -> Z -> Y_c of weight 4
to both gates of cell c (d = 2, d w = 8 = -1 mod 9).
F1 (D, ChatGPT) static background b = (s, -s) per cell, s = -1/2: every edge derivative is 4 w (-1/2)^3 = -2, so H = -2 L
   (L the unweighted Laplacian), mu = spectrum of 2L; ChatGPT's bands mu in {4} and 6 +- 2 sqrt(1 + 8 cos^2(theta/2))
   agree with the eigenvalues of 2L (N = 12).
F2 (D, ChatGPT) static: each mode obeys lambda^2 - (1 - mu) lambda - 1 = 0, real roots of product -1; no oscillation.
F3 (D, CB-888) period-two background: every cell runs the pair vacuum (a, b) = (0, s) <-> (s, 0) of ΩMATTER II
   (s + 8 s^4 = 0, s = -1/2), all in phase. The step with b = (s, -s) has H = -2L, the step with b = 0 has H = 0. The
   two-step monodromy of a mode mu is [[1, 1], [1 - mu, 2 - mu]], determinant 1, trace 3 - mu: elliptic exactly for
   1 < mu < 5. So the flat band mu = 4 (rotation by exactly 1/3) and the part mu in (1, 4] of the lower band are genuinely
   oscillatory Floquet modes, with nonreal multipliers on the unit circle; mu <= 1 and the upper band [8, 12] are hyperbolic.
F4 (D) the formula matches the Floquet multipliers computed from the full Jacobians of the nonlinear chain (N = 12).
F5 (X) nonlinear test at the real place: the background is linearly unstable through its hyperbolic modes, so every seed
   escapes; a seed in the flat band (rounding seeds the rest) escapes later than a generic seed. Not stable.
"""
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
N = 12; w = 4.0; s = -0.5
idx = {}
for c in range(N): idx[('X', c)] = len(idx); idx[('Y', c)] = len(idx)
for c in range(N): idx[('Z', c)] = len(idx)
n = len(idx); E = []
for c in range(N):
    for g in ((c - 1) % N, c):
        E.append((idx[('X', c)], idx[('Z', g)], w)); E.append((idx[('Z', g)], idx[('Y', c)], w))
Lap = np.zeros((n, n))
for i, j, _ in E: Lap[i, i] += 1; Lap[j, j] += 1; Lap[i, j] -= 1; Lap[j, i] -= 1
def Hmat(b):
    H = np.zeros((n, n))
    for i, j, ww in E:
        g = 4 * ww * (b[i] - b[j]) ** 3; H[i, i] += g; H[j, j] += g; H[i, j] -= g; H[j, i] -= g
    return H
bs = np.zeros(n)
for c in range(N): bs[idx[('X', c)]] = s; bs[idx[('Y', c)]] = -s
H1 = Hmat(bs)
ok = np.allclose(H1, -2 * Lap)
mu = np.sort(np.linalg.eigvalsh(2 * Lap))
th = 2 * np.pi * np.arange(N) / N
pred = np.sort(np.concatenate([np.full(N, 4.0), 6 + 2 * np.sqrt(1 + 8 * np.cos(th / 2) ** 2), 6 - 2 * np.sqrt(1 + 8 * np.cos(th / 2) ** 2)]))
ok &= np.allclose(mu, pred, atol=1e-9)
check('F1 H = -2L at the static background; spectrum of 2L = ChatGPT bands (N = 12)', ok, 'mu range %.3f..%.3f' % (mu.min(), mu.max()))
ok = True
for m in mu:
    lam = np.roots([1, -(1 - m), -1]); ok &= np.all(np.abs(lam.imag) < 1e-12) and abs(np.prod(lam) + 1) < 1e-9
check('F2 static modes: real roots of product -1 (no oscillation)', ok)
def step(a, b):
    h = np.zeros(n)
    for i, j, ww in E:
        f = ww * (b[i] - b[j]) ** 4; h[i] += f; h[j] -= f
    return b.copy(), a + b + h
a0 = np.zeros(n); b0 = bs.copy()
a1, b1 = step(a0, b0)   # background: b goes (s,-s) -> 0 -> (s,-s)
a2, b2 = step(a1, b1)
ok_bg = np.allclose(b1, 0) and np.allclose(a1, bs) and np.allclose(b2, bs) and np.allclose(a2, 0)
def J(b):
    return np.block([[np.zeros((n, n)), np.eye(n)], [np.eye(n), np.eye(n) + Hmat(b)]])
Mono = J(b1) @ J(b0)
fl = np.linalg.eigvals(Mono)
pred_fl = []
for m in mu:
    pred_fl += list(np.linalg.eigvals(np.array([[1, 1], [1 - m, 2 - m]])))
match = all(np.min(np.abs(np.array(pred_fl) - f)) < 1e-6 for f in fl)
ell = [m for m in mu if 1 < m < 5]
oscill = sum(1 for f in fl if abs(abs(f) - 1) < 1e-9 and abs(f.imag) > 1e-9)
check('F3 period-two background (pair vacuum in every cell) exists; elliptic Floquet modes exactly for 1 < mu < 5', ok_bg and oscill == 2 * len(ell) and len(ell) > 0,
      '%d of %d modes elliptic (flat band mu = 4 has trace -1)' % (len(ell), len(mu)))
check('F4 predicted two-step monodromy [[1, 1], [1 - mu, 2 - mu]] matches the full Floquet spectrum', match)
# F5: escape times (deviation > 0.1) from a flat-band seed and from a generic seed, both of size 1e-6
evals, evecs = np.linalg.eigh(2 * Lap)
k = int(np.argmin(np.abs(evals - 4.0))); v = evecs[:, k]
def escape(seed):
    a, b = a0.copy(), b0 + 1e-6 * seed
    for t in range(2000):
        a, b = step(a, b); ref_b = bs if t % 2 == 1 else np.zeros(n)
        if np.max(np.abs(b - ref_b)) > 1e-1: return t
    return None
Tf = escape(v); Tg = escape(np.random.default_rng(888).normal(size=n))
rate = max(abs(f) for f in fl)
check('F5 nonlinear: the background is linearly unstable (largest two-step multiplier modulus > 1); a flat-band seed lasts longer than a generic one', rate > 1 and Tf is not None and Tg is not None and Tf > Tg,
      'largest multiplier %.4f; escape at step %s (flat-band seed) and %s (generic seed)' % (rate, Tf, Tg))
print('ALL PASS' if all(res) else 'SOME FAIL')
