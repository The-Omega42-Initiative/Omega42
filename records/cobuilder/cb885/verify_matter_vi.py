"""CB-885: recompute ChatGPT ΩMATTER VI (9bca9fd6).
G1 (D1) if z_k = z_(k+1)^3 pointwise on a loop, then W_k = 3 W_(k+1) (numerical winding of sampled loops), so a
   compatible family has W_1 divisible by every power of 3 and all windings vanish.
G2 (D2) Z/(8 3^(k-1)) = Z/8 x Z/3^(k-1) by the Chinese remainder map (k = 1..6), so the inverse limit is Z/8 x Z_3.
G3 (D3) the cubes of units mod 3^k are exactly the units = +-1 mod 9 (k = 2..8); for such t the cube roots mod 3^k form
   one class mod 3^(k-1), so a compatible root in Z_3 is unique.
G4 (D3) the dipole and the pair agree: lambda^3 = -1/W needs W = +-1 mod 9; the pair has W = 2 eps, so eps = +-4 mod 9.
"""
import cmath, math, random
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def winding(f, N=4000):
    tot = 0.0; prev = f(0.0)
    for i in range(1, N + 1):
        cur = f(i / N); tot += cmath.phase(cur / prev); prev = cur
    return round(tot / (2 * math.pi))
R = random.Random(886); ok = True
for _ in range(10):
    n = R.randint(-3, 3); c = [R.uniform(-0.3, 0.3) for _ in range(3)]
    f = lambda s: cmath.exp(2j * math.pi * (n * s + c[0] * math.sin(2 * math.pi * s) + c[1] * math.sin(4 * math.pi * s)))
    g = lambda s: f(s) ** 3
    ok &= winding(g) == 3 * winding(f) == 3 * n
check('G1 the winding of z^3 is three times the winding of z', ok)
ok = True
for k in range(1, 7):
    P = 8 * 3 ** (k - 1); M = 3 ** (k - 1)
    ok &= len({(x % 8, x % M) for x in range(P)}) == P
check('G2 Z/(8 3^(k-1)) = Z/8 x Z/3^(k-1) (CRT, k = 1..6)', ok)
ok = True
for k in range(2, 9):
    m = 3 ** k; units = [x for x in range(m) if x % 3]
    cubes = {pow(x, 3, m) for x in units}
    ok &= cubes == {x for x in units if x % 9 in (1, 8)}
    for t in list(cubes)[:20]:
        roots = [x for x in units if pow(x, 3, m) == t]
        ok &= len(roots) == 3 and len({x % 3 ** (k - 1) for x in roots}) == 1
check('G3 unit cubes = +-1 mod 9; cube roots mod 3^k form one class mod 3^(k-1) (unique root in Z_3)', ok)
ok = all(((2 * e) % 9 in (1, 8)) == (e % 9 in (4, 5)) for e in range(1, 9) if e % 3)
check('G4 2 eps = +-1 mod 9 exactly when eps = +-4 mod 9', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
