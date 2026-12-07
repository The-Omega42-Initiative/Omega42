from fractions import Fraction as F
from itertools import product
from math import cos,pi
W=list(product(range(9),repeat=2))
def q(x):
 a,b=x;return (a*a+a*b-b*b)**2%9
def C(x,y):return tuple((2*a+b)%9 for a,b in zip(x,y)),tuple(-a%9 for a in x)
def label(x):return 0 if x==(0,0) else 1 if all(a%3==0 for a in x) else {1:2,7:3,4:4}[q(x)]
rows=[]
for x,y in product(W,repeat=2):
 u,v=C(x,y);r=[F(0)]*5
 for z in (x,y):r[label(z)]+=1
 for z in (u,v):r[label(z)]-=1
 rows.append(r)
rank=0
for j in range(5):
 p=next((i for i in range(rank,len(rows)) if rows[i][j]),None)
 if p is None:continue
 rows[rank],rows[p]=rows[p],rows[rank];v=rows[rank][j];rows[rank]=[a/v for a in rows[rank]]
 for i in range(rank+1,len(rows)):
  v=rows[i][j]
  if v:rows[i]=[a-v*b for a,b in zip(rows[i],rows[rank])]
 rank+=1
if rank!=4:raise RuntimeError(rank)
print('collision constraints',len(rows),'rank',rank,'nullity',5-rank)
for Q in (0,1,4,7):
 c=F(1,2)+F(1,4)*Q;m=1/(2*c);print('q',Q,'dispersion',c,'mass',m,'unit-charge acceleration',1/m)
 for n in (27,81,243):
  p=2*pi/n; ratio=c*2*(1-cos(p))/(float(c)*p*p)
  if abs(ratio-1)>0.005:raise RuntimeError(ratio)
print('12 dispersion checks passed')
