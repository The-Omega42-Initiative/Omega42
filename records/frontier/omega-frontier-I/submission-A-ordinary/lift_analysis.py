"""lift_analysis.py -- for every cycle of Sigma_c at depth k: length L, monodromy J = D(Sigma^L) mod 3 (and mod 9),
fibre translation t, the predicted lift (orbits of the affine fibre map y -> J y + t on F_3^2) and the actual lift
(cycles at depth k+1 over it).  Exact integer arithmetic."""
import sys
from collections import Counter, defaultdict

def sig(x, q, c): return (x[1], (x[0] + x[1] + c * x[1] * x[1]) % q)

def cycles(k, c):
    q = 3 ** k; seen = set(); out = []
    for a in range(q):
        for b in range(q):
            if (a, b) in seen: continue
            o, x = [], (a, b)
            while x not in seen:
                seen.add(x); o.append(x); x = sig(x, q, c)
            out.append(o)
    return out

def matmul(A, B, m): return ((A[0]*B[0]+A[1]*B[2]) % m, (A[0]*B[1]+A[1]*B[3]) % m, (A[2]*B[0]+A[3]*B[2]) % m, (A[2]*B[1]+A[3]*B[3]) % m)

def monodromy(orb, c, m):
    J = (1, 0, 0, 1)
    for (a, b) in orb:                       # D Sigma at (a, b) = [[0, 1], [1, 1 + 2 c b]]
        J = matmul((0, 1, 1, (1 + 2 * c * b) % m), J, m)
    return J

def fibre_orbits(J, t):
    pts = [(u, v) for u in range(3) for v in range(3)]; seen = set(); lens = []
    f = lambda y: ((J[0]*y[0] + J[1]*y[1] + t[0]) % 3, (J[2]*y[0] + J[3]*y[1] + t[1]) % 3)
    for y in pts:
        if y in seen: continue
        n, z = 0, y
        while z not in seen: seen.add(z); z = f(z); n += 1
        lens.append(n)
    return sorted(lens)

def analyse(k, c=1):
    q, q1 = 3 ** k, 3 ** (k + 1)
    C = cycles(k, c); C1 = cycles(k + 1, c)
    idx = {}
    for i, o in enumerate(C):
        for x in o: idx[x] = i
    kids = defaultdict(list)
    for o in C1: kids[idx[(o[0][0] % q, o[0][1] % q)]].append(len(o))
    rows = []
    for i, o in enumerate(C):
        L = len(o); x = o[0]; y = x
        for _ in range(L): y = sig(y, q1, c)
        d = ((y[0] - x[0]) % q1, (y[1] - x[1]) % q1)
        assert d[0] % q == 0 and d[1] % q == 0
        t = (d[0] // q % 3, d[1] // q % 3)
        J3 = monodromy(o, c, 3)
        pred = sorted(L * m for m in fibre_orbits(J3, t))
        rows.append((L, J3, t, pred, sorted(kids[i])))
    return rows

if __name__ == '__main__':
    c = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    for k in range(1, int(sys.argv[1]) + 1):
        rows = analyse(k, c)
        ok = all(r[3] == r[4] for r in rows)
        print('k=%d -> %d: %d cycles; affine fibre prediction matches the actual lift for all: %s' % (k, k + 1, len(rows), ok))
        summ = Counter((r[0], r[1], 'I' if r[1] == (1, 0, 0, 1) else '', 't0' if r[2] == (0, 0) else 't', tuple(sorted(Counter(r[4]).items()))) for r in rows)
        for key, n in sorted(summ.items()): print('   %3d x  L=%-4d J=%s %-1s %-2s children %s' % (n, key[0], key[1], key[2], key[3], key[4]))
