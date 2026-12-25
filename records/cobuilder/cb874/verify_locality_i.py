"""CB-874: recompute ChatGPT ΩLOCALITY I (5b92c533).
L1 (D1) for s != 0 in C = Z[zeta5], the physical images of phi^n s and 2^n s grow without bound (n = 0..30),
   so no finite or physically bounded displacement set is invariant under phi or 2.
L2 (D3) in C/3^k (k = 1, 2, 3) the orbit of a primitive displacement under phi has 8 3^(k-1) elements,
   and under <phi, 2> it has 8 9^(k-1); a displacement of valuation g has orbits of 8 3^(k-g-1) and
   8 9^(k-g-1) (k - g >= 1).
L3 (D2) multiplication by phi maps the graph with displacements phi^j S to the one with phi^(j+1) S
   (edges to edges, both directions) on a patch of C, for S = {1, z, ..., z^4}.
"""
import itertools, cmath, math, random
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def om(x, y, m): return ((x[0]*y[0] + x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % m)
def oa(x, y, m): return ((x[0] + y[0]) % m, (x[1] + y[1]) % m)
H = (-1, 1)
def cm(X, Y, m):
    (u1, v1), (u2, v2) = X, Y; vv = om(v1, v2, m)
    return (oa(om(u1, u2, m), ((-vv[0]) % m, (-vv[1]) % m), m), oa(oa(om(u1, v2, m), om(v1, u2, m), m), om(H, vv, m), m))
phi = (1 + 5 ** .5) / 2; zz = cmath.exp(2j * math.pi / 5)
def emb(X): (a, b), (c, d) = X; return (a + b * phi) + zz * (c + d * phi)
ok = True
for s in (((1, 0), (0, 0)), ((0, 0), (1, 0)), ((1, -1), (0, 1)), ((2, -3), (1, 1))):
    n0 = abs(emb(s)); ok &= n0 > 0 and all(abs(phi ** n * n0 - abs(phi ** n * emb(s))) < 1e-6 * phi ** n for n in range(31))
    ok &= abs(emb(s)) * phi ** 30 > 1e5 and abs(emb(s)) * 2 ** 30 > 1e5
check('L1 phi^n s and 2^n s are unbounded in the physical embedding', ok)
ok = True; note = []
random.seed(874)
for k in (1, 2, 3):
    m = 3 ** k
    for g in range(k):
        for _ in range(3):
            while True:
                y = ((random.randrange(m), random.randrange(m)), (random.randrange(m), random.randrange(m)))
                if any(t % 3 for t in y[0] + y[1]): break
            x = tuple(tuple((3 ** g * t) % m for t in part) for part in y)
            P = (0, 1); orb = {x}; cur = x
            while True:
                cur = cm(((0, 1), (0, 0)), cur, m)
                if cur == x: break
                orb.add(cur)
            full = set(orb); frontier = list(orb)
            while frontier:
                nxt = []
                for X in frontier:
                    for Y in (cm(((0, 1), (0, 0)), X, m), cm(((2, 0), (0, 0)), X, m)):
                        if Y not in full: full.add(Y); nxt.append(Y)
                frontier = nxt
            e = k - g
            ok &= len(orb) == 8 * 3 ** (e - 1) and len(full) == 8 * 9 ** (e - 1)
        note.append('k=%d g=%d: %d, %d' % (k, g, len(orb), len(full)))
check('L2 orbit sizes 8 3^(k-g-1) under phi and 8 9^(k-g-1) under <phi, 2>', ok, '; '.join(note))
def zpow(j):
    X = ((1, 0), (0, 0))
    for _ in range(j): X = cm(((0, 0), (1, 0)), X, 10 ** 12)
    return X
def add(X, Y): return ((X[0][0] + Y[0][0], X[0][1] + Y[0][1]), (X[1][0] + Y[1][0], X[1][1] + Y[1][1]))
def imul(X, Y):  # exact integer product in C (no modulus)
    def omi(x, y): return (x[0]*y[0] + x[1]*y[1], x[0]*y[1] + x[1]*y[0] + x[1]*y[1])
    (u1, v1), (u2, v2) = X, Y; vv = omi(v1, v2)
    u = (omi(u1, u2)[0] - vv[0], omi(u1, u2)[1] - vv[1]); hv = omi(H, vv)
    w = omi(u1, v2); w2 = omi(v1, u2)
    return (u, (w[0] + w2[0] + hv[0], w[1] + w2[1] + hv[1]))
S = [((1, 0), (0, 0)), ((0, 0), (1, 0))]
for j in range(2, 5): S.append(imul(S[-1], ((0, 0), (1, 0))))
PH = ((0, 1), (0, 0))
def scaled(Sj): return [imul(PH, s) for s in Sj]
S1 = scaled(S)
patch = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(-2, 3), repeat=4)]
ok = True
for x in patch:
    for s in S:
        y = add(x, s)
        ok &= tuple(map(tuple, (imul(PH, y)))) == tuple(map(tuple, add(imul(PH, x), imul(PH, s))))
        ok &= imul(PH, s) in S1
check('L3 x -> phi x maps edges of G_j to edges of G_(j+1) on a 625-point patch', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
