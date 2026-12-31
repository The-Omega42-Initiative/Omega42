"""CB-939/940: independent check of ChatGPT's Q-17 collision theorem (records/investigation_archive/2026-12-31_q17/collision.md).
Minimum length n of a word D = sum d_i phi^i (d_i in {-1,0,1}, 0 <= i < n), D nonzero in Z[phi], D = 0 mod M = 3^k
(both coordinates in the basis (1, phi) divisible by M). Stated: n = 2c - 3 with c = ceil(log_phi M) for k >= 2, and 4 at k = 1.
Exhaustive by meet in the middle; exact integer arithmetic in Z[phi]."""
from itertools import product
from math import log
from collections import defaultdict
PHI = (1 + 5 ** .5) / 2
def powphi(i):            # phi^i = F(i-1) + F(i) phi as (a, b)
    a, b = 1, 0
    for _ in range(i): a, b = b, a + b
    return a, b
def val(digits, off):
    a = b = 0
    for i, d in enumerate(digits):
        if d:
            p, q = powphi(i + off); a += d * p; b += d * q
    return a, b
def exists(n, M):
    lo = n // 2; hi = n - lo
    L = defaultdict(set)
    for w in product((-1, 0, 1), repeat=lo):
        a, b = val(w, 0); L[(a % M, b % M)].add((a, b))
    for w in product((-1, 0, 1), repeat=hi):
        a, b = val(w, lo)
        for (x, y) in L.get(((-a) % M, (-b) % M), ()):
            if (x + a, y + b) != (0, 0): return True
    return False
for k in range(1, 5):
    M = 3 ** k
    n = 1
    while not exists(n, M): n += 1
    c = -(-log(M) // log(PHI)) if False else int(__import__('math').ceil(log(M) / log(PHI)))
    stated = 4 if k == 1 else 2 * c - 3
    print('k', k, 'M', M, 'minimum length', n, 'stated', stated, 'AGREES' if n == stated else 'DIFFERS')
# the k = 2 witness: digits low to high - + - + + + + give 9 phi^3
w = (-1, 1, -1, 1, 1, 1, 1); print('k=2 witness value', val(w, 0), '9 phi^3 =', tuple(9 * x for x in powphi(3)))
