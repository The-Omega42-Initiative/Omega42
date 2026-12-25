"""CB-885 (R109): which disclinations admit a compact rest state?
Graph: k quadrants Q_m = {(x, y): x, y >= 0}, m = 0..k-1, glued so that (m, 0, y) = (m + 1, y, 0); the apex has degree k,
every other vertex degree 4 (k = 4 is the flat square lattice, k = 3 a positive cone, k >= 5 a saddle).
Necessary condition for a nonzero state at rest with nonzero couplings on every edge: every empty vertex next to the
support S has at least two neighbours in S (a lone support neighbour v gives b_u' = +-w b_v^r != 0).
SAT search: S inside the ball of radius R about the apex, nonempty, condition imposed on the ball of radius R + 1.
Controls: the diamond of CB-884 with trees at its gates is satisfiable; a path is not.
Pocket: the square lattice with a diamond bubble X, W attached to two lattice vertices Y, Z (its gates) is satisfiable
with S = {X, W}: the condition can be met by a pocket joined through doubly covered gates, not by a point defect.
"""
import sys, itertools
from pysat.solvers import Glucose4
def build(k, R):
    def canon(m, x, y):
        m %= k
        if x == 0 and y == 0: return ('O',)
        if x == 0: return canon(m + 1, y, 0)
        return (m, x, y)
    V = {}; adj = {}
    for m in range(k):
        for x in range(R + 3):
            for y in range(R + 3):
                if x + y > R + 2: continue
                v = canon(m, x, y); V.setdefault(v, (m, x, y))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if x + dx < 0 or y + dy < 0: continue
                    w = canon(m, x + dx, y + dy)
                    adj.setdefault(v, set()).add(w); adj.setdefault(w, set()).add(v)
    dist = {('O',): 0}; fr = [('O',)]
    while fr:
        nf = []
        for v in fr:
            for w in adj[v]:
                if w not in dist: dist[w] = dist[v] + 1; nf.append(w)
        fr = nf
    return adj, dist
def search(k, R):
    adj, dist = build(k, R)
    inner = [v for v in dist if dist[v] <= R]; outer = [v for v in dist if dist[v] <= R + 1]
    idx = {v: i + 1 for i, v in enumerate(inner)}
    s = Glucose4(); s.add_clause([idx[v] for v in inner])
    assert len(adj[('O',)]) == k
    for u in outer:
        su = [idx[u]] if u in idx else []
        nb = [w for w in adj[u] if w in idx]
        for v in nb:
            s.add_clause(su + [-idx[v]] + [idx[w] for w in nb if w != v])
    if s.solve():
        model = set(x for x in s.get_model() if x > 0)
        S = [v for v in inner if idx[v] in model]; return S
    return None
def sat_on(adj, inner, outer):
    idx = {v: i + 1 for i, v in enumerate(inner)}; s = Glucose4(); s.add_clause([idx[v] for v in inner])
    for u in outer:
        su = [idx[u]] if u in idx else []; nb = [w for w in adj[u] if w in idx]
        for v in nb: s.add_clause(su + [-idx[v]] + [idx[w] for w in nb if w != v])
    if not s.solve(): return None
    m = set(x for x in s.get_model() if x > 0); return [v for v in inner if idx[v] in m]
adj = {'X': {'Y', 'Z'}, 'W': {'Y', 'Z'}, 'Y': {'X', 'W', 't1'}, 'Z': {'X', 'W', 't2'}, 't1': {'Y', 't3'}, 't2': {'Z'}, 't3': {'t1'}}
print('control diamond with trees: %s' % ('satisfiable' if sat_on(adj, list(adj), list(adj)) else 'UNSAT'))
adj2 = {0: {1}, 1: {0, 2}, 2: {1, 3}, 3: {2}}
print('control path, S in {1, 2}: %s' % ('satisfiable' if sat_on(adj2, [1, 2], [0, 1, 2, 3]) else 'UNSAT'))
n = 7; L = {}
for x in range(n):
    for y in range(n):
        for dx, dy in ((1, 0), (0, 1)):
            if x + dx < n and y + dy < n:
                L.setdefault((x, y), set()).add((x + dx, y + dy)); L.setdefault((x + dx, y + dy), set()).add((x, y))
Y, Z = (3, 3), (3, 4)
L['X'] = {Y, Z}; L['W'] = {Y, Z}; L[Y] |= {'X', 'W'}; L[Z] |= {'X', 'W'}
inner = ['X', 'W'] + [v for v in L if v not in ('X', 'W') and 1 <= v[0] <= 5 and 1 <= v[1] <= 5]
S = sat_on(L, inner, list(L))
print('pocket: square lattice with a diamond bubble at gates (3, 3), (3, 4): %s' % (sorted(S, key=str) if S else 'UNSAT'))
for k in (3, 4, 5, 6, 7, 8):
    for R in (1, 2, 3, 4, 5, 6):
        S = search(k, R)
        if S is not None:
            print('k=%d R=%d: support of size %d found, e.g. %s' % (k, R, len(S), sorted(S, key=str)[:8]), flush=True); break
    else:
        print('k=%d: no admissible finite support up to radius 6' % k, flush=True)
