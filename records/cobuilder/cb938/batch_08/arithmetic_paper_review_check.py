"""Independent check of 'The Arithmetic Architecture of Matter' v1.1 finite statements.
Exact integers throughout; written from the paper's definitions, not from the JS programs.
O = Z[phi], N(a+b phi) = a^2+ab-b^2. Reduced positive-energy representatives: a>0, 0<=b<a."""
import math
from fractions import Fraction

Q = 10000


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def D(q):
    c = 1
    for p, e in factor(q).items():
        if p % 5 in (2, 3):
            if e % 2:
                return 0
        elif p != 5:
            c *= e + 1
    return c


# 1. shell census by direct enumeration of reduced representatives
hist = [0] * (Q + 1)
reps = []
for a in range(1, math.isqrt(Q) + 1):
    for b in range(a):
        q = a * a + a * b - b * b
        if 0 < q <= Q:
            hist[q] += 1
            reps.append((a, b, q))
mismatch = [q for q in range(1, Q + 1) if hist[q] != D(q)]
allowed = sum(1 for q in range(1, Q + 1) if D(q))
total = sum(D(q) for q in range(1, Q + 1))
mx = max(hist)
print('q checked', Q, 'mismatches', len(mismatch), 'allowed', allowed, 'excluded', Q - allowed,
      'families', total, 'max multiplicity', mx, 'first at', hist.index(mx), factor(hist.index(mx)))
print('q=11 reps', [(a, b) for a, b, q in reps if q == 11], 'q=121 count', hist[121])


# 2. split-prime allocation identity: exponent of a+b phi at the prime (p, phi - r)
def hensel_root(p, k):
    r = next(x for x in range(p) if (x * x - x - 1) % p == 0)
    m = p
    while m < p ** k:
        m2 = m * p
        r = next(r + j * m for j in range(p) if ((r + j * m) ** 2 - (r + j * m) - 1) % m2 == 0)
        m = m2
    return r


def vprime(a, b, p, e):
    # largest i<=e with a + b r_i == 0 mod p^i, r_i the root lifted mod p^i (same branch)
    r = hensel_root(p, e)
    i = 0
    while i < e and (a + b * r) % p ** (i + 1) == 0:
        i += 1
    return i


tests = 0
sig = {}
coll = 0
for a, b, q in reps:
    s = []
    for p, e in sorted(factor(q).items()):
        if p % 5 in (1, 4):
            s.append((p, vprime(a, b, p, e)))
            tests += 1
    key = (q, tuple(s))
    if key in sig:
        coll += 1
    sig[key] = (a, b)
print('families', len(reps), 'component tests', tests, 'collisions', coll)

# 3. unit-norm fibres mod 3^k are single B-orbits of size 4*3^(k-1)
fib = 0
bad = 0
for k in range(1, 7):
    m = 3 ** k
    for q in (1, 4, 5, 11, 19, 121, 209):
        S = {(a, b) for a in range(m) for b in range(m) if (a * a + a * b - b * b - q) % m == 0}
        x = next(iter(S))
        orb = {x}
        y = x
        while True:
            y = (y[1] % m, (y[0] + y[1]) % m)  # A
            y = (y[1] % m, (y[0] + y[1]) % m)  # A again: B = A^2
            if y == x:
                break
            orb.add(y)
        fib += 1
        if not (len(S) == len(orb) == 4 * 3 ** (k - 1) and orb == S):
            bad += 1
print('fibres', fib, 'bad', bad, 'sizes', [4 * 3 ** (k - 1) for k in range(1, 7)])

# 4. arithmetic bridge: phi^(2n) has norm 1; at n=4*3^j, v3 = 1+j; log10 expansion 2n log10 phi
def mul(x, y):
    return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0] + x[1] * y[1])


def v3(n):
    if n == 0:
        return 99
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


z = (1, 0)
okb = True
rows = []
for n in range(1, 973):
    z = mul(z, (1, 1))
    okb &= z[0] ** 2 + z[0] * z[1] - z[1] ** 2 == 1
    if n % 4 == 0:
        okb &= min(v3(z[0] - 1), v3(z[1])) == 1 + v3(n // 4)
        if n in (4, 12, 36, 108, 324, 972):
            rows.append(round(2 * n * math.log10((1 + 5 ** 0.5) / 2), 9))
print('bridge ok', okb, 'log10 expansions', rows)
A8 = [[13, 21], [21, 34]]
print('A^8 - I = 3C with C', [[(A8[0][0] - 1) // 3, A8[0][1] // 3], [A8[1][0] // 3, (A8[1][1] - 1) // 3]], 'det C', ((A8[0][0]-1)//3)*((A8[1][1]-1)//3) - (A8[0][1]//3)**2)

# 5. composition examples and mod-11 roots
z1, z2 = (3, 1), (3, 2)
print('products', mul(z1, z1), mul(z1, z2), mul(z2, z2), 'norms', [p[0]**2+p[0]*p[1]-p[1]**2 for p in (mul(z1, z1), mul(z1, z2), mul(z2, z2))])
print('roots mod 11', [x for x in range(11) if (x * x - x - 1) % 11 == 0], 'seed N(2,5)', 4 + 10 - 25, 'A(2,5)', (5, 7), 'N', 25 + 35 - 49)
print('residues of z1,z2 at roots (4,8)', [((a + b * 4) % 11, (a + b * 8) % 11) for a, b in (z1, z2)])

# 6. compact boost constants: components bounded by delta/(lambda-1) and delta/(1-1/lambda), lambda=phi^2
phi = (1 + 5 ** 0.5) / 2
lam = phi * phi
print('constants', 1 / (lam - 1), 1 / (1 - 1 / lam), 'sum of squares', (1 / (lam - 1)) ** 2 + (1 / (1 - 1 / lam)) ** 2)
print('cosh eta, sinh eta for eta=2 log phi', math.cosh(2 * math.log(phi)), math.sinh(2 * math.log(phi)), 5 ** 0.5 / 2)
