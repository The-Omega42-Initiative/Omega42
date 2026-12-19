#!/usr/bin/env python3
"""CB-759 addendum: ChatGPT's composite source versus inertia (2026-12-19_chatgpt_composite_source_inertia.md), checked
independently, and extended to every coupling to the kinetic and interaction terms. The AK dimer (CB-755, dispersion
draft): E(g) = 4 - x, x = sqrt(10 + sqrt(36 + g^4)); effective mass m* = x / [2 (1 + 12/s)], s = sqrt(144 + 4 g^4).
Extension: H = tau K + g V is jointly homogeneous of degree 1, so E(g, tau) = tau E(g / tau). A field coupled along the
direction (a, b) in (tau, g) has source Q = -(a d/dtau + b d/dg) E = a (g E' - E) - b E'  (at tau = 1).
Run: python3 claude_cb759_source_inertia.py"""
import sys
import numpy as np
res = []
def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))
E = lambda g: 4 - np.sqrt(10 + np.sqrt(36 + g ** 4))
def dE(g, h=1e-6): return (E(g + h) - E(g - h)) / (2 * h)
def m_star(g):
    s = np.sqrt(144 + 4 * g ** 4); x = np.sqrt(10 + np.sqrt(36 + g ** 4)); return x / (2 * (1 + 12 / s))
def Q_closed(g):
    x = np.sqrt(10 + np.sqrt(36 + g ** 4)); return g ** 3 / (x * np.sqrt(36 + g ** 4))
G = np.array([.25, .5, 1, 2, 4, 8, 16, 32])
check('Q = -E\'(g) = g^3 / (x sqrt(36 + g^4)) (central differences, eight g)', np.all(np.abs(Q_closed(G) + dE(G)) < 1e-6))
check('ChatGPT\'s form 2 g^3 / (x s) is the same', np.allclose(Q_closed(G), 2 * G ** 3 / (np.sqrt(10 + np.sqrt(36 + G ** 4)) * np.sqrt(144 + 4 * G ** 4))))
check('weak coupling: Q ~ g^3/24 and m* -> 1', abs(Q_closed(1e-2) / (1e-6 / 24) - 1) < 1e-3 and abs(m_star(1e-3) - 1) < 1e-6)
check('strong coupling: Q -> 1 and m* ~ g/2', abs(Q_closed(1e4) - 1) < 1e-3 and abs(m_star(1e4) / 5e3 - 1) < 1e-3)
# homogeneity: E(g, tau) = tau E(g / tau), checked on the exact two-body formula with the kinetic scale made explicit
Et = lambda g, t: 4 * t - np.sqrt(10 * t ** 2 + np.sqrt(36 * t ** 4 + g ** 4))
check('E(g, tau) = tau E(g / tau) (the AK formula with the kinetic scale explicit)', all(abs(Et(g, t) - t * E(g / t)) < 1e-12 for g in G for t in (.5, 1, 3)))
gg = np.logspace(-2, 4, 400)
ok = True; worst = []
for a, b in ((1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (-1, 3)):
    Q = a * (gg * dE(gg) - E(gg)) - b * dE(gg)
    r = Q / m_star(gg)
    ends_zero = abs(r[0]) < 1e-2 * np.max(np.abs(r)) and abs(r[-1]) < 1e-2 * np.max(np.abs(r))
    ok &= ends_zero and np.max(np.abs(r)) > 0
    worst.append('(%d,%d) max|Q/m*| %.3f, ends %.1e %.1e' % (a, b, np.max(np.abs(r)), abs(r[0]), abs(r[-1])))
check('no coupling along any (tau, g) direction makes the source proportional to the inertia: Q/m* -> 0 at both ends and is nonzero between',
      ok, '; '.join(worst))
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
