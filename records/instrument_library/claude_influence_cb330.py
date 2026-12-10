#!/usr/bin/env python3
"""CB-330 (Claude, 10 December 2026): independent examination and extension of CB-327 and CB-328.

Standard library plus numpy. Exact integer arithmetic except where a unitary is checked numerically.

  A  CB-327 re-implemented. The one-step uncertainty of the shallow observer is exactly h(1/8) = 0.543564 bits for
     every n (the exchange fires only on 0;111 or 1;000), and the exact history length that removes all uncertainty
     is computed for n = 3..15 (CB-327 stopped at 24 observations for n = 9).
  B  CB-328: its conserved quantity never involves the register p, so the influence acts on a free degree of
     freedom. General bound: a persistent excitation of cost eps can move the shallow state only within a level set
     of the shallow cost. For any cost that is a function of the norm N (as e(x) is), the level sets on the units
     are exactly the orbits of the norm-one rotations, of size L_k = 4*3^(k-1).
  C  The response p -> p + 2 is native: it is multiplication by -1 = phi^(L_k/2), the unique involution of the
     norm-one group at every depth. It keeps N and e, and it is visible at depth 1.
  D  Quantum lift: the controlled shift is diagonal in (b, Fourier mode of p) with phases (-1)^(m b). A register in
     an odd Fourier mode turns a deep superposition |0> + |1> into the orthogonal |0> - |1>: the cheap excitation
     is changed as fully as the register (phase kickback). Influence is reciprocal.

    python3 claude_influence_cb330.py
"""
import itertools, json, math, sys
import numpy as np

checks = 0
def ck(c, msg):
    global checks
    if not c:
        print('FAIL:', msg); sys.exit(1)
    checks += 1

# ---------------------------------------------------------------- A: CB-327, exact history lengths
h = lambda p: 0.0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
A = {}
for n in range(3, 16, 3):
    N = 2**(n + 1)
    s = np.arange(N, dtype=np.int64)
    c = s & 1; deep = s >> 1
    mask = 7                                                     # deep slots 0, 1, 2 (bits 1..3 of the state)
    v = deep & mask
    fire = ((c == 0) & (v == mask)) | ((c == 1) & (v == 0))
    g = np.where(fire, s ^ ((mask << 1) | 1), s)
    gd = g >> 1
    rot = ((gd << 1) & ((1 << n) - 1)) | ((gd >> (n - 1)) & 1)  # cyclic shift of the deep ring
    F = (g & 1) | (rot << 1)
    ck(len(np.unique(F)) == N, 'A the map is a permutation')
    E = 3 * (s & 1) + np.array([bin(int(x)).count('1') for x in deep])
    ck(np.all(E[F] == E), 'A E = 3c + sum b conserved')
    # one-step uncertainty
    obs, nxt = s & 1, F & 1
    H1 = 0.0
    for o in (0, 1):
        sel = obs == o; p = (nxt[sel] == 1).mean(); H1 += sel.mean() * h(p)
    ck(abs(H1 - h(1 / 8)) < 1e-12, 'A one-step uncertainty is exactly h(1/8)')
    # history refinement until the next observation is determined
    label = (s & 1).copy(); cur = F.copy(); L = 1; Hs = []
    while True:
        nx = cur & 1
        Hl = 0.0
        key = label * 2 + nx
        for lab in np.unique(label):
            sel = label == lab; p = nx[sel].mean(); Hl += sel.mean() * h(float(p))
        Hs.append(Hl)
        if Hl == 0.0: break
        label = np.unique(key, return_inverse=True)[1].astype(np.int64); cur = F[cur]; L += 1
        ck(L <= N, 'A bounded by the number of states')
    A[n] = {'states': N, 'H_one_observation': H1, 'H_two_observations': Hs[1] if len(Hs) > 1 else 0.0,
            'observations_for_exact_prediction': L}
ck(A[3]['observations_for_exact_prediction'] == 2 and A[6]['observations_for_exact_prediction'] == 11, 'A agrees with CB-327 for n = 3, 6')
ck(abs(A[6]['H_two_observations'] - 0.449828) < 1e-5, 'A agrees with CB-327 two-observation entropy')

# ---------------------------------------------------------------- B, C: level sets of norm costs and the native sign flip
def mul(x, y, m): return ((x[0]*y[0] + x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % m)
B = {}
for k in range(1, 5):
    m = 3**k; Lk = 4 * 3**(k - 1)
    N_ = lambda x: (x[0]*x[0] + x[0]*x[1] - x[1]*x[1]) % m
    units = [(a, b) for a in range(m) for b in range(m) if N_((a, b)) % 3]
    rots = [(1, 0)]; r = mul((0, 1), (0, 1), m)
    while len(rots) < Lk: rots.append(mul(rots[-1], r, m))
    classes = {}
    for x in units: classes.setdefault(N_(x), set()).add(x)
    ck(all(len(cl) == Lk for cl in classes.values()), 'B every norm class of units has exactly L_k elements')
    ck(all({mul(u, x, m) for u in rots} == classes[N_(x)] for x in units[:50]), 'B norm classes are the rotation orbits')
    minus1 = rots[Lk // 2]
    ck(minus1 == ((m - 1) % m, 0), 'C phi^(L_k/2) = -1')
    ck(sum(1 for u in rots if mul(u, u, m) == (1, 0)) == 2, 'C -1 is the unique involution of the norm-one group')
    neg = lambda x: ((-x[0]) % m, (-x[1]) % m)
    ck(all(N_(neg(x)) == N_(x) for x in units), 'C -x keeps the norm, hence e(x) and every norm cost')
    ck(all((neg(x)[0] % 3, neg(x)[1] % 3) != (x[0] % 3, x[1] % 3) for x in units), 'C the sign flip is visible at depth 1')
    B[k] = {'L_k': Lk, 'unit_norm_classes': len(classes), 'class_size': Lk}

# ---------------------------------------------------------------- D: the quantum lift of the controlled shift
X = np.roll(np.eye(4), 1, axis=0)                       # p -> p + 1
U = np.kron(np.diag([1, 0]), np.eye(4)) + np.kron(np.diag([0, 1]), X @ X)
ck(np.allclose(U.conj().T @ U, np.eye(8)), 'D unitary')
Fo = np.array([[np.exp(2j * np.pi * a * b / 4) for b in range(4)] for a in range(4)]) / 2
for b in (0, 1):
    for mm in range(4):
        v = np.kron(np.eye(2)[b], Fo[:, mm])
        ck(np.allclose(U @ v, (-1)**(mm * b) * v), 'D diagonal with phase (-1)^(m b)')
plus = np.array([1, 1]) / math.sqrt(2)
out = U @ np.kron(plus, Fo[:, 1])
deep_after = np.array([np.vdot(np.kron(np.eye(2)[b], Fo[:, 1]), out) for b in (0, 1)])
ck(abs(np.vdot(deep_after, plus)) < 1e-12 and np.allclose(abs(deep_after), 1 / math.sqrt(2)), 'D the deep excitation is turned into the orthogonal state')
out2 = U @ np.kron(plus, np.eye(4)[0])                  # register in a definite value
rho = out2.reshape(2, 4) @ out2.reshape(2, 4).conj().T
ck(abs(rho[0, 1]) < 1e-12, 'D with a definite register the deep coherence is fully transferred (entangled)')

print(json.dumps({'checks': checks, 'A_cb327_memory': A, 'B_norm_level_sets': B,
                  'D_kickback': 'odd Fourier mode of p maps |0>+|1> of the deep bit to |0>-|1>'}, indent=1))
print('CB-330 PASS (%d checks)' % checks)
