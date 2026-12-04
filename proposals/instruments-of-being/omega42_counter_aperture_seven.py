from itertools import product, combinations
from collections import Counter, defaultdict
P=(0,0,1,1,2,3,4,5,6)
def trace(a,b):
    out=[]
    for _ in range(24):
        out.append(P[a])
        a,b=b,(a+b)%9
    return out
T=[trace(a,b) for a,b in product(range(9),repeat=2)]
def count(lags):
    return len({tuple(t[j] for j in lags) for t in T})
assert count((0,1))==49
assert count((0,12))==9
assert count((0,2,5))==81
exact=[(j,k) for j,k in combinations(range(1,24),2) if count((0,j,k))==81]
assert len(exact)==24
groups=defaultdict(list)
for t in T: groups[tuple(t[:2])].append(t)
assert Counter(map(len,groups.values()))=={1:25,2:20,4:4}
hist=Counter()
for g in groups.values():
    lag=1 if len(g)==1 else next(j for j in range(2,24) if len({t[j] for t in g})==len(g))
    hist[lag]+=len(g)
assert hist=={1:25,2:36,3:12,4:4,5:4}
print("PASS",exact,hist)
