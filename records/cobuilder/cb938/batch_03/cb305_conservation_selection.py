# CB-305: twin-pair census over all 32768 labeled six-vertex graphs with explicit non-twin witnesses
# (one step of y = p + (1+S)x over F9 from p=0, checking D=0 and D'^2 != 0), and charge counts on Z[phi]/3^k.
import json, itertools
ADD = [[0]*9 for _ in range(9)]; MUL = [[0]*9 for _ in range(9)]; NEG = [0]*9
for u in range(9):
    for v in range(9):
        a, b, c, d = u % 3, u//3, v % 3, v//3
        ADD[u][v] = (a+c) % 3 + 3*((b+d) % 3); MUL[u][v] = (a*c+b*d) % 3 + 3*((a*d+b*c+b*d) % 3)
    NEG[u] = (-(u % 3)) % 3 + 3*((-(u//3)) % 3)
PAIRS = list(itertools.combinations(range(6), 2))
graphs = pairs = twins = nontw = wit = 0
for g in range(1 << 15):
    nb = [set() for _ in range(6)]
    for k, (i, j) in enumerate(PAIRS):
        if g >> k & 1: nb[i].add(j); nb[j].add(i)
    graphs += 1
    for i, j in PAIRS:
        pairs += 1
        if nb[i] == nb[j]: twins += 1; continue
        nontw += 1
        x = [0]*6
        if j in nb[i]: x[i], x[j] = 1, 2
        else:
            k = next(iter(nb[i] ^ nb[j])); x[i] = x[j] = x[k] = 1
        S = [0]*6
        for u in range(6):
            for v in nb[u]: S[u] = ADD[S[u]][x[v]]
        y = [MUL[ADD[1][S[u]]][x[u]] for u in range(6)]  # p = 0
        D1 = ADD[MUL[x[i]][y[j]]][NEG[MUL[x[j]][y[i]]]]
        wit += MUL[D1][D1] != 0
def charges(k):
    m = 3**k; c = [0, 0]; units = 0
    for a in range(m):
        for b in range(m):
            n3 = (a*a + a*b - b*b) % 3
            c[1 if n3 == 2 else 0] += 1; units += n3 != 0
    return {"m": m, "states": m*m, "charges": c, "units": units}
print(json.dumps({"graphs": graphs, "pairs": pairs, "twins": twins, "nonTwins": nontw, "witness": wit, "rings": [charges(k) for k in (1, 2, 3, 4)]}))
