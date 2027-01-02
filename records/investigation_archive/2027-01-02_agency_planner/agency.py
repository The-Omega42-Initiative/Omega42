"""Test the effect of adding a reference to the seed and observing the first step."""
from itertools import product
from math import gcd
for m in (3,9,27,81):
 units=[u for u in range(m) if u%3]
 tested=0
 for b in range(m):
  for r in range(m):
   possible={u*((b+r)%m)%m for u in units}
   assert (len(possible)==len(units))==(gcd(b+r,m)==1)
   tested+=1
 print('reference test',m,tested)
for a,b in product(range(0,9,3),repeat=2):
 for p,q,r,s in product(range(9),repeat=4):
  x,y=(p*a+q*b)%9,(r*a+s*b)%9
  assert (x,y)==(4*x%9,4*y%9)
print('All 59049 state and linear-control pairs agree for 1 and 4')
