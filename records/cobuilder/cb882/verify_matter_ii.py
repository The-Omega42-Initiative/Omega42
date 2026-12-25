"""CB-882: recompute ChatGPT ΩMATTER II (292e9ae3).
Relative world F(u, v) = (v, u + v + 8 v^4) (eps = 4, r = 4), s = -1/2 in Z_3.
B1 (D) s + 8 s^4 = 0 in Z_3; mod 3^k (k = 1..8) (s, s) is fixed and (0, s) <-> (s, 0) is a 2-cycle.
B2 (D) kicks: nonzero (a unit) at the fixed point and at (0, s), zero at (s, 0): alternate steps on the cycle.
B3 (D) isometry: F maps the ball of radius 3^-j about (0, s) onto the ball about (s, 0) and back (mod 3^8,
   j = 1..4, 2000 random points each): perturbations keep the phase identity and never approach the cycle.
B4 (D) with common motion S = 0 the two worlds are +-D/2 (2 is a unit): an exact interacting pair at every depth.
B5 (link) the same 2-cycle is the r = 4 vacuum of CB-876 at the real place (trace -1, metastable, ΩVACUUM II);
   it exists in Z_3 exactly when eps = +-4 mod 9 (ΩVACUUM I D2). Real place: resonant escape; 3-adic place: exact
   neutral persistence.
"""
import random
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def F(p, m): u, v = p; return (v % m, (u + v + 8 * pow(v, 4, m)) % m)
ok = True
for k in range(1, 9):
    m = 3 ** k; s = (-pow(2, -1, m)) % m
    ok &= (s + 8 * pow(s, 4, m)) % m == 0 and F((s, s), m) == (s, s) and F((0, s), m) == (s, 0) and F((s, 0), m) == (0, s)
check('B1 s = -1/2: fixed point (s, s) and 2-cycle (0, s) <-> (s, 0) mod 3^k, k = 1..8', ok)
m = 3 ** 8; s = (-pow(2, -1, m)) % m
k1 = 8 * pow(s, 4, m) % m; k0 = 8 * pow(0, 4, m) % m
ok = k1 % 3 != 0 and k0 == 0
check('B2 kick is a unit at v = s and zero at v = 0 (alternate steps on the cycle)', ok)
def v3(x, cap=8):
    x %= 3 ** cap
    if x == 0: return cap
    c = 0
    while x % 3 == 0: x //= 3; c += 1
    return c
R = random.Random(882); ok = True
for j in range(1, 5):
    for _ in range(2000):
        d = (3 ** j * R.randrange(m) % m, 3 ** j * R.randrange(m) % m)
        p = ((0 + d[0]) % m, (s + d[1]) % m); q = F(p, m); q2 = F(q, m)
        dist1 = min(v3(q[0] - s), v3(q[1] - 0)); dist0 = min(v3(d[0]), v3(d[1])); dist2 = min(v3(q2[0] - 0), v3(q2[1] - s))
        ok &= dist1 == dist0 and dist2 == dist0
check('B3 balls about the cycle points are exchanged with the distance kept exactly (mod 3^8)', ok)
half = pow(2, -1, m); ok = True
for D in ((0, s), (s, 0), (s, s)):
    X = tuple(D[i] * half % m for i in range(2)); Y = tuple((-D[i]) * half % m for i in range(2))
    ok &= tuple((X[i] - Y[i]) % m for i in range(2)) == D and tuple((X[i] + Y[i]) % m for i in range(2)) == (0, 0)
check('B4 S = 0, worlds = +-D/2 (exact at every depth)', ok)
ok = all(pow(t, 3, 81) != (-pow(8, -1, 81)) % 81 for t in range(81) if t % 3) == False
check('B5 for eps = 4 the cube condition holds (-1/(2 eps) = -1/8 is a cube mod 81)', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
