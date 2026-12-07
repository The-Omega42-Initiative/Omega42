from itertools import product
from math import sin,pi
def mul(a,b,m):
 c=[0]*5
 for i in range(3):
  for j in range(3):c[i+j]+=a[i]*b[j]
 for i in (4,3):
  c[i-2]+=c[i];c[i-3]-=c[i]
 return tuple(x%m for x in c[:3])
def power(n,m):
 a=(1,0,0);b=(0,1,0)
 while n:
  if n%2:a=mul(a,b,m)
  b=mul(b,b,m);n//=2
 return a
for k in range(1,5):
 m=3**k;t=26*3**(k-1)
 if power(t,m)!=(1,0,0) or power(t//2,m)!=(m-1,0,0) or power(t//13,m)==(1,0,0) or (k>1 and power(t//3,m)==(1,0,0)):raise RuntimeError('order')
 print(k,m,t,3*(m-1)//2,m*m*4*sin(pi/m)**2)
print('g^26 mod 9',power(26,9))
for r in (1,2,3,4):
 n=sum(abs(x)+abs(y)+abs(z)<=r for x,y,z in product(range(-r,r+1),repeat=3))
 if n!=(4*r**3+6*r*r+8*r+3)//3:raise RuntimeError('ball')
 print('ball',r,n)
