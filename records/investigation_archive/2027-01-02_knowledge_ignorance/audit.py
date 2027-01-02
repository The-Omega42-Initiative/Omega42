from itertools import product
from collections import defaultdict,Counter
from functools import lru_cache
F=[0,1]
while len(F)<39:F.append(sum(F[-2:]))
for m in (3,9,27):
 D={}
 for a,b,s,c in product(range(m),range(m),range(m),(0,2,4,6,8)):
  if s%3==0 or a%3==b%3==0:continue
  w=bytes(((a if j==0 else F[j-1]*a+F[j]*b)*pow(s,j,m)*(-1 if j<c and j%2 else 1))%m for j in range(35))
  sig=bytes(w[j] for j in (0,1,2,3,5,7,9,11))
  assert D.setdefault(sig,w)==w
 assert len(D)==(m*m-(m//3)**2)*(m-m//3)*5-4*(m-m//3)**2
 print('primitive',m,len(D))
 if m==9:words=set(D.values())|{bytes(3*x for x in z) for z in prev}|{bytes(35)}
 prev=set(D.values())
assert len(words)==2081
def depth(live):
 @lru_cache(None)
 def cost(A,lo):
  if len(A)<=1:return 0
  best=99
  for j in range(lo,12):
   subsets=defaultdict(set)
   for x in A:subsets[x[j]].add(x)
   if len(subsets)<2:continue
   worst=0
   for S in sorted(subsets.values(),key=len,reverse=True):
    worst=max(worst,cost(frozenset(S),j+1 if live else 0))
    if worst+1>=best:break
   best=min(best,1+worst)
  return best
 return cost(frozenset(words),0)
for live in [True,False]:
 v=depth(live); print('chronological' if live else 'archive',v,flush=True);assert v==5+live
