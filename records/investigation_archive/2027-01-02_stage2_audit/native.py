from itertools import product,combinations
from collections import Counter
from math import gcd
def trace(a,b):
 w=[]
 for t in range(24):
    w.append(a)
    a,b=b,(a+b)%9
 return tuple(w)
H=[trace(a,b) for a,b in product(range(9),repeat=2)]
assert len(set(H))==81
assert all(all(x[i+12]==(-x[i])%9 for i in range(12)) for x in H)
dist=Counter(sum(x!=y for x,y in zip(a,b)) for a,b in combinations(H,2))
print('aligned distances for A:',dist)
assert min(dist)==18
for k in range(1,6):
 C=[1]+[8*3**(j-1) for j in range(1,k+1) for _ in range(3**(j-1))]
 assert sum(C)==9**k
 q=sum(gcd(a,b) for a,b in product(C,repeat=2))
 assert 13*q==5*27**k+8
 print(k,q)
print(H[23])
