from itertools import product
from fractions import Fraction as F
V=list(product(range(3),repeat=3)); n=len(V)
edges=[(i,j) for i in range(n) for j in range(i+1,n) if sum(a!=b for a,b in zip(V[i],V[j]))==1]
assert len(edges)==81
def grad(q):
 g=[0]*n
 for i,j in edges:
  d=(q[i]-q[j])**3; g[i]+=d;g[j]-=d
 return g
def kick(q,p,a):return q[:],[y-a*z for y,z in zip(p,grad(q))]
q=[0]*n;q[0]=1;p=[0]*n
x=(q,p)
for k in range(24):x=kick(*x,F(1,24))
assert x[0]==q and x[1][0]==-6 and x[1].count(1)==6 and x[1].count(0)==20
for k in range(24):x=kick(*x,F(1,24))
assert x[1][0]==-12
for k in range(48):x=kick(*x,-F(1,24))
assert x==(q,p)
print('PASS: 81 edges; cycle 1 momentum -6; cycle 2 -12; exact inverse recovery')
