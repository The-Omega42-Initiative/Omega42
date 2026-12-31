# Independent checks for NOESIS III, VI, VIII (batch 10).
from collections import Counter
import json
out = {}
def N(a, b, m): return (a*a + a*b - b*b) % m
# NOESIS III: count states where assigned norm relation holds (ok) and where squared norms agree (sq)
for m in (9, 27, 81):
    maps = {"native": (lambda a, b: (b, (a+b) % m), -1), "antipode": (lambda a, b: ((-a) % m, (-b) % m), 1),
            "swap": (lambda a, b: (b, a), -1), "shear": (lambda a, b: ((a-b) % m, b), 1),
            "translation": (lambda a, b: (a, (b+1) % m), 1)}
    r = {}
    for k, (f, s) in maps.items():
        ok = sq = 0
        for a in range(m):
            for b in range(m):
                x, y = f(a, b); n0 = N(a, b, m); n1 = N(x, y, m)
                ok += n1 == (s*n0) % m; sq += (n1*n1) % m == (n0*n0) % m
        r[k] = (ok, sq)
    out[f"III_m{m}"] = r
# NOESIS VI: Reed-Solomon parameters
n, k = 21, 9
out["VI"] = {"min_distance": n-k+1, "radius": (n-k)//2, "seven_plus_six_ge_d": 7+6 >= n-k+1}
# NOESIS VIII: minimum weight of the 24-phase first-coordinate code at depths 1..4 (linear code)
for kk in range(1, 5):
    m = 3**kk; w = Counter()
    for a in range(m):
        for b in range(m):
            if a == b == 0: continue
            x, y = a, b; wt = 0
            for _ in range(24):
                wt += x != 0; x, y = y, (x+y) % m
            w[wt] += 1
    out[f"VIII_k{kk}"] = {"min_weight": min(w), "unit_pairs_216": sum(1 for a in range(m) for b in range(m) if (a*a+a*b-b*b) % 3)}
print(json.dumps(out))
