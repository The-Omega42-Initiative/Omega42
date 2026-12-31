# Independent F-21 binary readout census: states (a,b) in (Z/9)^2, T(a,b)=(b,a+b).
# Observation at step t: bit [first coordinate of T^t(a,b) in S]. For each nonempty mask S of
# digits 0..7 (digit 8 fixed out), find least n making the 81-state map to n-bit strings injective.
import json
from collections import Counter
def traj(a, b, n):
    out = []
    for _ in range(n):
        out.append(a); a, b = b, (a + b) % 9
    return out
states = [(a, b) for a in range(9) for b in range(9)]
T = {s: traj(*s, 40) for s in states}
res = {}
for mask in range(1, 256):
    S = {d for d in range(8) if mask >> d & 1}
    best = None
    for n in range(1, 41):
        if len({tuple(x in S for x in T[s][:n]) for s in states}) == 81:
            best = n; break
    res[mask] = best
census = Counter(v for v in res.values() if v is not None)
succ = [m for m, v in res.items() if v is not None]
mn = min(res[m] for m in succ)
print(json.dumps({"masks": 255, "success": len(succ), "census": dict(sorted(census.items())),
                  "min": mn, "mask29": res[29], "mask29_digits": [d for d in range(8) if 29 >> d & 1]}))
