#!/usr/bin/env python3
"""CB-830: time crystals and the Omega42 structures. numpy + stdlib.
TC1 the bare two-qutrit Omega42 clock is exact but fragile (not a time crystal).
TC2 a many-body Z3 (period-tripling) Floquet clock chain: interactions + disorder make the 3T response robust to drive error.
TC3 3-adic rigidity: periods of the coupled worlds T_e depend only on e mod 3 (census mod 9), and period tripling between depths
    holds for exactly the lifts M of A with v3(M^8 - I) = 1.
TC4 interaction-created subharmonics: the factor 5 appears only with unit coupling."""
import numpy as np, itertools, sys, math
from collections import Counter
rng = np.random.default_rng(42)
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
# ---------------- TC1: fragility of the bare clock
w9 = np.exp(2j * np.pi / 9)
U = np.array([[w9 ** ((q*q - q*p + 5*p*p) % 9) / 3 for p in range(9)] for q in range(9)])
def purity(psi):
    m = psi.reshape(3, 3); r = m @ m.conj().T; return float(np.real(np.trace(r @ r)))
H = rng.normal(size=(9, 9)) + 1j * rng.normal(size=(9, 9)); H = (H + H.conj().T) / 2; H /= np.linalg.norm(H, 2)
def expm_h(Hm, s):
    e, v = np.linalg.eigh(Hm); return (v * np.exp(-1j * s * e)) @ v.conj().T
rows = []
for eps in (0.0, 0.01, 0.05, 0.1):
    Ue = U @ expm_h(H, eps); psi = np.zeros(9, complex); psi[0] = 1
    dev = []
    for t in range(1, 1201):
        psi = Ue @ psi; dev.append(abs(purity(psi) - (1 if t % 2 == 0 else 1/3)))
    rows.append((eps, max(dev[:12]), max(dev[-120:])))
check('TC1 bare two-qutrit clock: exact at eps = 0, but a generic perturbation of size eps destroys the purity rhythm (deviation of order 1 within 1200 steps for eps >= 0.05)',
      rows[0][2] < 1e-9 and rows[2][2] > 0.2 and rows[3][2] > 0.2, [(e, round(a, 4), round(b, 3)) for e, a, b in rows])
# ---------------- TC2: many-body Z3 Floquet clock chain (period tripling), L = 4..8 qutrits
# Floquet step: imperfect clock shift exp(-i (2 pi/3)(1 - err) G) on every site (G = clock number in the X eigenbasis; err = 0 is q -> q+1),
# then diagonal evolution with disordered chiral Potts bonds J_i cos(2 pi (q_i - q_{i+1})/3 + 0.5), J_i in [pi/2, 3pi/2], and random fields.
w3 = np.exp(2j * np.pi / 3)
Fq = np.array([[w3 ** (j * k) for k in range(3)] for j in range(3)]) / math.sqrt(3)
G = Fq @ np.diag([0, 1, 2]) @ Fq.conj().T
rng2 = np.random.default_rng(7)
def tc2_run(L, err, Jon, nsamp=10, T=400):
    st = np.array(list(itertools.product(range(3), repeat=L))); D = 3 ** L
    R1 = expm_h(G, 2 * np.pi * (1 - err) / 3)
    Zop = np.mean([w3 ** st[:, i] for i in range(L)], axis=0); amp = []
    for s in range(nsamp):
        J = rng2.uniform(np.pi / 2, 3 * np.pi / 2, L - 1) * Jon; E = np.zeros(D)
        for i in range(L - 1): E -= J[i] * np.cos(2 * np.pi * (st[:, i] - st[:, i + 1]) / 3 + 0.5)
        for i in range(L): E -= rng2.uniform(0, 2 * np.pi) * np.cos(2 * np.pi * st[:, i] / 3 + rng2.uniform(0, 2 * np.pi))
        ph = np.exp(-1j * E); psi = np.zeros(D, complex); psi[0] = 1; sig = []
        for t in range(T):
            sig.append(np.vdot(psi, Zop * psi)); x = psi.reshape([3] * L)
            for i in range(L): x = np.moveaxis(np.tensordot(R1, x, axes=([1], [i])), 0, i)
            psi = ph * x.reshape(D)
        sig = np.array(sig); tt = np.arange(T)[T // 2:]; s_ = sig[T // 2:]
        amp.append(max(abs(np.mean(s_ * np.exp(-2j * np.pi * tt / 3))), abs(np.mean(s_ * np.exp(2j * np.pi * tt / 3)))))
    return round(float(np.mean(amp)), 3)
tab = {L: (tc2_run(L, 0.0, 1, nsamp=2), tc2_run(L, 0.05, 1), tc2_run(L, 0.10, 1), tc2_run(L, 0.05, 0, nsamp=3), tc2_run(L, 0.10, 0, nsamp=3)) for L in range(4, 9)}
ok2 = all(v[0] > 0.999 and v[1] > 0.7 and v[1] > 5 * v[3] and v[2] > 4 * v[4] for v in tab.values())
check('TC2 Z3 Floquet clock chain, L = 4..8: period-3 amplitude (err 0, int 0.05, int 0.10, free 0.05, free 0.10); interactions lock the 3T response that the free chain loses (locking, not a phase diagram)', ok2, tab)
# ---------------- TC3: 3-adic rigidity
def T_e(x, e, m):
    a, b, c, d = x; h = e * b * d; return (b, (a + b + h) % m, d, (c + d + h) % m)
def census(e, m):
    seen, cen = set(), Counter()
    for s in itertools.product(range(m), repeat=4):
        if s in seen: continue
        x, n = s, 0
        while x not in seen: seen.add(x); x = T_e(x, e, m); n += 1
        cen[n] += 1
    return dict(sorted(cen.items()))
C = {e: census(e, 9) for e in range(9)}
cls = all(C[e] == C[e % 3] for e in range(9))
check('TC3a census of T_e mod 9 depends only on e mod 3 (three classes: e = 0, unit 1, unit 2)', cls, {e: C[e] for e in range(3)})
# lifts of A mod 3 to mod 9 and mod 27: period triples exactly when v3(M^8 - I) = 1
def mat_order(M, m):
    P = np.eye(2, dtype=np.int64); 
    for n in range(1, 10 ** 4):
        P = (P @ M) % m
        if (P == np.eye(2, dtype=np.int64)).all(): return n
A = np.array([[0, 1], [1, 1]], dtype=np.int64)
lifts = [A + 3 * np.array(B, dtype=np.int64).reshape(2, 2) for B in itertools.product(range(3), repeat=4)]
def v3mat(M):
    N = (np.linalg.matrix_power(M, 8) - np.eye(2, dtype=np.int64)); g = 0
    for x in N.flatten():
        g = math.gcd(g, int(x))
    r = 0
    while g and g % 3 == 0: g //= 3; r += 1
    return r if g else 99
tri = [(mat_order(M, 9) == 24, mat_order(M, 27) == 72, v3mat(M) == 1) for M in lifts]
nfull = sum(1 for a, b, c in tri if a and b); agree = all((a and b) == c for a, b, c in tri)
check('TC3b of the 81 lifts M = A + 3B (det may vary), period tripling 8 -> 24 -> 72 holds exactly for those with v3(M^8 - I) = 1', agree, '%d of 81 lifts triple' % nfull)
# ---------------- TC4: subharmonic factor 5 only with interaction
has5 = {e: any(n % 5 == 0 for n in C[e]) for e in range(3)}
check('TC4 periods divisible by 5 occur mod 9 only for unit coupling (interaction-created subharmonic)', has5 == {0: False, 1: True, 2: True}, has5)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
