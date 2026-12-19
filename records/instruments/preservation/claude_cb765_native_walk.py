#!/usr/bin/env python3
"""CB-765 addendum: the native walk. The law T(a,b) = (b, a+b) mod 9 permutes the 81 states, so it is a unitary step;
on the canonical cycle it is the shift by one position. (1) Its eigenphases on the cycle are exactly 2 pi k / 24: an
exactly linear, massless, one-directional dispersion (one position per tick, a strict cone). (2) Pairing the forward
step N with the return step R = N^-1 through a coin of angle theta gives the Dirac walk on the 24 positions, with
cos w = cos(theta) cos(2 pi k / 24) exactly. Run: python3 claude_cb765_native_walk.py   (NumPy)"""
import sys
import numpy as np
res = []
def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))
states = [(a, b) for a in range(9) for b in range(9)]; idx = {s: i for i, s in enumerate(states)}
U = np.zeros((81, 81))
for s in states:
    U[idx[(s[1], (s[0] + s[1]) % 9)], idx[s]] = 1
check('T is a permutation of the 81 states, hence unitary', np.allclose(U.T @ U, np.eye(81)))
cyc = [(2, 5)]
while True:
    n_ = (cyc[-1][1], (cyc[-1][0] + cyc[-1][1]) % 9)
    if n_ == cyc[0]: break
    cyc.append(n_)
Pc = np.zeros((81, 24))
for k, s in enumerate(cyc): Pc[idx[s], k] = 1
Uc = Pc.T @ U @ Pc
check('on the canonical cycle T is the shift by one position', np.allclose(Uc, np.roll(np.eye(24), 1, axis=0)))
ph = np.sort(np.mod(np.angle(np.linalg.eigvals(Uc)), 2 * np.pi))
check('its eigenphases are exactly 2 pi k / 24, k = 0..23: a linear, massless, one-directional dispersion', np.allclose(ph, 2 * np.pi * np.arange(24) / 24))
# the Dirac walk on the 24 positions: right-movers step by N, left-movers by R, after a coin of angle theta
for th in (0.2, 0.7):
    C = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    S = np.zeros((48, 48))
    for x in range(24):
        S[2 * ((x + 1) % 24), 2 * x] = 1            # right-mover: N
        S[2 * ((x - 1) % 24) + 1, 2 * x + 1] = 1    # left-mover: R
    W = S @ np.kron(np.eye(24), C)
    w = np.angle(np.linalg.eigvals(W))
    pred = np.array([np.arccos(np.cos(th) * np.cos(2 * np.pi * k / 24)) * s_ for k in range(24) for s_ in (1, -1)])
    check('theta = %.1f: the walk built from N and R has cos w = cos(theta) cos(2 pi k / 24) exactly (48 eigenphases)' % th,
          np.allclose(np.sort(w), np.sort(pred), atol=1e-10))
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
