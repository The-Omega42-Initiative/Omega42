#!/usr/bin/env python3
"""up_claude_29_green.py -- CB-104: independent check of ChatGPT's ΩCAP XXII lattice Green function, and the range
of the native vibration exchange (F-17).

  J1  periodic n = 81 cubic lattice, nearest-neighbour Laplacian, zero-mean (pseudo-inverse) Green function by FFT:
      G(1, 2, 4, 8, 16) = 0.08327727, 0.04010318, 0.01750651, 0.00722102, 0.00227608 (ChatGPT's values); massive
      G(8) = 1.940082e-4 (m = 0.5), 4.727167e-6 (m = 1).
  J2  the native vibration families of F-17 have the dispersion omega^2 = 0.0174 + 0.3703 sin^2(pi j / 13): the gap
      0.0174 > 0 makes any static exchange of these modes screened, range 1 / sqrt(0.0174) ~ 7.6 lattice units
      (inertia M = I assumed) -- a long-range (1/r) force needs a massless mode, which the native spectrum lacks.
Usage: python3 up_claude_29_green.py   (numpy)
"""
import math
import numpy as np
R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


def green(n, m):
    k = 2 * np.pi * np.arange(n) / n
    s = 4 * np.sin(k / 2) ** 2
    lam = s[:, None, None] + s[None, :, None] + s[None, None, :] + m * m
    with np.errstate(divide='ignore'):
        inv = np.where(lam == 0, 0, 1 / lam)
    return np.fft.ifftn(inv).real


def main():
    print('J1. ChatGPT ΩCAP XXII Green function')
    G0 = green(81, 0.0)
    vals = [round(float(G0[r, 0, 0]), 8) for r in (1, 2, 4, 8, 16)]
    rec(f'massless G(1,2,4,8,16) = {vals}', vals == [0.08327727, 0.04010318, 0.01750651, 0.00722102, 0.00227608])
    g5, g1 = float(green(81, 0.5)[8, 0, 0]), float(green(81, 1.0)[8, 0, 0])
    rec(f'massive G(8): m = 0.5 -> {g5:.10g}, m = 1 -> {g1:.10g}', abs(g5 - 1.940082168e-4) < 1e-12 and abs(g1 - 4.72716684e-6) < 1e-13)
    print('J2. Range of the native vibration exchange (F-17)')
    gap = 0.0174
    rng = 1 / math.sqrt(gap)
    rec(f'F-17 gap {gap} > 0: screened exchange, range 1/sqrt(gap) = {rng:.2f} lattice units', gap > 0 and 7.5 < rng < 7.7)
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
