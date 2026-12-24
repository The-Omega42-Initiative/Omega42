#!/usr/bin/env python3
"""CB-830 TC3c: census of T_e mod 27 for e = 0..26: does it depend only on e mod 3? (531441 states each)"""
import sys
from collections import Counter
m = 27; N = m ** 4
def census(e):
    seen = bytearray(N); cen = Counter()
    for s0 in range(N):
        if seen[s0]: continue
        x = s0; n = 0
        while not seen[x]:
            seen[x] = 1; n += 1
            a, r = divmod(x, m ** 3); b, r = divmod(r, m * m); c, d = divmod(r, m)
            h = e * b * d
            x = ((b * m + (a + b + h) % m) * m + d) * m + (c + d + h) % m
        cen[n] += 1
    return dict(sorted(cen.items()))
res = {e: census(e) for e in range(int(sys.argv[1]) if len(sys.argv) > 1 else 27)}
for e, c in res.items(): print(e, c)
same = all(res[e] == res[e % 3] for e in res)
print('depends only on e mod 3:', same)
