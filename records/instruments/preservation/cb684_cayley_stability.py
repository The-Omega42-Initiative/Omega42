"""CB684 full cubic modular witness."""
from random import Random
rng=Random(684)
def L(x,m):
 return [(6*x[i]-sum(x[i+(j-i//s%3)*s] for s in (1,3,9) for j in range(3) if j!=i//s%3))%m for i in range(27)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
for k in range(1,5):
 m=3**k
 for _ in range(100):
  x=[rng.randrange(m) for i in range(27)];p=[rng.randrange(m) for i in range(27)]
  z=[(a-b+2*c)%m for a,b,c in zip(x,L(x,m),p)]
  X=z[:];t=z[:]
  for j in range(1,3*k):
   t=[-v%m for v in L(t,m)];X=[(a+b)%m for a,b in zip(X,t)]
  P=[(a-b-c)%m for a,b,c in zip(X,x,p)]
  assert all((a-b+c)%m==0 for a,b,c in zip(P,p,L([(a+b)%m for a,b in zip(X,x)],m)))
  assert (dot(P,P)+dot(X,L(X,m))-dot(p,p)-dot(x,L(x,m)))%m==0
  assert (sum(P)-sum(p))%m==0
print("CB684 passed")
