from itertools import combinations
from collections import Counter
def partitions(p=(0,),m=0):
    if len(p)==9:
        if m==6: yield p
        return
    for j in range(min(6,m+1)+1):
        yield from partitions(p+(j,),max(m,j))
def orbit(a,b):
    out=[]
    for _ in range(24):
        out.append(a); a,b=b,(a+b)%9
    return out
P=list(partitions())
S=[orbit(a,b) for a in range(9) for b in range(9)]
bad=[]
for p in P:
    t=[tuple(p[x] for x in s) for s in S]
    e={(i,j) for i,j in combinations(range(81),2) if t[i]==t[j]}
    assert bool(e)==(p[3]==p[6])
    if e: bad.append(e)
assert len(bad)==28
assert Counter(len(a&b) for a,b in combinations(bad,2))=={4:378}
assert Counter(len(set(zip(a,b))) for a,b in combinations(P,2))=={8:13608,9:92883}
print("PASS")
