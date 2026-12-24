"""locus_check.py -- the near-resonance degree d of criterion C equals the least n with p | R_n(beta) (n <= 8),
for every unit beta with unit beta^2 + 4, beta < min(p^2, 2000), p in {3, 5, 7, 11, 13, 17, 19, 23, 29, 31}."""
from omega_resonance import Rn
from predict3 import criterion3
coeffs = {n: [int(c) for c in Rn(n).all_coeffs()] for n in range(2, 9)}
def ev(n, b, p):
    v = 0
    for c in coeffs[n]: v = (v * b + c) % p
    return v
tot = bad = 0
for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    for b in range(1, min(p * p, 2000)):
        if b % p == 0 or (b * b + 4) % p == 0: continue
        dl = next((n for n in range(2, 9) if ev(n, b, p) == 0), None)
        dc = criterion3(p, b)[0]
        tot += 1
        if (dl if dl is not None else 99) != (dc if dc <= 8 else 99): bad += 1; print('MISMATCH', p, b, dl, dc)
print('locus degree = criterion-C degree: %d cases, %d mismatches' % (tot, bad))
