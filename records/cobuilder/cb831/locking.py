#!/usr/bin/env python3
"""CB-831 TC6: the defining test of a discrete time crystal for the native-law Floquet chain of P0111 section 5:
does the subharmonic frequency stay at exactly 1/8 when the drive is wrong (frequency locking), and how does the life of the
period-8 response grow with the number of sites n? Free chains are the control."""
import numpy as np, itertools, math, sys, time
sys.path.insert(0, '../cb830')
pts = [(a, b) for a in range(3) for b in range(3)]; idx = {p: i for i, p in enumerate(pts)}
P = np.zeros((9, 9))
for (a, b) in pts: P[idx[(b, (a + b) % 3)], idx[(a, b)]] = 1
cyc = [idx[(1, 0)]]
while len(cyc) < 8: cyc.append(int(np.argmax(P[:, cyc[-1]])))
H_A = np.zeros((9, 9), complex)
for k in range(-3, 5):
    v = np.zeros(9, complex)
    for j, c in enumerate(cyc): v[c] = np.exp(2j * np.pi * j * k / 8) / math.sqrt(8)
    H_A += (2 * np.pi * k / 8) * np.outer(v, v.conj())
def expm_h(H, s):
    e, v = np.linalg.eigh(H); return (v * np.exp(-1j * s * e)) @ v.conj().T
assert np.allclose(expm_h(H_A, 1), P)
s0 = idx[(1, 0)]
def signal(n, err, Jon, seed, T):
    rng = np.random.default_rng(seed); D = 9 ** n; Pe = expm_h(H_A, 1 - err)
    st = np.array(list(itertools.product(range(9), repeat=n)))
    E = np.zeros(D)
    for i in range(n - 1): E += (rng.uniform(0, 2 * np.pi, (9, 9)) * Jon)[st[:, i], st[:, i + 1]]
    for i in range(n): E += rng.uniform(0, 2 * np.pi, 9)[st[:, i]]
    masks = [st[:, i] == s0 for i in range(n)]
    phd = np.exp(-1j * E); psi = np.zeros(D, complex); psi[np.ravel_multi_index([s0] * n, [9] * n)] = 1; r = []
    for t in range(T):
        pr = np.abs(psi) ** 2; r.append(np.mean([pr[m].sum() for m in masks]))
        x = psi.reshape([9] * n)
        for i in range(n): x = np.moveaxis(np.tensordot(Pe, x, axes=([1], [i])), 0, i)
        psi = phd * x.reshape(D)
    return np.array(r)
def peak(r):
    T = len(r); f = np.fft.rfftfreq(T); S = np.abs(np.fft.rfft(r - r.mean()))
    band = (f > 0.08) & (f < 0.17); i = np.argmax(np.where(band, S, 0)); return f[i]
def lifetime(r, win=64):
    tt = np.arange(len(r)); c = []
    for a in range(0, len(r) - win + 1, win // 2):
        seg = r[a:a + win]; ts = tt[a:a + win]; c.append((a, seg[ts % 8 == 0].mean() - seg[ts % 8 != 0].mean()))
    for a, v in c:
        if v < 0.5: return a
    return len(r)
T = 1024; out = {}; ok = True
# 1) frequency locking at n = 4: peak frequency versus drive error
lock = []
for err in (0.01, 0.02, 0.03):
    fi = np.mean([peak(signal(4, err, 1, s, T)) for s in range(4)]); ff = peak(signal(4, err, 0, 0, T))
    lock.append((err, fi, ff, (1 - err) / 8))
print('frequency locking (err, interacting peak, free peak, (1-err)/8):', [(e, round(a, 5), round(b, 5), round(c, 5)) for e, a, b, c in lock])
ok &= all(abs(a - 0.125) < 1 / T + 1e-12 for e, a, b, c in lock) and all(abs(b - c) < 1.5 / T for e, a, b, c in lock)
# 2) life of the period-8 response at err = 0.05 versus n (window contrast falls below 0.5)
life = {}
for n in (2, 3, 4, 5, 6):
    t0 = time.time(); ns = 8 if n <= 4 else (4 if n == 5 else 2); TT = T if n <= 5 else 512
    life[n] = (int(np.median([lifetime(signal(n, 0.05, 1, 100 + s, TT)) for s in range(ns)])), lifetime(signal(n, 0.05, 0, 7, TT)), TT)
    print('n', n, 'median life interacting, free, run length:', life[n], '%.0fs' % (time.time() - t0), flush=True)
print('PASS (locking)' if ok else 'FAIL (locking)'); sys.exit(0 if ok else 1)
