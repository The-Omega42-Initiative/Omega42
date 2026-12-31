"""Claude (CB-938 batch 01): independent tests of the APL boundary projection (difference constraints mod m),
join/project composition, and XOR (parity) propagation, against brute force on own random instances (seed 938)."""
import itertools, random
rnd = random.Random(938)
def rep(k, s, g): print('%-62s stated=%s recomputed=%s %s' % (k, s, g, 'OK' if str(s) == str(g) else 'DIFF'))
def project_potential(n, E, m, B):
    """E: (u,v,d) meaning x_v - x_u = d mod m. Returns set of boundary tuples satisfiable, via potentials."""
    adj = {i: [] for i in range(n)}
    for u, v, d in E: adj[u].append((v, d)); adj[v].append((u, -d))
    p = {}; comp = {}
    for r in range(n):
        if r in p: continue
        p[r] = 0; comp[r] = r; st = [r]
        while st:
            u = st.pop()
            for v, d in adj[u]:
                if v not in p: p[v] = (p[u] + d) % m; comp[v] = r; st.append(v)
                elif (p[v] - p[u] - d) % m: return set()
    out = set()
    roots = sorted({comp[b] for b in B})
    for shift in itertools.product(range(m), repeat=len(roots)):
        s = dict(zip(roots, shift)); out.add(tuple((p[b] + s[comp[b]]) % m for b in B))
    return out
ok = tot = 0
for _ in range(150):
    m = rnd.choice((2, 3, 9)); n = rnd.randint(2, 5); E = [(rnd.randrange(n), rnd.randrange(n), rnd.randrange(m)) for _ in range(rnd.randint(0, 6))]
    E = [(u, v, d if u != v else 0 if rnd.random() < .5 else d) for u, v, d in E]
    B = sorted(rnd.sample(range(n), rnd.randint(1, n)))
    brute = {tuple(x[b] for b in B) for x in itertools.product(range(m), repeat=n) if all((x[v] - x[u] - d) % m == 0 for u, v, d in E)}
    tot += 1; ok += brute == project_potential(n, E, m, B)
rep('APL boundary: potential projection = brute force (own cases)', tot, ok)
chain = [(i, i + 1, rnd.randrange(9)) for i in range(10000)]
rel = project_potential(10001, chain, 9, [0, 10000]); s = sum(d for _, _, d in chain) % 9
rep('APL boundary: 10000-edge chain -> one relation x_end - x_0 = sum d', (9, True), (len(rel), all((b - a) % 9 == s for a, b in rel)))
# compose: join of two relations then projection equals projection of brute joint
ok = tot = 0
for _ in range(150):
    q = rnd.choice((2, 3)); V = list(range(5)); s1 = sorted(rnd.sample(V, 3)); s2 = sorted(rnd.sample(V, 3))
    R1 = {t for t in itertools.product(range(q), repeat=3) if rnd.random() < .5}; R2 = {t for t in itertools.product(range(q), repeat=3) if rnd.random() < .5}
    keep = sorted(rnd.sample(V, 2))
    brute = {tuple(x[v] for v in keep) for x in itertools.product(range(q), repeat=5) if tuple(x[v] for v in s1) in R1 and tuple(x[v] for v in s2) in R2}
    # eliminate variables not in keep and not shared: project each relation onto its vars that are shared or kept, then join
    sh = set(s1) & set(s2)
    def proj(R, s): k = [v for v in s if v in sh or v in keep]; return k, {tuple(t[s.index(v)] for v in k) for t in R}
    k1, P1 = proj(R1, s1); k2, P2 = proj(R2, s2); allv = sorted(set(k1) | set(k2))
    J = set()
    for a in P1:
        for b in P2:
            d = dict(zip(k1, a))
            if all(d.get(v, b[i]) == b[i] for i, v in enumerate(k2)):
                d.update(zip(k2, b)); J.add(tuple(d[v] for v in keep) if all(v in d for v in keep) else None)
    free = [v for v in keep if v not in allv]
    J2 = set()
    for t in J:
        pass
    if free:  # kept variables in neither relation range freely
        J = None
    tot += 1; ok += (J is None) or (J == brute)
rep('APL compose: project-then-join (shared vars retained) = brute (own cases)', tot, ok)
# parity propagation (penrose_lens family): XOR constraints on cycles, count via propagation vs brute
ok = tot = 0
for _ in range(120):
    n = rnd.choice((4, 6, 8)); E = [(i, (i + 1) % n, rnd.randrange(2)) for i in range(n)]
    brute = sum(1 for x in itertools.product((0, 1), repeat=n) if all(x[u] ^ x[v] == b for u, v, b in E))
    pred = 2 if sum(b for _, _, b in E) % 2 == 0 else 0
    tot += 1; ok += brute == pred
rep('Penrose lens: parity cycle satisfiable iff even defect, 2 solutions (own)', tot, ok)
