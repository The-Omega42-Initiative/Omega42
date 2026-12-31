# CB-312: tag-ordered conservative 2-switch on lifts of phi to Z[phi]/9 (encoding a+9b), initial graph K3,3 (mask 4060).
import json, itertools
m = 9; n = 81
def mul(u, v):
    a, b, c, d = u % m, u//m, v % m, v//m
    return (a*c+b*d) % m + m*((a*d+b*c+b*d) % m)
PHI = m; PHIINV = [v for v in range(n) if mul(PHI, v) == 1][0]
def N3(u): a, b = u % m, u//m; return (a*a+a*b-b*b) % 3
e = lambda u: 1 if N3(u) == 2 else 0
PAIRS = list(itertools.combinations(range(6), 2)); IDX = {p: i for i, p in enumerate(PAIRS)}
def bit(g, i, j): return g >> IDX[tuple(sorted((i, j)))] & 1
def tri(g): return sum(1 for a, b, c in itertools.combinations(range(6), 3) if bit(g, a, b) and bit(g, a, c) and bit(g, b, c))
def gate(x, g):
    z = [mul(PHIINV, v) if e(v) else v for v in x]   # tag z = phi^(-e) x
    if not all(N3(v) for v in x) or len(set(z)) < 6: return x, g
    a, b, c, d = sorted(range(6), key=lambda i: z[i])[:4]
    M1, M2 = [(a, b), (c, d)], [(a, c), (b, d)]
    h1 = all(bit(g, *p) for p in M1); h2 = all(bit(g, *p) for p in M2)
    n1 = not any(bit(g, *p) for p in M1); n2 = not any(bit(g, *p) for p in M2)
    if h1 and n2: src, dst = M1, M2
    elif h2 and n1: src, dst = M2, M1
    else: return x, g
    h = g
    for p in src: h &= ~(1 << IDX[tuple(sorted(p))])
    for p in dst: h |= 1 << IDX[tuple(sorted(p))]
    dl = tri(h) - tri(g); y = list(x)
    if dl == 0: return y, h
    if dl == 2 and e(x[a]) and e(x[b]): y[a], y[b] = mul(PHIINV, x[a]), mul(PHIINV, x[b]); return y, h
    if dl == -2 and not e(x[a]) and not e(x[b]): y[a], y[b] = mul(PHI, x[a]), mul(PHI, x[b]); return y, h
    return x, g
K33 = 4060
lifts = [v for v in range(n) if v % 3 == 0 and (v//m) % 3 == 1]   # reduce to phi in F9
assert len(lifts) == 9
distinct = changes = inv_ok = 0
for x in itertools.product(lifts, repeat=6):
    z = [mul(PHIINV, v) for v in x]
    if len(set(z)) == 6: distinct += 1
    y, h = gate(list(x), K33)
    if h != K33: changes += 1
    y2, h2 = gate(y, h); inv_ok += (y2 == list(x) and h2 == K33)
ex = gate([69, 42, 36, 15, 12, 9], K33)
print(json.dumps({"lifts": 9**6, "allDistinct": distinct, "changes": changes, "pctAll": 100*changes/9**6, "fracDistinct": changes/distinct,
                  "involution_ok": inv_ok, "example": {"y": ex[0], "h": ex[1]}, "unchanged_example": gate([9]*6, K33)}))
