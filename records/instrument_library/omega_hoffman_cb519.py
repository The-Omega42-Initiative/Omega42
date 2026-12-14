from collections import Counter, defaultdict
from fractions import Fraction
from math import log2
for k in range(1,5):
 d=3**k; W=[(a,b) for a in range(d) for b in range(d)]
 T=lambda x:(x[1],sum(x)%d)
 for m in (1,k):
  q=3**m
  for name,O in [('present',lambda x:x[0]%q),('predictive',lambda x:x[1]%q)]:
   c=defaultdict(Counter)
   for x in W:c[O(x)][T(x)[0]%q]+=1
   score=Fraction(sum(max(v.values()) for v in c.values()),len(W))
   assert score==(Fraction(1,q) if name=='present' else 1)
   print(k,m,name,log2(q),score)
  fibers=Counter((x[0]%q,T(x)[0]%q) for x in W)
  assert set(fibers.values())=={3**(2*(k-m))}
  print('fibers',len(fibers),next(iter(fibers.values())))
