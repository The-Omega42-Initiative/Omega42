"""Two pairs and a one-digit register. A reversible controlled experiment."""
from itertools import product
def step(h,u,on):
 a,b,p,q,m=h
 x=u*(b+on*q)%9
 return x,u*(a+b+on*q)%9,q,(p+q)%9,(m+x)%9
def back(z,u,on):
 x,y,q,r,m=z
 v=pow(u,-1,9)
 return (y-x)*v%9,(v*x-on*q)%9,(r-q)%9,q,(m-x)%9
for on in [0,1]:
 for u in [1,2,4,5,7,8]:
  for h in product(range(9),repeat=5):
   assert back(step(h,u,on),u,on)==h
 print('inverse passes',on,6*9**5)
 print('record', [step((3,0,2,5,0),u,on)[4] for u in [1,2,4,5,7,8]])
# A reversible selector controlled by a separate bit that is retained.
# If a known b is a unit, skip coupling. Otherwise use the unit reference.
for a,b in product(range(9),repeat=2):
 on=int(b%3==0)
 for u in [1,2,4,5,7,8]:
  z=step((a,b,2,5,0),u,on)
  assert z[4]*pow(b+on*5,-1,9)%9==u
print('known-seed decisions',81*6)
