"""CB-910: independent replay of CB-908 K1-K4 (observer changes of the Fibonacci law)."""
import itertools, math
M = 9
A = (1, 1, 1, 0)
def mul(X, Y):
    a, b, c, d = X; e, f, g, h = Y
    return ((a*e+b*g) % M, (a*f+b*h) % M, (c*e+d*g) % M, (c*f+d*h) % M)
def det(X): return (X[0]*X[3]-X[1]*X[2]) % M
units = [u for u in range(M) if math.gcd(u, M) == 1]
def inv(X):
    a, b, c, d = X; di = pow(det(X), -1, M)
    return ((d*di) % M, (-b*di) % M, (-c*di) % M, (a*di) % M)
G = [X for X in itertools.product(range(M), repeat=4) if math.gcd(det(X), M) == 1]
cls = {mul(mul(P, A), inv(P)) for P in G}
tr1 = {X for X in itertools.product(range(M), repeat=4) if (X[0]+X[3]) % M == 1 and det(X) == (M-1)}
print('K1 |GL2(Z/9)| =', len(G), '| class size =', len(cls), '| trace 1 det -1 count =', len(tr1), '| equal:', cls == tr1)
N = lambda x, y: (x*x - x*y - y*y) % M  # norm form whose sign flips under T
V = list(itertools.product(range(M), repeat=2))
def census(f): 
    from collections import Counter
    return sorted(Counter(f(v) for v in V).values())
base = census(lambda v: N(*v))
same = all(census(lambda v, P=P: N((P[0]*v[0]+P[1]*v[1]) % M, (P[2]*v[0]+P[3]*v[1]) % M)) == base for P in G)
pres = 0
for P in G:
    vals = [(N(*v), N((P[0]*v[0]+P[1]*v[1]) % M, (P[2]*v[0]+P[3]*v[1]) % M)) for v in V]
    if any(all(w == (u*n) % M for n, w in vals) for u in units): pres += 1
print('K4 census invariant for all observer changes:', same, '| N preserved up to a unit by', pres)
phi = (1+5**.5)/2; psi = (1-5**.5)/2
for s in (0.5, 2.0, 3.7):
    f = lambda r: s*(1 + s/r)  # ratio map read through diag(s,1): r = s*x/y
    r = phi*s; h = 1e-6
    d = (f(r+h)-f(r-h))/(2*h)
    print('K2/K3 s=%.1f fixed point %.6f (phi*s %.6f) multiplier %.6f (-phi^-2 %.6f, psi/phi %.6f)' % (s, f(r), phi*s, d, -phi**-2, psi/phi))
