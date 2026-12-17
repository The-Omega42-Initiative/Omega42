"""CB685 local balance."""
from random import Random
rng=Random(685)
nb=[[i+(j-i//s%3)*s for s in (1,3,9) for j in range(3) if j!=i//s%3] for i in range(27)]
for k in range(1,5):
 m=3**k;half=pow(2,-1,m)
 def L(x):return [(6*x[i]-sum(x[j] for j in nb[i]))%m for i in range(27)]
 def e(x,p,i):return (p[i]**2+half*sum((x[i]-x[j])**2 for j in nb[i]))%m
 for _ in range(100):
  x=[rng.randrange(m) for i in nb];p=[rng.randrange(m) for i in nb]
  t=[(a-b+2*c)%m for a,b,c in zip(x,L(x),p)];X=t[:]
  for j in range(1,3*k):
   t=[-v%m for v in L(t)];X=[(a+b)%m for a,b in zip(X,t)]
  P=[(a-b-c)%m for a,b,c in zip(X,x,p)]
  u=[a+b for a,b in zip(X,x)];s=[a+b for a,b in zip(P,p)]
  for i in range(27):
   assert (e(X,P,i)-e(x,p,i)+half*sum((u[i]-u[j])*(s[i]+s[j]) for j in nb[i]))%m==0
   assert (P[i]-p[i]+sum(u[i]-u[j] for j in nb[i]))%m==0
print("CB685 passed")
