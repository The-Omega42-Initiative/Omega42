from itertools import product
from math import exp,isclose
from collections import Counter

def run(m,t):
 p=list(product(range(m),repeat=3)); o=(0,0,0)
 E=set()
 for x in p:
  for j in range(3):
   y=list(x);y[j]=(y[j]+1)%m;E.add(tuple(sorted((x,tuple(y)))))
 w={e:exp(-t/2) if o in e else 1. for e in E}
 F={e:2-sum((w[e]/w[f])**.5 for f in E if f!=e and set(e)&set(f)) for e in E}
 for e,v in F.items():
  expected=-3-5*exp(-t/4) if o in e else -8-sum(1 for f in E if o in f and set(e)&set(f))*(exp(t/4)-1)
  if not isclose(v,expected,abs_tol=1e-10):raise RuntimeError((e,v,expected))
 return Counter(round(v,8) for v in F.values())
if __name__=='__main__':
 for m in (3,9):
  for t in (0,1,2):print(m,t,run(m,t))
