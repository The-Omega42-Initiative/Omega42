from itertools import permutations,product
from functools import lru_cache
from math import log2,inf
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path('records/instrument_library').resolve()))
from omega_native_collective_memory import merge
a={'id':'fixture','n':9,'limit':4,'events':[{'id':'x','point':[1,0],'value':2}]}
b={**a,'events':[{'id':'y','point':[1,0],'value':3}]}
assert len(merge(a,b)['events'])==2
try:merge(a,{**b,'events':[{**b['events'][0],'id':'x'}]})
except ValueError:pass
else:raise AssertionError
print('NATIVE X distinct records preserved, conflicting same-ID rejected')
# Count actual permutations by their images of the four nonfixed orbit origins.
T=lambda x:(x[1],sum(x)%9)
W=set(product(range(9),repeat=2));o=[]
while W:
 x=min(W);c=[]
 while x in W:c.append(x);W.remove(x);x=T(x)
 o.append(c)
long=[c for c in o if len(c)==24];short=next(c for c in o if len(c)==8)
# Each image extends by T and the target orbits must be disjoint.
witnesses={bytes(9*a+b for a,b in points) for target in permutations(long) for points in product(*target,short)}
assert len(witnesses)==663552
print('METAPHYSICA IX distinct generating images',len(witnesses))
seed=584
def sample(q):
 global seed
 seed=(1664525*seed+1013904223)%2**32
 return 1+(seed>>16)%q
scores=Counter()
for trial in range(1024):
 sets=[frozenset(j for j in range(8) if z>>j&1) for z in [sample(254) for _ in range(6)]]
 costs=[sample(4) for _ in sets];target=sample(254)
 @lru_cache(None)
 def uncertainty(s):
  m=sum(target>>j&1 for j in s)
  return -sum(i*log2(i/len(s)) for i in (m,len(s)-m) if i)
 @lru_cache(None)
 def moves(s):
  return [(s&q,s-q,c*len(s)) for q,c in zip(sets,costs) if s&q and s-q]
 @lru_cache(None)
 def after(s):
  return [(uncertainty(s),0)]+[(uncertainty(a)+uncertainty(b),c) for a,b,c in moves(s)]
 @lru_cache(None)
 def calc(s):
  if not uncertainty(s):return 0,0
  opt=greedy=inf;rank=-1
  for a,b,c in moves(s):
   aa,ag=calc(a);ba,bg=calc(b)
   opt=min(opt,c+aa+ba)
   v=max((uncertainty(s)-u-w)/(c+i+j) for (u,i),(w,j) in product(after(a),after(b)))
   if v>rank+1e-12:rank=v;greedy=c+ag+bg
  return opt,greedy
 x,y=calc(frozenset(range(8)))
 if x<inf:scores.update(dict(identified=1,optimal=x,lookahead=y,strict=int(x<y)))
print('CB585',scores)
assert scores==dict(identified=829,optimal=25251,lookahead=25605,strict=126)
central=[]
for a,b,c,d in product(range(9),repeat=4):
 if (b,(a+b)%9,d,(c+d)%9)==(c,d,(a+c)%9,(b+d)%9):
  central.append((a,b,c,d))
assert set(central)=={(u,v,v,(u+v)%9) for u,v in product(range(9),repeat=2)}
print('centralizer A: 81 linear maps from 6561')
