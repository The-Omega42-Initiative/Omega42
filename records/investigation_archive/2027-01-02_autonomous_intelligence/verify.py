"""Independent counting by ordinary Fibonacci coefficients and full projections."""
from itertools import product
from collections import defaultdict,Counter
from math import prod,gcd
from navigator import investigate
F=[0,1]
for _ in range(12):F.append(sum(F[-2:]))
U=[1,2,4,5,7,8]
stats=Counter()
for a,b in product(range(9),repeat=2):
 z=[(F[j-1]*a+F[j]*b)%9 for j in range(1,10)]
 parts=defaultdict(list)
 for u,c in product(U,[2,4,6,8,10]):
  w=tuple(x*pow(u,j,9)*(-1)**max(0,j-c)%9 for j,x in enumerate(z,1))
  parts[w].append((u,c))
 for w,g in parts.items():
  if len(g)==1:stats['one_switch_or_constant']+=1
  if sum(c==10 for u,c in g)==1:stats['constant_false']+=len(g)-1
  h=sum(x%3==0 for x in z)
  assert investigate((a,b),w)['unit_fits']==prod(6 if x==0 else gcd(x,9) for x in z)
  stats['reference']+=len(g)*h
assert stats==dict(one_switch_or_constant=1800,constant_false=72,reference=7290)
print(stats)
# For the 9-step reference experiments a single transcript can fit multiple laws.
# Enumerate every unit schedule through 4 ticks and compare exact fibre sizes.
for a,b in product(range(9),repeat=2):
 bins=Counter()
 for law in product(U,repeat=4):
  x,y=a,b;w=[]
  for u in law:
   x,y=u*y%9,u*(x+y)%9;w.append(x)
  bins[tuple(w)]+=1
 for obs,k in bins.items():assert investigate((a,b),obs)['unit_fits']==k
print('104976 four-step schedules checked across 81 seeds')
