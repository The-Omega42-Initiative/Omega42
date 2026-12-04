#!/usr/bin/env python3
"""Independent check of the numbers in ChatGPT's ΩTP-I navigation (CB-105 SR-CAS). Standard library only."""
import math
hbar, c, G, kB, M = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23, 2.0e30
tPl = math.sqrt(hbar * G / c ** 5)
kappa = c ** 3 / (4 * G * M); w0 = kappa / (2 * math.pi); phi = (1 + 5 ** .5) / 2
R = []
def rec(label, got, want, tol):
    ok = abs(got - want) <= tol * abs(want); R.append(ok)
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}: {got:.6g} (stated {want:.6g})")
rec('delta t = ln phi / kappa', math.log(phi) / kappa, 9.53e-6, 0.005)
for n, want in ((24, 8.32e8), (48, 8.62e13), (96, 9.25e23), (144, 9.91e33), (188, 1.56e43), (189, 2.53e43)):
    rec(f'omega_{n} = omega_0 phi^{n}', w0 * phi ** n, want, 0.01)
rec('Penrose step 2 ln phi / kappa', 2 * math.log(phi) / kappa, 19.1e-6, 0.005)
rec('|omega|max = pi / t_Pl', math.pi / tPl, 5.83e43, 0.005)
rec('omega_min = 2 pi / (24 t_Pl)', 2 * math.pi / (24 * tPl), 4.86e42, 0.005)
rec('ratio omega_min / omega_H', 2 * math.pi / (24 * tPl) / w0, 6.04e38, 0.01)
k = next(k for k in range(1, 200) if 2 * math.pi / (8 * 3 ** (k - 1) * tPl) <= w0)
rec('first depth k with omega_min,k <= omega_H', k, 84, 0)
rec('|W_84| = 9^84', 9.0 ** 84, 1.43e80, 0.01)
q = math.exp(-1)
nbar = q / (1 - q); n8 = q / (1 - q) - 9 * q ** 9 / (1 - q ** 9)
rec('n_bar_infinity = 1/(e-1)', nbar, 0.581977, 1e-6)
rec('n_bar_8', n8, 0.580866, 1e-6)
rec('relative difference', (nbar - n8) / nbar, 0.001909, 0.01)
tv = 0.5 * (sum(abs((1 - q) / (1 - q ** 9) * q ** n - (1 - q) * q ** n) for n in range(9)) + sum((1 - q) * q ** n for n in range(9, 400)))
rec('trace distance = q^(N+1) = e^-9', tv, 1.234098e-4, 1e-6)
S = (1 + nbar) * math.log(1 + nbar) - nbar * math.log(nbar)
rec('S(R) nats', S, 1.04065, 1e-5); rec('S(R) bits', S / math.log(2), 1.5013, 1e-4)
rec('Omega_max = c / l_Pl with a = 2 l_Pl', c / math.sqrt(hbar * G / c ** 3), 1.85e43, 0.005)
rec('epsilon = kappa / Omega_max', kappa / (c / math.sqrt(hbar * G / c ** 3)), 2.73e-39, 0.005)
A2 = [[1, 1], [1, 2]]
print(f"  [NOTE] A^2 = {A2}; ChatGPT wrote P = A^2 = [[2,1],[1,1]] -- in the fixed convention P = J A^2 J (same eigenvalues)")
print(f"\nRESULT: {sum(R)} of {len(R)} PASS")
