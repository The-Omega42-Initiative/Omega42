from itertools import combinations
from collections import Counter
S={0,5,8,12,18}
C=[sum(1<<((s+p)%24) for s in S) for p in range(24)]
for k in range(1,7):
    h=Counter()
    for t in combinations(range(24),k):
        y=C[0]^sum(1<<i for i in t)
        d=[bin(y^v).count("1") for v in C]
        m=min(d)
        h["correct" if d[0]==m and d.count(m)==1 else "tie includes original" if d[0]==m else "wrong unique" if d.count(m)==1 else "wrong tie"]+=1
    print(k,dict(h))
