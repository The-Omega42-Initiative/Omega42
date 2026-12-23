#!/usr/bin/env python3
"""CB-776: independent qualification of ChatGPT's OmegaMOLECULAR X (PR #89, head d9c56f62).

Written from the paper's specification, not from the author's code. (1) The minimax barrier H is computed two ways: a
threshold search (the least theta for which the vertices with value <= theta connect s to t) and a minimax Dijkstra
with ties by vertex index. (2) The 300-case benchmark is replayed. (3) Sensitivity to the tie rule of the optimistic
path. (4) Offline bounds on the fewest exact queries ANY policy needs, from the true values: an upper certificate needs
a path whose upper bounds are all <= H(F); a lower certificate needs a vertex cut of values >= H(F); the optimum lies
between max(path, cut) and path + cut. (5) Held-out topologies. Standard library only.
Run: python3 claude_cb776_molecular_x_check.py"""
import sys, random
from collections import deque
res = []
def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))

def ring81():
    A = [set() for _ in range(81)]
    for i in range(81):
        for j in ((i + 1) % 81, (i + 9) % 81): A[i].add(j); A[j].add(i)
    return [sorted(a) for a in A]

def H_threshold(A, x, s, t):
    for th in sorted(set(x)):
        if x[s] > th or x[t] > th: continue
        seen = {s}; q = deque([s])
        while q:
            u = q.popleft()
            for v in A[u]:
                if v not in seen and x[v] <= th: seen.add(v); q.append(v)
        if t in seen: return th
    raise AssertionError

def H_path(A, x, s, t, tie='index'):
    """minimax Dijkstra; tie='index' breaks ties by vertex index, tie='hops' prefers fewer hops, tie='reverse' by -index"""
    n = len(A); INF = float('inf'); d = [INF] * n; hop = [INF] * n; par = [None] * n; done = [False] * n
    d[s] = x[s]; hop[s] = 0
    key = {'index': lambda i: (d[i], i), 'hops': lambda i: (d[i], hop[i], i), 'reverse': lambda i: (d[i], -i)}[tie]
    while True:
        u = min((i for i in range(n) if not done[i] and d[i] < INF), key=key)
        if u == t:
            p = [u]
            while par[p[-1]] is not None: p.append(par[p[-1]])
            return d[t], p[::-1]
        done[u] = True
        for v in A[u]:
            nv = max(d[u], x[v])
            if not done[v] and (nv < d[v] or (tie == 'hops' and nv == d[v] and hop[u] + 1 < hop[v])):
                d[v] = nv; hop[v] = hop[u] + 1; par[v] = u

def lcg_cases(n, seed):
    for _ in range(n):
        f = []
        for _ in range(81):
            seed = (1664525 * seed + 1013904223) & 0xffffffff; f.append(seed % 101)
        f[0] = f[40] = 0
        yield f

def run(A, f, policy, s, t, tie='index', width=9):
    l = [v // width * width for v in f]; u = [v + width - 1 for v in l]; q = 0
    while True:
        lo, hi = H_path(A, l, s, t)[0], H_path(A, u, s, t)[0]
        if lo == hi: return q, lo
        if policy == 'first-overlap':
            i = next(i for i in range(len(f)) if l[i] != u[i] and l[i] <= hi and u[i] >= lo)
        else:
            path = H_path(A, l, s, t, tie)[1]
            i = next(i for i in path if l[i] != u[i] and u[i] > lo)    # the progress lemma guarantees one exists
        l[i] = u[i] = f[i]; q += 1

def maxflow_cut(A, cap, s, t):
    """minimum vertex cut separating s from t (s, t may be cut), vertex capacities cap (None = uncuttable)"""
    n = len(A); BIG = 10 ** 6; S, T = 2 * n, 2 * n + 1; g = {}
    def add(a, b, c): g.setdefault(a, {}); g.setdefault(b, {}); g[a][b] = g[a].get(b, 0) + c; g[b].setdefault(a, 0)
    for v in range(n): add(2 * v, 2 * v + 1, BIG if cap[v] is None else cap[v])
    for v in range(n):
        for w in A[v]: add(2 * v + 1, 2 * w, BIG)
    add(S, 2 * s, BIG); add(2 * t + 1, T, BIG); flow = 0
    while True:
        par = {S: None}; q = deque([S])
        while q and T not in par:
            a = q.popleft()
            for b, c in g[a].items():
                if c > 0 and b not in par: par[b] = a; q.append(b)
        if T not in par: return flow
        b, m = T, BIG
        while par[b] is not None: m = min(m, g[par[b]][b]); b = par[b]
        b = T
        while par[b] is not None: g[par[b]][b] -= m; g[b][par[b]] += m; b = par[b]
        flow += m

def offline_bounds(A, f, s, t, width=9):
    l = [v // width * width for v in f]; u = [v + width - 1 for v in l]; h = H_threshold(A, f, s, t)
    # upper certificate: a path whose vertices all end with upper bound <= h; cost 1 per vertex with u > h (needs f <= h)
    INF = float('inf'); w = [0 if u[v] <= h else (1 if f[v] <= h else INF) for v in range(len(f))]
    dist = [INF] * len(f); dist[s] = w[s]; q = [(w[s], s)]; import heapq
    while q:
        c, a = heapq.heappop(q)
        if c > dist[a]: continue
        for b in A[a]:
            if c + w[b] < dist[b]: dist[b] = c + w[b]; heapq.heappush(q, (dist[b], b))
    up = dist[t]
    # lower certificate: a vertex cut where every vertex ends with lower bound >= h; cost 1 per vertex with l < h (needs f >= h)
    cap = [0 if l[v] >= h else (1 if f[v] >= h else None) for v in range(len(f))]
    lo = 0 if h == 0 or l[s] >= h or l[t] >= h else maxflow_cut(A, cap, s, t)
    return max(up, lo), up + lo

A = ring81()
c100, c200 = list(lcg_cases(100, 42)), list(lcg_cases(200, 20261222))
check('the minimax barrier by threshold search equals minimax Dijkstra on all 300 true fields',
      all(H_threshold(A, f, 0, 40) == H_path(A, f, 0, 40)[0] for f in c100 + c200))
fo = [run(A, f, 'first-overlap', 0, 40)[0] for f in c100 + c200]
op = [run(A, f, 'optimistic', 0, 40)[0] for f in c100 + c200]
check('replay: first-overlap 522 + 1082 = 1604 exact queries on the 300 cases', (sum(fo[:100]), sum(fo[100:]), sum(fo)) == (522, 1082, 1604), (sum(fo[:100]), sum(fo[100:])))
check('replay: optimistic-path-first 223 + 431 = 654; 950 fewer, 59.23% reduction', (sum(op[:100]), sum(op[100:]), sum(op)) == (223, 431, 654) and round(100 * (1604 - 654) / 1604, 2) == 59.23, (sum(op[:100]), sum(op[100:])))
check('replay: maxima 12/7 on the first 100 and 13/8 on the next 200', (max(fo[:100]), max(op[:100]), max(fo[100:]), max(op[100:])) == (12, 7, 13, 8))
check('every certified value equals H(F)', all(run(A, f, 'optimistic', 0, 40)[1] == H_threshold(A, f, 0, 40) for f in c100 + c200))
tiesens = {tie: sum(run(A, f, 'optimistic', 0, 40, tie)[0] for f in c100 + c200) for tie in ('index', 'hops', 'reverse')}
check('CHALLENGE (tie rule): the optimistic policy is robust to the choice among minimax paths (within 10% of 654)',
      max(tiesens.values()) <= 1.1 * 654 and min(tiesens.values()) >= 0.9 * 654, tiesens)
ob = [offline_bounds(A, f, 0, 40) for f in c100 + c200]
lb, ub = sum(x for x, _ in ob), sum(y for _, y in ob)
check('CHALLENGE (optimality): offline, ANY policy needs at least %d exact queries on the 300 cases; the optimum is at most %d' % (lb, ub),
      lb <= 654 and all(x <= q for (x, _), q in zip(ob, op)), (lb, ub, 654))
def run_exact_ends(f, policy):
    g = list(f); l = [v // 9 * 9 for v in g]; u = [v + 8 for v in l]; l[0] = u[0] = l[40] = u[40] = 0; q = 0
    while True:
        lo, hi = H_path(A, l, 0, 40)[0], H_path(A, u, 0, 40)[0]
        if lo == hi: return q
        if policy == 'first-overlap': i = next(i for i in range(81) if l[i] != u[i] and l[i] <= hi and u[i] >= lo)
        else: i = next(i for i in H_path(A, l, 0, 40)[1] if l[i] != u[i] and u[i] > lo)
        l[i] = u[i] = g[i]; q += 1
check('CHALLENGE (endpoints): H(F) >= 8 in all 300 cases, so the coarse endpoint bounds never cost a query; exact endpoints give the same 1604 / 654',
      all(H_threshold(A, f, 0, 40) >= 8 for f in c100 + c200) and sum(run_exact_ends(f, 'first-overlap') for f in c100 + c200) == 1604
      and sum(run_exact_ends(f, 'optimistic') for f in c100 + c200) == 654)
# held-out topologies: random 4-regular-like graphs and a 9x9 grid, same field generator and bounds
random.seed(20261223)
def rand_graph(n, deg):
    A = [set() for _ in range(n)]
    for i in range(n): A[i].add((i + 1) % n); A[(i + 1) % n].add(i)
    while sum(len(a) for a in A) < n * deg:
        i, j = random.sample(range(n), 2); A[i].add(j); A[j].add(i)
    return [sorted(a) for a in A]
grid = [[w for w in ((v - 9) if v >= 9 else None, (v + 9) if v < 72 else None, (v - 1) if v % 9 else None, (v + 1) if v % 9 < 8 else None) if w is not None] for v in range(81)]
held = {}
for name, G in (('random degree ~4', rand_graph(81, 4)), ('9x9 grid', grid)):
    a = b = 0
    for f in lcg_cases(100, 7):
        a += run(G, f, 'first-overlap', 0, 40)[0]; b += run(G, f, 'optimistic', 0, 40)[0]
    held[name] = (a, b, round(100 * (a - b) / a, 1))
check('HELD-OUT: the reduction persists on two unseen topologies (100 cases each)', all(v[1] < v[0] for v in held.values()), held)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
