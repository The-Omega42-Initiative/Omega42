"""independent_dec23.py -- independent recomputation (no ChatGPT code) of four 23 December statements whose records
state values in closed form: OmegaMEDIATOR IV margins, OmegaNATIVE XI loads, OmegaNATIVE IV fibre counts, OmegaLINGUA XI images."""
from math import gcd, ceil
from fractions import Fraction as Fr
# MEDIATOR IV: margins -(D+2)/D at phase 0 and -1/D at phase P-1, D = 2^P - 1; minimum integer repair 3 (record's argument:
# each unit adds at most 2^(P-1)/D at phase 0, two units < D+2, three at phase 1 suffice). Check the inequalities.
ok_m = all(2 * 2 ** (P - 1) < (2 ** P - 1) + 2 and 3 * 2 ** (P - 1) >= (2 ** P - 1) + 2 for P in (8, 24, 72, 216))
print('MEDIATOR IV: 2 units insufficient and 3 sufficient for P = 8, 24, 72, 216:', ok_m)
# NATIVE XI: row-major i -> worker i mod m, max load = ceil(9^k / m)
ok_p = all(max(sum(1 for i in range(9 ** k) if i % m == w) for w in range(m)) == ceil(9 ** k / m) for k in range(1, 5) for m in (1, 2, 3, 6, 9, 27))
print('NATIVE XI: max load = ceil(9^k/m), 24 configurations:', ok_p)
# NATIVE IV: for n = 3^k, the number of c in Z/n with b c = y - a (consistent) is gcd(b, n); total pairs 9+81+729+6561
ok_l = True; tot = 0
for k in range(1, 5):
    n = 3 ** k
    for c in range(n):
        for b in range(n):
            tot += 1; y = (b * c) % n
            if sum(1 for cc in range(n) if (b * cc) % n == y) != gcd(b, n): ok_l = False
print('NATIVE IV: fibre count gcd(b, n) for all %d (c, b) pairs:' % tot, ok_l)
# LINGUA XI: observations O_j = e1^T A^j x, A = [[0,1],[1,1]] on (Z/9)^2; image of x -> (O_0, O_j) has size 81/gcd(F_j, 9)
def mm(A, B): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % 9 for j in range(2)] for i in range(2)]
P = [[1, 0], [0, 1]]; sizes = []
F = [0, 1]
for j in range(24):
    img = {(x[0], (P[0][0] * x[0] + P[0][1] * x[1]) % 9) for x in ((a, b) for a in range(9) for b in range(9))}
    sizes.append(len(img)); P = mm(P, [[0, 1], [1, 1]])
for j in range(2, 24): F.append(F[-1] + F[-2])
print('LINGUA XI: image sizes = 81/gcd(F_j, 9) for j = 0..23:', all(sizes[j] == 81 // gcd(F[j], 9) for j in range(24)),
      '; full/partial/redundant =', sizes.count(81), sizes.count(27), sizes.count(9), [j for j in range(24) if sizes[j] == 27], [j for j in range(24) if sizes[j] == 9])
