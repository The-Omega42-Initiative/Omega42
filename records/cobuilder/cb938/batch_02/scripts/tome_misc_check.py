# Independent small checks for CB-196, CB-214, CB-189, CB-197.
import math
from collections import Counter
m=81; seen=set(); c=Counter()
for a in range(m):
    for b in range(m):
        if (a,b) in seen: continue
        x=(a,b); L=0
        while True:
            seen.add(x); x=(x[1],(x[0]+x[1])%m); L+=1
            if x==(a,b): break
        c[L]+=1
print('CB-196 A orbit census mod 81',dict(sorted(c.items())),'nonzero states',81*81-1)
g=9.81; cc=299792458.0; z=g*0.01/cc**2
print('CB-214 z for 1 cm',z,'phase 429 THz 10 s',2*math.pi*429e12*z*10)
print('CB-214 Zheng deviation sigma',(12.4-10.9)/math.hypot(0.7,2.5))
print('CB-189 digits of 9^1000',len(str(9**1000)))
print('CB-197 19^3',19**3)
