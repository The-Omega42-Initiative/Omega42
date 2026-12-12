# CB-398 — Claude. CB-383 restricted channel as the instrument defines it.
# Run: python3 -I records/instrument_library/claude_verify_cb398_a383.py
"""CB-398: CB-383 restricted channel as the instrument defines it (binary: a = 0 mod 3), and the projective-line structure."""
import math, json
from collections import defaultdict
S=[(a,b) for a in range(9) for b in range(9)]; T=lambda s:(s[1],(s[0]+s[1])%9)
g=defaultdict(list)
for s in S:
    h=[];x=s
    for _ in range(24): h.append(int(x[0]%3==0)); x=T(x)
    g[tuple(h)].append(s)
sizes=sorted(len(v) for v in g.values()); H=sum(n/81*math.log2(n) for n in sizes)
# projective structure: classes by (a mod 3, b mod 3) up to nonzero scalar
def line(s):
    v=(s[0]%3,s[1]%3)
    if v==(0,0): return 'origin'
    return min(v,((2*v[0])%3,(2*v[1])%3))
ok=all(len({line(s) for s in blk})==1 for blk in g.values()) and len({line(s) for s in S})==5
res=dict(fibers=sizes,residual_bits=H,projective_lines_match=ok,
         ternary_reading_note='a mod 3 as a ternary channel gives 9 fibers of 9 (residual 3.1699 bits); the report means the binary test')
print(json.dumps(res)); json.dump(res,open('verify_a383.json','w'),indent=1)
print('PASS' if sizes==[9,18,18,18,18] and abs(H-4.058813890)<1e-9 and ok else 'FAIL','383 binary channel: fibers [9,18,18,18,18], 4.058813890 bits, fibers are the origin and the four lines of F3^2')
