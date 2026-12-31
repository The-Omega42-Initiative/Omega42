# CB-298 checks: rank census of 2x2 [p;x] over F9, sign classes of D, coefficient recovery,
# and the K3,3 vs prism witness (law x' = p + (1+S)x over F9, encoding a+3b).
import json
from collections import Counter
ADD = [[0]*9 for _ in range(9)]; MUL = [[0]*9 for _ in range(9)]; NEG = [0]*9
for u in range(9):
    for v in range(9):
        a, b, c, d = u % 3, u//3, v % 3, v//3
        ADD[u][v] = (a+c) % 3 + 3*((b+d) % 3); MUL[u][v] = (a*c+b*d) % 3 + 3*((a*d+b*c+b*d) % 3)
    NEG[u] = (-(u % 3)) % 3 + 3*((-(u//3)) % 3)
SUB = lambda u, v: ADD[u][NEG[v]]
INV = {u: v for u in range(1, 9) for v in range(1, 9) if MUL[u][v] == 1}
rank = Counter(); dcls = Counter()
for p1 in range(9):
    for p2 in range(9):
        for x1 in range(9):
            for x2 in range(9):
                D = SUB(MUL[p1][x2], MUL[p2][x1])
                if D: rank[2] += 1; dcls[min(D, NEG[D])] += 1
                elif (p1, p2, x1, x2) == (0, 0, 0, 0): rank[0] += 1
                else: rank[1] += 1
# recovery: rank-2 states (columns (p1,x1),(p2,x2)) and coefficient a: y_j = p_j + a x_j; recover a=(y_j-p_j)/x_j
ok = 0; amb = 0
for p1 in range(9):
    for p2 in range(9):
        for x1 in range(9):
            for x2 in range(9):
                D = SUB(MUL[p1][x2], MUL[p2][x1])
                for a in range(9):
                    y = [ADD[p][MUL[a][x]] for p, x in ((p1, x1), (p2, x2))]
                    if D:
                        rec = {MUL[SUB(yj, pj)][INV[xj]] for yj, pj, xj in zip(y, (p1, p2), (x1, x2)) if xj}
                        ok += rec == {a}
                    if x1 == 0 and x2 == 0: amb += 1
# witness
K33 = [(i, j) for i in (0, 1, 2) for j in (3, 4, 5)]
prism = [e for e in K33 if e not in ((0, 3), (1, 4))] + [(0, 1), (3, 4)]
def nbr(E):
    nb = [[] for _ in range(6)]
    for i, j in E: nb[i].append(j); nb[j].append(i)
    return nb
def ret(E, s0, cap):
    nb = nbr(E); p, x = s0[:6], s0[6:]; P, X = p, x
    for t in range(1, cap+1):
        y = []
        for i in range(6):
            S = 0
            for j in nb[i]: S = ADD[S][X[j]]
            y.append(ADD[P[i]][MUL[ADD[1][S]][X[i]]])
        P, X = X, y
        if P == p and X == x: return t
    return None
w = [2, 4, 2, 3, 5, 0, 4, 0, 2, 5, 6, 4]
out = {"rank": dict(rank), "D_sign_classes": sorted(dcls.values()), "recovered": ok, "zero_row_cases": amb,
       "K33_return": ret(K33, w, 2000), "prism_return_within_100000": ret(prism, w, 100000)}
print(json.dumps(out))
