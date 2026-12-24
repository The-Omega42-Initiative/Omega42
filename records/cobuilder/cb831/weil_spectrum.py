#!/usr/bin/env python3
"""CB-831 (R16): the spectrum of the two-qutrit Weil unitary U = Weil(A^2) mod 9 from its characters.
|tr U^j|^2 = number of fixed points of A^(2j) on (Z/9)^2 (Weil character formula, odd N), and the multiplicities follow from tr U^j."""
import numpy as np, sys
w9 = np.exp(2j * np.pi / 9)
U = np.array([[w9 ** ((q*q - q*p + 5*p*p) % 9) / 3 for p in range(9)] for q in range(9)])
A2 = np.array([[1, 1], [1, 2]])
def fix(M):
    return sum(1 for x in range(9) for y in range(9) if ((M @ [x, y]) % 9 == [x, y]).all())
rows, ok = [], True
P = np.eye(9, dtype=complex); M = np.eye(2, dtype=int)
for j in range(12):
    tr = np.trace(P); f = fix(M)
    ok &= abs(abs(tr) ** 2 - f) < 1e-9
    rows.append((j, round(tr.real, 6) + round(tr.imag, 6) * 1j, f))
    P = P @ U; M = (M @ A2) % 9
mult = [round((sum(r[1] * np.exp(-2j * np.pi * k * r[0] / 12) for r in rows) / 12).real, 9) for k in range(12)]
print('j, tr U^j, fixed points of A^2j mod 9:'); [print(r) for r in rows]
print('multiplicity of exp(2 pi i k/12), k = 0..11:', mult)
ok &= mult == [1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1]
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
