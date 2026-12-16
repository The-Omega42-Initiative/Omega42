"""CB-643 — Claude. Independent checks of CB-635, CB-636, CB-637 and CB-639 (P0023); no code shared with the witnesses.
Run: python3 -I records/instruments/preservation/claude_cb643_check_cb634_639.py (needs networkx)."""
import itertools, math
from collections import Counter
import networkx as nx

# --- CB-639: projective hierarchy tree. Phase indices mod P_k = 4*3^(k-1).
# d_proj from the Fibonacci valuation law: k - min(k-1, v3(F_|i-j|)) where v3(F_n)=0 unless 4|n, else 1+v3(n/4).
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
def v3F(n):  # 3-adic valuation of the Fibonacci number F_n, computed directly from F_n for small n
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return v3(a) if a else 99
total = 0
for k in range(1, 6):
    P = 4 * 3 ** (k - 1)
    for i, j in itertools.combinations(range(P), 2):
        dproj = k - min(k - 1, v3F(j - i))
        h = max([0] + [l for l in range(1, k + 1) if (i - j) % (4 * 3 ** (l - 1)) == 0])
        assert 2 * dproj == 2 * (k - h), (k, i, j)
        total += 1
assert sum(math.comb(4 * 3 ** (k - 1), 2) for k in range(1, 7)) == 530712
print('CB-639: d_tree = 2 d_proj for all pairs k<=5 (Fibonacci valuations computed directly);', total, 'pairs; k<=6 total 530712')

# --- CB-635: direction + norm in (Z/3^k)^2, primitive states: fibers of size 2 (antipodes).
for k in (1, 2, 3):
    m = 3 ** k
    prim = [(a, b) for a in range(m) for b in range(m) if a % 3 or b % 3]
    units = [u for u in range(m) if u % 3]
    def direction(x):
        return min(((u * x[0]) % m, (u * x[1]) % m) for u in units)
    N = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % m
    fib = Counter((direction(x), N(x)) for x in prim)
    assert set(fib.values()) == {2}
print('CB-635: direction+norm fibers all of size 2 for k=1..3')

# --- CB-636: square image in R_k = Z[phi]/3^k, phi^2 = phi + 1; sizes 5, 37, 329, 2953 and the closed form.
for k in (1, 2, 3, 4):
    m = 3 ** k
    img = {((a * a + b * b) % m, (2 * a * b + b * b) % m) for a in range(m) for b in range(m)}  # (a+b phi)^2
    closed = 1 + 4 * sum(9 ** (k - 2 * v - 1) for v in range((k - 1) // 2 + 1))
    assert len(img) == closed, (k, len(img), closed)
print('CB-636: square image sizes match 1+4*sum 9^(k-2v-1) for k=1..4; limit 4/9*81/80 =', 4 / 9 * 81 / 80)

# --- CB-637: icosahedron / dodecahedron graphs, automorphism groups and equidistant counts.
ico = nx.icosahedral_graph(); dod = nx.dodecahedral_graph()
for name, G, n in (('icosahedron', ico, 120), ('dodecahedron', dod, 120)):
    auts = sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(G, G).isomorphisms_iter())
    assert auts == n, (name, auts)
    D = dict(nx.all_pairs_shortest_path_length(G))
    diam = max(max(r.values()) for r in D.values())
    eq = Counter()
    for u, v in itertools.combinations(G, 2):
        same = sum(1 for w in G if D[w][u] == D[w][v])
        eq[(D[u][v] == diam, same)] += 1
    print('CB-637:', name, 'automorphisms', auts, '| equidistant-vertex counts (antipodal?, count):', dict(eq))
