#!/usr/bin/env python3
"""transplanckian_values.py -- actual values for the Trans-Planckian navigation (CB-105). Standard library only.
Constants: CODATA 2018 exact/recommended values; M = 2e30 kg as in the question."""
import math
hbar = 1.054571817e-34; c = 2.99792458e8; G = 6.67430e-11; kB = 1.380649e-23
M = 2.0e30
TH = hbar * c ** 3 / (8 * math.pi * G * M * kB)
w0 = kB * TH / hbar
kappa = c ** 3 / (4 * G * M)
wPl = math.sqrt(c ** 5 / (hbar * G))
R = wPl / w0
dt = math.log(R) / kappa
rs = 2 * G * M / c ** 2
S_over_k = 4 * math.pi * G * M ** 2 / (hbar * c)
t_ev = 5120 * math.pi * G ** 2 * M ** 3 / (hbar * c ** 4)
phi = (1 + 5 ** 0.5) / 2
print(f"T_H        = {TH:.4e} K")
print(f"omega_0    = {w0:.4e} rad/s   (k_B T_H / hbar = kappa / 2pi: {kappa / (2 * math.pi):.4e})")
print(f"kappa      = {kappa:.4e} 1/s")
print(f"omega_Pl   = {wPl:.4e} rad/s")
print(f"R = omega_Pl / omega_0 = {R:.4e};  ln R = {math.log(R):.3f} e-folds")
print(f"Delta t    = ln R / kappa = {dt:.4e} s")
print(f"r_s        = {rs:.4e} m;  kappa / omega_Pl = {kappa / wPl:.4e}")
print(f"S_BH / k_B = {S_over_k:.4e};  in ternary digits S/ln3 = {S_over_k / math.log(3):.4e}")
print(f"t_evap     = {t_ev:.4e} s = {t_ev / 3.15576e7:.4e} yr (standard estimate 5120 pi G^2 M^3 / (hbar c^4), massless emission only)")
print("--- Omega42 native readings ---")
print(f"A-steps (stretch phi each) to cover ln R: {math.log(R) / math.log(phi):.2f};  cat-map steps (phi^2): {math.log(R) / math.log(phi ** 2):.2f}")
k = math.ceil(math.log(R, 3))
print(f"3-adic depth needed to hold the ratio R: k = ceil(log3 R) = {k}  (3^{k} = {3 ** k:.3e})")
print(f"period of A at that depth 8*3^(k-1) = {8 * 3 ** (k - 1):.4e} steps; of P = A^2: {4 * 3 ** (k - 1):.4e}")
m2, c2 = 0.0174, 0.3703
wmin, wmax = math.sqrt(m2), math.sqrt(m2 + c2)
print(f"native vibration band (F-17): omega in [{wmin:.4f}, {wmax:.4f}] native units; ratio {wmax / wmin:.3f}; bounded -> no trans-band modes")
