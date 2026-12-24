"""verify_chatgpt_iii.py -- CB-814 addendum: checks ChatGPT's OmegaFRONTIER III record (mailbox commit 23ae10c7) and its
deposited instruments (7c9601e2, bb5cdd17) against criterion C.
(1) its witness: F_{12,7}^6(1,0) = (29, 7) mod 49 while L^6 = I mod 49;
(2) its repair condition: a degree-2 near-resonance (d = 2 in criterion C) exists  <=>  p | beta (beta^2 + 3), for unit D;
(3) in the d = 2 case, w = v_p(beta^2 + 3)."""
from predict3 import criterion3
def mm(A, B, q): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % q for j in range(2)] for i in range(2)]
q = 49; x = (1, 0)
for _ in range(6): x = (x[1], (x[0] + 12 * x[1] + 7 * x[1] * x[1]) % q)
L = [[0, 1], [1, 12]]; P = [[1, 0], [0, 1]]
for _ in range(6): P = mm(P, L, q)
print('(1) F^6(1,0) mod 49 =', x, '; L^6 mod 49 =', P)
def v(p, n):
    r = 0
    while n % p == 0 and n: n //= p; r += 1
    return r
bad2 = bad3 = n2 = n = 0
for p in (5, 7, 11, 13, 17, 19, 23, 31, 37, 43):
    for b in range(1, min(p ** 3, 4000)):
        if b % p == 0 or (b * b + 4) % p == 0: continue
        c = criterion3(p, b); n += 1
        d2 = bool(c) and c[0] == 2
        if d2 != ((b * b + 3) % p == 0): bad2 += 1
        if d2:
            n2 += 1
            if c[1] != v(p, b * b + 3): bad3 += 1
print('(2) d = 2  <=>  p | beta^2 + 3: %d cases, %d exceptions' % (n, bad2))
print('(3) w = v_p(beta^2 + 3) when d = 2: %d cases, %d exceptions' % (n2, bad3))
