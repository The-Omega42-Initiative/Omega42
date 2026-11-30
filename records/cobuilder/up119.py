import sympy as s
from itertools import product
V=list(product(range(3),repeat=3)); n=len(V)
L=s.zeros(n)
for i,x in enumerate(V):
 for j,y in enumerate(V):
  if sum(a!=b for a,b in zip(x,y))==1:L[i,j]=-1
 L[i,i]=6
K=s.eye(n)+L
assert K.eigenvals()=={1:1,4:6,7:12,10:8}
# Transport of local coordinate q_0 under collective oscillator flow.
# q(t)=sum (-1)^k K^k q t^(2k)/(2k)! + momentum terms.
for d in range(4):
 for j,y in enumerate(V):
  if sum(a!=b for a,b in zip(V[0],y))==d:
   assert all((K**k)[0,j]==0 for k in range(d))
   assert (K**d)[0,j]==(-1)**d*s.factorial(d)
print('PASS: 27 domains, spectrum 1,4,7,10; exact first propagation coefficients at distances 0..3')
