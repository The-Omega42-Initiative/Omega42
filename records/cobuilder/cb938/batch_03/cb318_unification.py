# CB-318 unification bridge checks: donor gate covariance counts, G8 branch example, 3-torus control, F27 Singer cycle.
import json, math, itertools
from collections import deque
def ring(m):
    n = m*m
    def mul(u, v):
        a, b, c, d = u % m, u//m, v % m, v//m
        return (a*c+b*d) % m + m*((a*d+b*c+b*d) % m)
    def N(u): a, b = u % m, u//m; return (a*a+a*b-b*b) % m
    def bar(u): a, b = u % m, u//m; return (a+b) % m + m*((-b) % m)   # a+b*phi -> a+b-b*phi
    return n, mul, N, bar
out = {"gauge": []}
for m in (3, 9, 27):
    n, mul, N, bar = ring(m)
    PHI = m; PHIINV = [v for v in range(n) if mul(PHI, v) == 1][0]
    e = lambda u: 1 if N(u) % 3 == 2 else 0
    unit = lambda u: N(u) % 3 != 0
    def F(g, x, y):
        if g == 0 and e(x) and e(y): return (1, mul(PHIINV, x), mul(PHIINV, y))
        if g == 1 and unit(x) and unit(y) and not e(x) and not e(y): return (0, mul(PHI, x), mul(PHI, y))
        return (g, x, y)
    rots = [u for u in range(n) if N(u) == 1]
    inv_ok = E_ok = rot_ok = 0; refl_fail = 0; active = 0
    for g in (0, 1):
        for x in range(n):
            for y in range(n):
                o = F(g, x, y)
                inv_ok += F(*o) == (g, x, y)
                E_ok += 2*g + e(x) + e(y) == 2*o[0] + e(o[1]) + e(o[2])
                active += o != (g, x, y)
                r = F(g, bar(x), y); s = (o[0], bar(o[1]), o[2])
                refl_fail += r != s
    for u in rots:   # independent local rotations on each donor commute with the gate (sampled over all x,y for m<=9)
        if m > 9: break
        for g in (0, 1):
            for x in range(n):
                for y in range(0, n):
                    for w in (u, 1):
                        o = F(g, mul(u, x), mul(w, y)); p = F(g, x, y)
                        rot_ok += o == (p[0], mul(u, p[1]), mul(w, p[2]))
    out["gauge"].append({"m": m, "unitNormRotations": len(rots), "gateStates": 2*n*n, "involution": inv_ok, "Econserved": E_ok,
                         "active": active, "reflectionFailures_first_donor": refl_fail, "rotation_checks_ok": rot_ok})
# G8 example at depth 1 (encoding a+3b): donors are cells 0,1
n, mul, N, bar = ring(3)
e = lambda u: 1 if N(u) % 3 == 2 else 0
PHIINV = [v for v in range(9) if mul(3, v) == 1][0]
def gate(g, x):
    if g == 0 and e(x[0]) and e(x[1]): return 1, [mul(PHIINV, x[0]), mul(PHIINV, x[1])] + x[2:]
    return g, x
b1 = gate(0, [3, 3, 1, 1, 1, 1]); b2 = gate(0, [3, 1, 3, 1, 1, 1])
out["G8"] = {"branch1": b1, "branch2": b2, "E": [sum(e(v) for v in [3, 3, 1, 1, 1, 1]), 2*b1[0] + sum(e(v) for v in b1[1]), sum(e(v) for v in [3, 1, 3, 1, 1, 1]), 2*b2[0] + sum(e(v) for v in b2[1])],
             "schmidt_rank": 2 if (b1[0] != b2[0] and b1[1] != b2[1]) else 1, "entanglement_bits": 1.0}
# 3-torus (Z/m)^3 with +-basis moves
tor = []
for m in (3, 9, 27, 81):
    h = m // 2
    def td(a): a %= m; return min(a, m - a)
    # ball volumes by distance histogram from origin (torus L1 distance is sum of per-axis cyclic distances)
    per = [0]*(h+1)
    for a in range(m): per[td(a)] += 1
    hist = [0]*(3*h+1)
    for i, j, k in itertools.product(range(h+1), repeat=3): hist[i+j+k] += per[i]*per[j]*per[k]
    vol_ok = all(sum(hist[:r+1]) == (4*r**3 + 6*r**2 + 8*r + 3)//3 for r in range(h+1)) if m % 2 else None
    tor.append({"m": m, "n": m**3, "diameter": max(d for d in range(3*h+1) if hist[d]), "ball_formula_ok": vol_ok,
                "gap": 4*math.sin(math.pi/m)**2, "scaledGap": m*m*4*math.sin(math.pi/m)**2})
out["torus"] = tor
# F27 = F3[g]/(g^3-g+1): order of g
def mulpoly(p, q):
    r = [0]*5
    for i in range(3):
        for j in range(3): r[i+j] = (r[i+j] + p[i]*q[j]) % 3
    for d in (4, 3):   # g^3 = g - 1
        c = r[d]; r[d] = 0; r[d-2] = (r[d-2] + c) % 3; r[d-3] = (r[d-3] - c) % 3
    return r[:3]
p = [0, 1, 0]; k = 1
while p != [1, 0, 0]: p = mulpoly(p, [0, 1, 0]); k += 1
out["F27_order_of_g"] = k
print(json.dumps(out))
