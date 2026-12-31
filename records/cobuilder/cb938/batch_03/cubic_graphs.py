# Six-vertex cubic graph series: cb301 curvature, cb307 triangle exchange census, cb309/cb310
# reduced accessibility components, cb318 T=(Forman+18)/9. Own implementation, standard library.
import json, itertools
from collections import Counter, deque
PAIRS = list(itertools.combinations(range(6), 2)); IDX = {p: i for i, p in enumerate(PAIRS)}
def mask(E): return sum(1 << IDX[tuple(sorted(e))] for e in E)
def edges(g): return [PAIRS[i] for i in range(15) if g >> i & 1]
def nbrs(g):
    nb = [set() for _ in range(6)]
    for i, j in edges(g): nb[i].add(j); nb[j].add(i)
    return nb
def tri(g):
    nb = nbrs(g); return sum(1 for a, b, c in itertools.combinations(range(6), 3) if b in nb[a] and c in nb[a] and c in nb[b])
def dist(g):
    nb = nbrs(g); D = []
    for s in range(6):
        d = [None]*6; d[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in nb[u]:
                if d[v] is None: d[v] = d[u]+1; q.append(v)
        D.append(d)
    return D
def forman_aug(g):
    nb = nbrs(g); return [4 - len(nb[u]) - len(nb[v]) + 3*len(nb[u] & nb[v]) for u, v in edges(g)]
def ollivier_num(g):  # 3*kappa, kappa = 1 - W1 for uniform (non-lazy) neighbor measures, degree 3
    nb = nbrs(g); D = dist(g); out = []
    for u, v in edges(g):
        A, B = sorted(nb[u]), sorted(nb[v])
        w = min(sum(D[a][b] for a, b in zip(A, perm)) for perm in itertools.permutations(B))
        out.append(3 - w)
    return out
cubic = [g for g in range(1 << 15) if all(len(s) == 3 for s in nbrs(g))]
K33 = mask([(i, j) for i in (0, 1, 2) for j in (3, 4, 5)])
PR = mask([e for e in edges(K33) if e not in ((0, 3), (1, 4))] + [(0, 1), (3, 4)])
res = {}
res["cb301"] = []
for g in (K33, PR):
    D = dist(g)
    res["cb301"].append({"mask": g, "triangles": tri(g), "distSum": sum(D[i][j] for i, j in PAIRS),
                         "distHist": dict(Counter(D[i][j] for i, j in PAIRS)), "forman": forman_aug(g),
                         "formanPlain": [4 - 3 - 3]*9, "ollivierNumerators": ollivier_num(g)})
res["cb301"].append({"changed_pairs": [[PAIRS[k], dist(K33)[PAIRS[k][0]][PAIRS[k][1]], dist(PR)[PAIRS[k][0]][PAIRS[k][1]]] for k in range(15) if dist(K33)[PAIRS[k][0]][PAIRS[k][1]] != dist(PR)[PAIRS[k][0]][PAIRS[k][1]]]})
T = {g: tri(g) for g in cubic}
res["cubic"] = {"count": len(cubic), "byT": dict(Counter(T.values())), "T_equals_(Forman+18)/9_all": all(sum(forman_aug(g)) + 18 == 9*T[g] for g in cubic), "K33_mask": K33}
# proposals: 4-set, unordered pair of its 3 perfect matchings
props = []
for Q in itertools.combinations(range(6), 4):
    a, b, c, d = Q
    Ms = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
    for M1, M2 in itertools.combinations(Ms, 2): props.append((Q, M1, M2))
assert len(props) == 45
def apply(g, pr):
    Q, M1, M2 = pr
    has = lambda M: all(g >> IDX[e] & 1 for e in M)
    no = lambda M: not any(g >> IDX[e] & 1 for e in M)
    if has(M1) and no(M2): src, dst = M1, M2
    elif has(M2) and no(M1): src, dst = M2, M1
    else: return None
    h = g
    for e in src: h &= ~(1 << IDX[e])
    for e in dst: h |= 1 << IDX[e]
    return h
dh = Counter()
for g in cubic:
    for pr in props:
        h = apply(g, pr)
        if h is not None: dh[T[h] - T[g]] += 1
res["cb307"] = {"delta_hist": dict(dh), "valid": sum(dh.values())}
# per-cell value classes over F9: zero 1 value, charge0 (positive norm) 4, charge1 (negative) 4
acc = Counter()
for g in cubic:
    for pr in props:
        h = apply(g, pr)
        if h is None: continue
        dl = T[h] - T[g]
        acc[dl] += {0: 81, 2: 16, -2: 16}[dl]  # delta0 any 9x9 donors; +2 both charge1; -2 both nonzero charge0
res["cb307"]["acceptance"] = dict(acc)
def coef(poly_pow, e):  # [z^e](5+4z)^6
    from math import comb
    return comb(6, e)*5**(6-e)*4**e if 0 <= e <= 6 else 0
tab = []
for e in range(9):
    bi, pr = 10*coef(6, e), 60*coef(6, e-2)
    tab.append({"e": e, "bipartite": bi, "prism": pr, "total": bi+pr})
res["cb307"]["sectors"] = tab; res["cb307"]["Ztotal"] = sum(t["total"] for t in tab)
# reduced accessibility (cb309 fixed donors = two smallest of the 4-set; cb310 any of the 6 pairs)
def components(donor_rule):
    states = [(g, t) for g in cubic for t in itertools.product((0, 1, 2), repeat=6)]
    parent = {s: s for s in states}
    def find(s):
        while parent[s] != s: parent[s] = parent[parent[s]]; s = parent[s]
        return s
    for (g, t) in states:
        for pr in props:
            h = apply(g, pr)
            if h is None: continue
            dl = T[h] - T[g]
            for (i, j) in donor_rule(pr[0]):
                if dl == 0: u = t
                elif dl == 2 and t[i] == 2 and t[j] == 2: u = tuple(1 if k in (i, j) else t[k] for k in range(6))
                elif dl == -2 and t[i] == 1 and t[j] == 1: u = tuple(2 if k in (i, j) else t[k] for k in range(6))
                else: continue
                a, b = find((g, t)), find((h, u))
                if a != b: parent[a] = b
    comps = {}
    for s in states: comps.setdefault(find(s), []).append(s)
    return list(comps.values())
def summarize(comps, ex):
    tot = {"reduced": 0, "full": 0, "largest": 0, "largestFull": 0, "fullIndepPhase": 0, "largestIndepPhase": 0}
    sec = {}
    exsize = None
    for C in comps:
        g0, t0 = C[0]; s = sum(1 for v in t0 if v); E = T[g0] + sum(1 for v in t0 if v == 2); L = len(C)
        nfull = 4**(s-1) if s else 1; fsize = 4*L if s else L
        mixed = len({T[g] for g, _ in C}) == 2
        d = sec.setdefault(E, Counter())
        d["reducedStates"] += L; d["components"] += 1; d["fullStates"] += L*4**s; d["fullComponents"] += nfull
        d["largest"] = max(d["largest"], L); d["largestFull"] = max(d["largestFull"], fsize)
        if mixed: d["mixedComponents"] += 1; d["fullMixedComponents"] += nfull; d["bothStates"] += L; d["fullBothStates"] += L*4**s
        tot["reduced"] += 1; tot["full"] += nfull; tot["largest"] = max(tot["largest"], L); tot["largestFull"] = max(tot["largestFull"], fsize)
        tot["largestIndepPhase"] = max(tot["largestIndepPhase"], L*4**s)
        if ex in C: exsize = L
    return tot, {e: dict(sec[e]) for e in sorted(sec)}, exsize
ex = (K33, (2, 0, 0, 2, 0, 0))
c309 = components(lambda Q: [(Q[0], Q[1])])
res["cb309"] = dict(zip(("totals", "sectors", "example_component_size"), summarize(c309, ex)))
c310 = components(lambda Q: list(itertools.combinations(Q, 2)))
res["cb310"] = dict(zip(("totals", "sectors", "example_component_size"), summarize(c310, ex)))
# cb310 classification: for each (support pattern, E) group compare component sizes with formula
from math import comb
bad = 0; groups = 0
grp = {}
for C in c310:
    g0, t0 = C[0]; sup = tuple(1 if v else 0 for v in t0); E = T[g0] + sum(1 for v in t0 if v == 2)
    grp.setdefault((sup, E), []).append(len(C))
for (sup, E), sizes in grp.items():
    k = sum(sup)
    groups += 1
    if E <= 1 and E <= k: exp = [1]*(10*comb(k, E))
    elif 2 <= E <= k: exp = [10*comb(k, E) + 60*comb(k, E-2)]
    else: exp = [60]*comb(k, E-2)
    bad += sorted(sizes) != sorted(exp)
res["cb310"]["classification"] = {"nonempty_support_groups": groups, "mismatches": bad}
print(json.dumps(res))
