"""lift.py -- generic lifting analysis for F(a,b) = (b, a + beta b + c b^2 + d b^3) mod p^k.
For every cycle at depth k: length L, monodromy J = D(F^L) mod p, fibre translation t, the affine fibre map's orbit
sizes (predicted children), the actual children at depth k+1, and a type:
  G  J = I, t != 0          I  J = I, t = 0          H  J has no eigenvalue 1
  E  J has eigenvalue 1 (J != I) and the affine map has no fixed point       F  eigenvalue 1, affine map has a fixed point"""
import sys
from collections import Counter, defaultdict

def step(x, q, P):
    p, beta, c, d = P
    b = x[1]
    return (b, (x[0] + beta * b + c * b * b + d * b * b * b) % q)

def cycles(P, k):
    p = P[0]; q = p ** k; seen = bytearray(q * q); out = []
    for s in range(q * q):
        if seen[s]: continue
        o, x = [], (s // q, s % q)
        while not seen[x[0] * q + x[1]]:
            seen[x[0] * q + x[1]] = 1; o.append(x); x = step(x, q, P)
        out.append(o)
    return out

def monodromy(o, P):
    p, beta, c, d = P
    J = (1, 0, 0, 1)
    for (a, b) in o:
        m = (0, 1, 1, (beta + 2 * c * b + 3 * d * b * b) % p)
        J = ((m[0]*J[0] + m[1]*J[2]) % p, (m[0]*J[1] + m[1]*J[3]) % p, (m[2]*J[0] + m[3]*J[2]) % p, (m[2]*J[1] + m[3]*J[3]) % p)
    return J

def affine_orbits(J, t, p):
    seen = set(); sizes = []
    for y0 in range(p * p):
        y = (y0 // p, y0 % p)
        if y in seen: continue
        n, z = 0, y
        while z not in seen:
            seen.add(z); z = ((J[0]*z[0] + J[1]*z[1] + t[0]) % p, (J[2]*z[0] + J[3]*z[1] + t[1]) % p); n += 1
        sizes.append(n)
    return sorted(sizes)

def has_eig1(J, p): return ((J[0] - 1) * (J[3] - 1) - J[1] * J[2]) % p == 0

def classify(J, t, p, sizes):
    if J == (1, 0, 0, 1): return 'G' if t != (0, 0) else 'I'
    if not has_eig1(J, p): return 'H'
    return 'F' if 1 in sizes else 'E'

def analyse(P, k, children=True):
    p = P[0]; q, q1 = p ** k, p ** (k + 1)
    C = cycles(P, k)
    kids = defaultdict(list)
    if children:
        idx = {}
        for i, o in enumerate(C):
            for x in o: idx[x] = i
        for o in cycles(P, k + 1): kids[idx[(o[0][0] % q, o[0][1] % q)]].append(len(o))
    rows = []
    for i, o in enumerate(C):
        L = len(o); x = o[0]; y = x
        for _ in range(L): y = step(y, q1, P)
        t = (((y[0] - x[0]) % q1) // q % p, ((y[1] - x[1]) % q1) // q % p)
        J = monodromy(o, P); sizes = affine_orbits(J, t, p)
        rows.append(dict(L=L, J=J, t=t, type=classify(J, t, p, sizes), pred=sorted(L * s for s in sizes), kids=sorted(kids[i])))
    return rows

if __name__ == '__main__':
    p, beta, c, kmax = map(int, sys.argv[1:5]); d = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    P = (p, beta, c, d)
    for k in range(1, kmax + 1):
        rows = analyse(P, k)
        ok = all(r['pred'] == r['kids'] for r in rows)
        T = Counter(r['type'] for r in rows)
        Ilens = Counter(r['L'] for r in rows if r['type'] == 'I')
        print('p=%d beta=%d c=%d d=%d k=%d: %d cycles, prediction=actual %s, types %s, I-type lengths %s' % (p, beta, c, d, k, len(rows), ok, dict(T), dict(Ilens)))
