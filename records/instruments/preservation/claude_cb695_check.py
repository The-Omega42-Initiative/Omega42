#!/usr/bin/env python3
"""CB-695 (Claude): do walkers of unequal mass fall alike in a weak field? Correction to CB-686 section 3.
Matter equation in a weak static field h_00(x): K(w, k) + g h_00 (V_0)^2 = 0, with K = 2 cos w - 2 cos(theta) A(k) and V_0 = z_0 dK/dz_0.
A slow packet obeys dx/dt = dw/dk, dk/dt = -dw/dx, so its acceleration at rest is -(d2w/dk2)(dw/dh) grad h."""
import numpy as np


def A(k):                                                          # half the trace of the moving part of the four-channel walk
    s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]; P = np.eye(2)
    for ax in (2, 1, 0): P = (np.cos(k[ax])*np.eye(2) - 1j*np.sin(k[ax])*s[ax])@P
    return (np.trace(P)/2).real


def omega(k, th, gh):
    """Positive root of 2 cos w - 2 cos(th) A - 4 g h sin^2 w = 0 near the free one, by Newton's method."""
    w = np.arccos(np.cos(th)*A(k))
    for _ in range(50): w -= (2*np.cos(w) - 2*np.cos(th)*A(k) - 4*gh*np.sin(w)**2)/(-2*np.sin(w) - 8*gh*np.sin(w)*np.cos(w))
    return w


if __name__ == "__main__":
    O = np.zeros(3); print("mixing | weight -dw/d(gh) | 2 sin(th) | inertia 1/(d2w/dk2) | tan(th) | acceleration / grad(gh) | relative to the light limit | cos(th)")
    for th in (.01, .03, .1, .3, .6, .9, 1.2):
        e = 1e-6; W = -(omega(O, th, e) - omega(O, th, -e))/(2*e); acc = []
        for ax in range(3):
            d = np.zeros(3); d[ax] = 1e-3*min(1, th*3); acc.append((omega(d, th, 0) - 2*omega(O, th, 0) + omega(-d, th, 0))/d[ax]**2)
        assert np.ptp(acc) < 1e-3*abs(acc[0]); a = W*acc[0]
        print(f"{th:5.2f} | {W:.5f} | {2*np.sin(th):.5f} | {1/acc[0]:.5f} | {np.tan(th):.5f} | {a:.5f} | {a/2:.5f} | {np.cos(th):.5f}"); assert abs(a/2 - np.cos(th)) < 1e-3
