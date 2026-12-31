# Own twin-quotient solver for the network law x_i(t+1)=x_i(t-1)+(1+S_i(t))x_i(t) over F9=Z[phi]/3
# on complete bipartite K(m,n). Used for cb297/cb299/cb300 statements. Standard library only.
import json, sys
from math import gcd
from collections import Counter
def lcm(a, b): return a*b // gcd(a, b)
ADD = [[0]*9 for _ in range(9)]; MUL = [[0]*9 for _ in range(9)]
for u in range(9):
    for v in range(9):
        a, b, c, d = u % 3, u//3, v % 3, v//3
        ADD[u][v] = (a+c) % 3 + 3*((b+d) % 3)
        MUL[u][v] = (a*c+b*d) % 3 + 3*((a*d+b*c+b*d) % 3)
ONE = 1
def step(s):
    xp, yp, x, y = s
    return (x, y, ADD[xp][MUL[ADD[ONE][y]][x]], ADD[yp][MUL[ADD[ONE][x]][y]])
def matmul(P, Q):  # 2x2 over F9
    return [[ADD[MUL[P[i][0]][Q[0][j]]][MUL[P[i][1]][Q[1][j]]] for j in range(2)] for i in range(2)]
def Mx(a): return [[0, 1], [1, a]]
def apply(Mt, v): return (ADD[MUL[Mt[0][0]][v[0]]][MUL[Mt[0][1]][v[1]]], ADD[MUL[Mt[1][0]][v[0]]][MUL[Mt[1][1]][v[1]]])
def periods(Mt):
    c = Counter()
    for p in range(9):
        for x in range(9):
            v0 = (p, x); v = apply(Mt, v0); d = 1
            while v != v0: v = apply(Mt, v); d += 1
            c[d] += 1
    return c
def mat_order(Mt):
    I = [[1, 0], [0, 1]]; P = Mt; d = 1
    while P != I: P = matmul(P, Mt); d += 1
    return d
# quotient cycles
seen = set(); orbits = []
for s0 in [(a, b, c, d) for a in range(9) for b in range(9) for c in range(9) for d in range(9)]:
    if s0 in seen: continue
    seq = []; s = s0
    while True:
        seen.add(s); seq.append(s); s = step(s)
        if s == s0: break
    B = [[1, 0], [0, 1]]; C = [[1, 0], [0, 1]]
    for (xp, yp, x, y) in seq:   # matrix acting at this step: A cells use 1+Y, B cells use 1+X
        B = matmul(Mx(ADD[1][y]), B); C = matmul(Mx(ADD[1][x]), C)
    orbits.append({"L": len(seq), "B": B, "C": C, "pB": periods(B), "pC": periods(C), "oB": mat_order(B), "oC": mat_order(C)})
def conv(d1, d2):
    r = Counter()
    for a, x in d1.items():
        for b, y in d2.items(): r[lcm(a, b)] += x*y
    return r
def full(m, n):
    """Return Counter: cycle length -> number of cycles, for K(m,n)."""
    cyc = Counter()
    for o in orbits:
        dist = Counter({1: 1})
        for _ in range(m-1): dist = conv(dist, o["pB"])
        for _ in range(n-1): dist = conv(dist, o["pC"])
        for d, c in dist.items():
            assert c % d == 0
            cyc[o["L"]*d] += c // d
    return cyc
def dr(x): return 1 + (x - 1) % 9
if __name__ == "__main__":
    out = {"quotient_cycles": len(orbits), "quotient_max": max(o["L"] for o in orbits),
           "max_L_lcm": max(o["L"]*lcm(o["oB"], o["oC"]) for o in orbits),
           "orbits_reaching_1320": [{"L": o["L"], "B": o["B"], "C": o["C"], "oB": o["oB"], "oC": o["oC"], "fixedB": o["pB"][1]} for o in orbits if o["L"]*lcm(o["oB"], o["oC"]) == 1320]}
    table = {}
    for (m, n) in [(1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3), (1, 5), (2, 4)]:
        c = full(m, n)
        st = sum(L*k for L, k in c.items()); assert st == 9**(2*(m+n))
        table[f"K({m},{n})"] = {"states": st, "cycles": sum(c.values()), "longest": max(c), "ge1000": sum(k for L, k in c.items() if L >= 1000)}
    out["cb297_table"] = table
    # cb299: C_N and fixed points for all ordered splits N=3..12
    ok = True; nsplit = 0
    for N in range(3, 13):
        r = N - 2
        for m in range(1, N):
            c = full(m, N-m); nsplit += 1
            ok &= c[1320] == 2*(81**r - 9**r)//3 and c[1] == 1 + 9**r and max(c) == 1320
    out["cb299_CN_and_fixed_all_splits"] = {"splits": nsplit, "all_match": ok}
    c33 = full(3, 3)
    sw = [0]*9; cw = [0]*9
    for L, k in c33.items(): sw[dr(L)-1] += L*k; cw[dr(L)-1] += k
    out["cb299_K33_state_weighted"] = [str(v) for v in sw]
    out["cb299_K33_cycle_weighted"] = [str(v) for v in cw]
    out["cb299_K33_369_state_pct"] = 100*(sw[2]+sw[5]+sw[8])/9**12
    out["cb299_K33_369_cycle_pct"] = 100*(cw[2]+cw[5]+cw[8])/sum(cw)
    # cb300: limits and six-cell shares
    bal = [0]*9; star = [0]*9
    for o in orbits:
        bal[dr(o["L"]*lcm(o["oB"], o["oC"]))-1] += o["L"]
        star[dr(o["L"]*o["oC"])-1] += o["L"]
    out["cb300_balanced_limit"] = bal; out["cb300_star_limit"] = star
    shares = []
    for (m, n) in [(1, 5), (2, 4), (3, 3)]:
        c = full(m, n); s3 = sum(L*k for L, k in c.items() if dr(L) == 3); c3 = sum(k for L, k in c.items() if dr(L) == 3)
        shares.append({"m": m, "n": n, "root3": str(s3), "pct": 100*s3/9**12, "cyclePct": 100*c3/sum(c.values())})
    out["cb300_six_cell_shares"] = shares
    print(json.dumps(out))
