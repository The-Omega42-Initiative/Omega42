#!/usr/bin/env python3
"""CB-830 addendum: recompute ChatGPT OmegaPHYSICS III-D (ff5f40fa).
(1) along the orbit A^t e1 mod 3^k, never both coordinates non-units; both units in exactly half of the L frames; 2912 frames k = 1..6.
(2) A_c = [[0,1],[1,c]], c = 1 mod 3: period of e1 mod 3^k is 8*3^max(0, k - w), w = v3(c^2 + 2); 121 coefficients k = 1..5."""
import sys
def v3(n):
    if n == 0: return 99
    r = 0
    while n % 3 == 0: n //= 3; r += 1
    return r
frames = bothnon = bothunit = 0; ok1 = True
for k in range(1, 7):
    d = 3 ** k; L = 8 * 3 ** (k - 1); a, b = 1, 0; bu = 0
    for t in range(L):
        frames += 1
        if a % 3 == 0 and b % 3 == 0: bothnon += 1
        if a % 3 and b % 3: bu += 1
        a, b = b, (a + b) % d
    ok1 &= (2 * bu == L); bothunit += bu
print('frames', frames, 'both non-unit', bothnon, 'half both-unit at every k', ok1)
ncoef = mism = differ = 0
for k in range(1, 6):
    d = 3 ** k
    for c in range(1, d, 3):
        ncoef += 1; a, b = 1, 0; t = 0
        while True:
            a, b = b, (a + c * b) % d; t += 1
            if (a, b) == (1, 0): break
        pred = 8 * 3 ** max(0, k - v3(c * c + 2)); mism += t != pred
        native = 8 * 3 ** (k - 1); differ += t != native
print('coefficients', ncoef, 'mismatches', mism, 'differ from native', differ)
ok = frames == 2912 and bothnon == 0 and ok1 and ncoef == 121 and mism == 0 and differ == 40
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
