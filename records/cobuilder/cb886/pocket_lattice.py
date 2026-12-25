"""CB-886: recompute ChatGPT ΩMATTER VII (4e486490) and find the coordination rule.
Decorated lattice: cells c of a d-regular cell graph, each cell with twins X_c, Y_c; each cell edge e carries one shared
gate Z_e; for every cell c and incident gate e, edges X_c -> Z_e -> Y_c of weight w. Occupation n_c in {0, 1}:
b_Xc = s n_c, b_Yc = -s n_c, gates 0, a = b.
P1 (D, ChatGPT) d = 4 (square torus L = 3), w = 2, s = -1/2: all 2^9 = 512 occupation patterns are at rest, exactly over Q
   and mod 3^k for k = 1..8.
P2 (D) every occupied cell gives h_X = d w s^4, so a pattern is at rest iff s (1 + d w s^3) = 0. At the real place s^3 =
   -1/(d w) always has a root. Mod 3^k (k >= 2) a nonzero s exists iff d w = +-1 mod 9: a nonunit s gives a unit factor
   1 + d w s^3, so s(1 + d w s^3) = 0 forces s = 0; a unit s needs -1/(d w) to be a cube. Checked exhaustively for
   d = 2..12 and every unit w mod 81.
P3 (D, consequence) with uniform weights and integral states, the coordination d of the cell graph must not be divisible
   by 3: square (4), diamond (4), bcc (8) and the chain (2) allow it; honeycomb (3), triangular (6), simple cubic (6)
   and fcc (12) do not, at any depth k >= 1, for any weight. Checked on a decorated simple-cubic torus (d = 6,
   L = 3): a real rest state exists; mod 3^k (k = 1..4) none for any nonzero w and s.
"""
import itertools
from fractions import Fraction as Fr
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def decorated(cells, cell_edges, w):
    V = {}
    def vid(x):
        if x not in V: V[x] = len(V)
        return V[x]
    E = []
    for e, (c1, c2) in enumerate(cell_edges):
        for c in (c1, c2):
            E.append((vid(('X', c)), vid(('Z', e)), w)); E.append((vid(('Z', e)), vid(('Y', c)), w))
    for c in cells: vid(('X', c)); vid(('Y', c))
    return V, E
def at_rest(V, E, b, mod=None):
    h = [0] * len(V)
    for i, j, w in E:
        f = w * ((b[i] - b[j]) ** 4 if mod is None else pow((b[i] - b[j]) % mod, 4, mod)); h[i] += f; h[j] -= f
    return all(((h[i] + b[i]) if mod is None else (h[i] + b[i]) % mod) == 0 for i in range(len(V)))
def torus(L, dim):
    cells = list(itertools.product(range(L), repeat=dim)); edges = []
    for c in cells:
        for ax in range(dim):
            n = list(c); n[ax] = (n[ax] + 1) % L; edges.append((c, tuple(n)))
    return cells, edges
cells, ce = torus(3, 2); V, E = decorated(cells, ce, 2)
def state(occ, s, mod=None):
    b = [0] * len(V)
    for c, n in zip(cells, occ):
        if n: b[V[('X', c)]] = s if mod is None else s % mod; b[V[('Y', c)]] = -s if mod is None else (-s) % mod
    return b
ok = True; counts = []
for k in [None] + list(range(1, 9)):
    good = 0
    for occ in itertools.product((0, 1), repeat=9):
        if k is None: s = Fr(-1, 2); good += at_rest(V, E, state(occ, s))
        else:
            m = 3 ** k; s = (-pow(2, -1, m)) % m; good += at_rest(V, E, state(occ, s, m), m)
    counts.append(good); ok &= good == 512
check('P1 square torus L = 3, w = 2, s = -1/2: all 512 patterns at rest over Q and mod 3^k (k = 1..8)', ok, str(counts))
ok = True; table = []
m = 81
for d in range(2, 13):
    for w in [x for x in range(1, m) if x % 3]:
        exists = any(s % m and (s * (1 + d * w * pow(s, 3, m))) % m == 0 for s in range(m))
        pred = (d * w) % 9 in (1, 8)
        ok &= exists == pred
    table.append('d=%d: %s' % (d, 'some w' if d % 3 else 'no w'))
check('P2 a nonzero s with s (1 + d w s^3) = 0 mod 81 exists iff d w = +-1 mod 9 (d = 2..12, all unit w)', ok, ', '.join(table))
cells3, ce3 = torus(3, 3); V3, E3 = decorated(cells3, ce3, 1)
s_real = -(1 / 6) ** (1 / 3)
b = [0.0] * len(V3); c0 = cells3[0]; b[V3[('X', c0)]] = s_real; b[V3[('Y', c0)]] = -s_real
h = [0.0] * len(V3)
for i, j, w in E3:
    f = w * (b[i] - b[j]) ** 4; h[i] += f; h[j] -= f
ok = all(abs(h[i] + b[i]) < 1e-12 for i in range(len(V3)))
for k in range(1, 5):
    m = 3 ** k
    for w in range(1, m):
        if w % m == 0: continue
        V3w, E3w = decorated(cells3, ce3, w)
        for s in range(1, m):
            bm = [0] * len(V3w); bm[V3w[('X', c0)]] = s; bm[V3w[('Y', c0)]] = (-s) % m
            if at_rest(V3w, E3w, bm, m): ok = False
check('P3 decorated simple cubic (d = 6): real rest state; no nonzero one mod 3^k (k = 1..4) for any w', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
