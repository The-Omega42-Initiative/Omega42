# CB-303 part II: reversible norm-exchange model on (x_0..x_5 in F9, g) with K3,3 (g=0) and prism (g=1).
# Own implementation from the record's text; cycle census per conserved E = g + sum e(x_i).
import json, itertools
from collections import Counter
MUL = [[0]*9 for _ in range(9)]
for u in range(9):
    for v in range(9):
        a, b, c, d = u % 3, u//3, v % 3, v//3
        MUL[u][v] = (a*c+b*d) % 3 + 3*((a*d+b*c+b*d) % 3)
PHI = 3; PHI2 = MUL[3][3]; PHIINV = [v for v in range(9) if MUL[PHI][v] == 1][0]
N = [((u % 3)**2 + (u % 3)*(u//3) - (u//3)**2) % 3 for u in range(9)]
e = [1 if N[u] == 2 else 0 for u in range(9)]
K33 = sorted((i, j) for i in (0, 1, 2) for j in (3, 4, 5))
PR = sorted([p for p in K33 if p not in ((0, 3), (1, 4))] + [(0, 1), (3, 4)])
G = [K33, PR]
def step(x, g):
    x = [MUL[PHI2][v] for v in x]
    for i, j in G[g]:
        if x[i] and x[j] and N[x[i]] != N[x[j]]:
            if N[x[i]] == 1: x[i], x[j] = MUL[PHI][x[i]], MUL[PHIINV][x[j]]
            else: x[i], x[j] = MUL[PHIINV][x[i]], MUL[PHI][x[j]]
    sw = 0
    if x[0] and e[x[0]] != g:
        x[0] = MUL[PHI][x[0]] if e[x[0]] == 0 else MUL[PHIINV][x[0]]
        g ^= 1; sw = 1
    return x, g, sw
NS = 2*9**6
def enc(x, g):
    r = g
    for v in x: r = r*9 + v
    return r
succ = [0]*NS; swf = bytearray(NS); E = bytearray(NS)
for g in (0, 1):
    for x in itertools.product(range(9), repeat=6):
        s = enc(x, g); y, h, sw = step(list(x), g)
        succ[s] = enc(y, h); swf[s] = sw; E[s] = g + sum(e[v] for v in x)
        assert E[s] == h + sum(e[v] for v in y)
assert len(set(succ)) == NS
seen = bytearray(NS); sec = {}
for s in range(NS):
    if seen[s]: continue
    t, L, sws = s, 0, 0
    while not seen[t]:
        seen[t] = 1; sws += swf[t]; t = succ[t]; L += 1
    d = sec.setdefault(E[s], Counter())
    d["states"] += L; d["cycles"] += 1; d["longest"] = max(d["longest"], L); d["switchSteps"] += sws; d["switchCycles"] += sws > 0
print(json.dumps([dict(sec[k]) for k in sorted(sec)]))
