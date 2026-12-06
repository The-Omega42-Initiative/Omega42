from itertools import product
from collections import Counter
V=list(product(range(3),repeat=3))
types=Counter(); invertible=0
for a in product(range(3),repeat=9):
 p=[tuple(sum(a[3*i+j]*v[j] for j in range(3))%3 for i in range(3)) for v in V]
 if len(set(p))!=27: continue
 invertible+=1
 m=dict(zip(V,p)); seen=set(); lengths=[]
 for v in V:
  if v in seen: continue
  n=0
  while v not in seen:
   seen.add(v); n+=1; v=m[v]
  lengths.append(n)
 if len(lengths)<=5 and all(24%n==0 for n in lengths): types[tuple(sorted(lengths))]+=1
assert invertible==11232
assert types=={(1,2,8,8,8):1404}
print(invertible,types)
