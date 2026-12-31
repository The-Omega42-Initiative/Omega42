"""Independent check of the compact boost obstruction record (19 Dec 2026).
(1) Residual bound: on a finite cycle (compact X, S the shift), any F:X->R^2 with
    delta = max ||F(Sx) - B F(x)|| satisfies max ||F|| <= sqrt(3) delta, and component bounds
    delta/(lambda-1), delta/(1-1/lambda) in the orthonormal eigenbasis of B=A^2.
(2) Exact equivariance F(Sx)=BF(x) on a cycle forces F=0 (B^n - I invertible).
(3) Boost generator K = i(E d/dP + E'/2), E = sqrt(M^2+P^2): [K,P]=iE, [K,E]=iP on a smooth
    compactly supported test function, by central differences.
Standard library only."""
import math
import random

phi = (1 + 5 ** 0.5) / 2
lam = phi * phi
B = [[1, 1], [1, 2]]
# orthonormal eigenvectors of symmetric B
e1 = (1 / math.sqrt(1 + phi ** 2), phi / math.sqrt(1 + phi ** 2))  # eigenvalue lam
e2 = (-e1[1], e1[0])                                             # eigenvalue 1/lam
assert abs(B[0][0]*e1[0]+B[0][1]*e1[1]-lam*e1[0]) < 1e-12


def Bv(v):
    return (B[0][0]*v[0]+B[0][1]*v[1], B[1][0]*v[0]+B[1][1]*v[1])


random.seed(938)
worst_ratio = 0.0
worst_c1 = worst_c2 = 0.0
for trial in range(2000):
    n = random.randint(1, 30)
    F = [(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(n)]
    delta = max(math.dist(F[(i+1) % n], Bv(F[i])) for i in range(n))
    nf = max(math.hypot(*f) for f in F)
    c1 = max(abs(f[0]*e1[0]+f[1]*e1[1]) for f in F)
    c2 = max(abs(f[0]*e2[0]+f[1]*e2[1]) for f in F)
    worst_ratio = max(worst_ratio, nf / delta)
    worst_c1 = max(worst_c1, c1 / (delta / (lam - 1)))
    worst_c2 = max(worst_c2, c2 / (delta / (1 - 1 / lam)))
print('random cycles 2000: max ||F||/delta', round(worst_ratio, 6), '<= sqrt3', round(math.sqrt(3), 6),
      '; component ratios to bounds', round(worst_c1, 6), round(worst_c2, 6))

# (2) exact case: B^n - I has determinant != 0 over the integers for n>=1
def mat_pow(M, n):
    R = [[1, 0], [0, 1]]
    for _ in range(n):
        R = [[R[0][0]*M[0][0]+R[0][1]*M[1][0], R[0][0]*M[0][1]+R[0][1]*M[1][1]],
             [R[1][0]*M[0][0]+R[1][1]*M[1][0], R[1][0]*M[0][1]+R[1][1]*M[1][1]]]
    return R
dets = []
for n in range(1, 13):
    P = mat_pow(B, n)
    dets.append((P[0][0]-1)*(P[1][1]-1) - P[0][1]*P[1][0])
print('det(B^n - I), n=1..12, all nonzero:', all(d != 0 for d in dets), dets[:4])

# (3) commutators by finite differences
M = 1.3
E = lambda p: math.sqrt(M*M + p*p)
Ep = lambda p: p / E(p)
f = lambda p: math.exp(-1/(1-(p/3)**2)) if abs(p) < 3 else 0.0  # smooth bump
h = 1e-4
d = lambda g, p: (g(p+h) - g(p-h)) / (2*h)
K = lambda g: (lambda p: (E(p)*d(g, p) + Ep(p)*g(p)/2))  # K/i
err1 = err2 = 0.0
for j in range(-25, 26):
    p = j * 0.1
    Pf = lambda q: q * f(q)
    Efn = lambda q: E(q) * f(q)
    c1 = K(Pf)(p) - p * K(f)(p)          # ([K,P] f)/i, should be E f
    c2 = K(Efn)(p) - E(p) * K(f)(p)      # ([K,E] f)/i, should be P f
    err1 = max(err1, abs(c1 - E(p)*f(p)))
    err2 = max(err2, abs(c2 - p*f(p)))
print('max |[K,P]f - iEf| =', '%.2e' % err1, ' max |[K,E]f - iPf| =', '%.2e' % err2)
print('E^2 - P^2 = M^2 for E=M cosh t, P=M sinh t:', max(abs((M*math.cosh(t))**2-(M*math.sinh(t))**2-M*M) for t in [0.1*i for i in range(-30, 31)]) < 1e-9)
