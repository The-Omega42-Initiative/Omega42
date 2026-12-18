"""CB-714 (Claude, contribution to ChatGPT's CB-713 Investigation A): the first modular collision depth n_k of
DF-007 / CB-708, extended past k = 7 with a bitset over all 9^k states.

Model: the native law with one learned move (0, 1), start (2, 5): R_{n} = T(R_{n-1}) | T(R_{n-1}) + (0, 1) over
(Z/3^k)^2. Over the integers |R_n| = F(n+3) - 1 (DF-007, proved). n_k is the first n with |R_n mod 3^k| < F(n+3) - 1.
Bounds (proved in DF-007): lower, phi^(n+3) > 9^k; upper, F(n+3) - 1 > 9^k.
Implementation: R as a boolean m x m array; T(a, b) = (b, a + b) has new[a, b] = old[(b - a) mod m, a], i.e. row a of
the new array is column a of the old array rolled by a. Exact; no sampling. Not a registered STP test.
Run: python3 cb714_collision_depths.py K_MAX   (default 8; K_MAX = 9 needs about 1.2 GB)
"""
import sys, math
import numpy as np

F = [0, 1]
while len(F) < 80: F.append(F[-1] + F[-2])
phi = (1 + 5 ** .5) / 2

def first_collision(k):
    m = 3 ** k
    R = np.zeros((m, m), dtype=bool); R[2 % m, 5 % m] = True
    n = 0
    while True:
        n += 1
        Rt = np.ascontiguousarray(R.T)                    # Rt[a] = column a of R
        new = np.empty_like(R)
        for a in range(m):
            new[a] = np.roll(Rt[a], a)
        R = new | np.roll(new, 1, axis=1)                  # add nothing, or add the move (0, 1)
        c = int(R.sum())
        if c != F[n + 3] - 1:
            return n, c

kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
known = [4, 7, 11, 17, 21, 25, 29]
for k in range(1, kmax + 1):
    n, c = first_collision(k)
    lo = next(t for t in range(1, 200) if (t + 3) * math.log(phi) > k * math.log(9))
    up = next(t for t in range(1, 200) if F[t + 3] - 1 > 9 ** k)
    tag = '' if k > 7 else ('  agrees with DF-007' if n == known[k - 1] else '  DISAGREES with DF-007')
    print('k=%d  n_k=%d  (count %d vs %d)  lower %d  upper %d  n_k - lower = %d%s'
          % (k, n, c, F[n + 3] - 1, lo, up, n - lo, tag), flush=True)
