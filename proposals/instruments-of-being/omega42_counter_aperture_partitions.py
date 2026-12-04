from itertools import combinations
from collections import Counter
def partitions(p=(0,),m=0):
    if len(p)==9:
        if m==6: yield p
        return
    for j in range(min(6,m+1)+1):
        yield from partitions(p+(j,),max(m,j))
def orbit(a,b):
    r=[]
    for _ in range(24):
        r.append(a); a,b=b,(a+b)%9
    return r
S=[orbit(a,b) for a in range(9) for b in range(9)]
h=Counter(); full=Counter(); types=Counter()
for p in partitions():
    T=[tuple(p[x] for x in s) for s in S]
    n=sum(len({(t[0],t[j],t[k]) for t in T})==81 for j,k in combinations(range(1,24),2))
    h[n]+=1
    full[len(set(T))]+=1
    types[max(Counter(p).values()),n]+=1
assert h=={0:303,18:60,24:39,42:24,54:18,78:18}
assert full=={73:1,77:27,81:434}
print(h,full,types)
