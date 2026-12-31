"""CB935 follow-up. Python 3 + NumPy. Assertions must be enabled."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
import numpy as np

def power(a,n,m):
 b=np.eye(2,dtype=int)
 while n:
  if n%2:b=b@a%m
  a=a@a%m;n//=2
 return b
def orbits(m):
 rem=set(product(range(m),repeat=2))
 while rem:
  x=z=min(rem);l=0
  while x in rem:
   rem.remove(x);l+=1;x=x[1],sum(x)%m
  assert x==z
  yield z,l
fibres=states=0
for k in range(1,5):
 m=3**k
 for z,l in orbits(m):
  if not any(z):continue
  for r in (1,2,3):
   n=3**r
   M=power(np.array([[0,1],[1,1]]),l,m*n)
   rem={(z[0]+i*m,z[1]+j*m) for i,j in product(range(n),repeat=2)}
   h=Counter()
   while rem:
    x=u=next(iter(rem));steps=0
    while x in rem:
     rem.remove(x);steps+=1;x=tuple(M@x%(m*n))
    assert x==u
    h[steps]+=1
   assert h=={n:n}
   mult=[n-(n//3 if j%3==0 else 0) for j in range(n)]
   assert sum(mult)==8*9**(r-1) and sum(v*v for v in mult)==22*27**(r-1)
   fibres+=1;states+=n*n
print('V nonzero base fibres, lifted states',fibres,states)
# Invert each orthogonal detail block in normalized-measure convention
count=0
for k in range(2,8):
 N=8*3**(k-1); ns=[8*3**i for i in range(k)]
 for x in range(N):
  p=[n if x%n==0 else 0 for n in ns]
  G=sum(F(b-a,3**j) for j,(a,b) in enumerate(zip(p,p[1:])))
  s=sum(x%n==0 for n in ns[1:])
  assert G==(0 if x%8 else 16*(k-1) if not x else 16*s-8)
  count+=1
print('XXI exact offsets',count)
for m in (3,9):
 W=list(product(range(m),repeat=2))
 add=lambda a,b:tuple((x+y)%m for x,y in zip(a,b))
 neg=lambda a:tuple(-x%m for x in a)
 norm=lambda x:(x[0]**2+x[0]*x[1]-x[1]**2)%m
 def edge(z,i,j):
  a,b=add(z[i],neg(z[j]))
  # (B-I)(xi-xj)/2 = A(xi-xj)/2
  t=(b*pow(2,-1,m)%m,(a+b)*pow(2,-1,m)%m)
  y=list(z);y[i]=add(z[i],t);y[j]=add(z[j],neg(t))
  assert add(add(y[0],y[1]),y[2])==(0,0)
  assert (sum(map(norm,z))-sum(map(norm,y)))%m==0
  return tuple(y)
 rem={(a,b,neg(add(a,b))) for a,b in product(W,repeat=2)}
 H=Counter();Q=Counter()
 while rem:
  todo=[rem.pop()]
  for z in todo:
   for i,j in ((0,1),(1,2),(0,2)):
    y=edge(z,i,j)
    if y in rem:rem.remove(y);todo.append(y)
  H[len(todo)]+=1;Q[sum(map(norm,todo[0]))%m]+=1
 assert H==({1:9,36:2} if m==3 else {1:9,27:24,36:2,972:6})
 print('XXIX',m,sorted(H.items()),sorted(Q.items()),'gate checks',3*m**4)
# CLOSURE XII. Scalar and odd projector in six directed channels
U=np.stack([np.ones(6)/np.sqrt(6),*(np.kron(np.eye(3),[1,-1])/np.sqrt(2))],axis=1)
C=2*U@U.T-np.eye(6)
rng=np.random.default_rng(42);errors=[];slopes=[]
for p in rng.normal(size=(100,3)):
 p=p/np.linalg.norm(p);D=np.repeat(p,2)*np.tile([1,-1],3)
 errors.append(max(abs(np.linalg.eigvalsh(U.T@np.diag(D)@U)-np.array([-1,0,0,1])/np.sqrt(3))))
 phase=np.angle(np.linalg.eigvals(np.diag(np.exp(1j*1e-4*D))@C))
 slopes.append(max(phase[abs(phase)<.1])/1e-4)
assert max(errors)<1e-13 and max(abs(np.array(slopes)-1/np.sqrt(3)))<1e-8
print('XII projected error, full slope range',max(errors),min(slopes),max(slopes))
# CLOSURE XIII. Pairs of coordinates for Z[phi]/q. Re of inner product by polarization.
for q in (3,9,27):
 def diff(x,i):return (np.roll(x,-1,i)-np.roll(x,1,i))*pow(2,-1,q)%q
 def curl(x):return np.stack([diff(x[k],j)-diff(x[j],k) for j,k in [(1,2),(2,0),(0,1)]])%q
 def div(x):return sum(diff(x[i],i) for i in range(3))%q
 def N(x):
  a,b=x[...,0],x[...,1];return int(np.sum(a*a+a*b-b*b))%q
 def energy(e,b):
  c=curl(b);return (N(e)+N(b)-(N(e+c)-N(e)-N(c))*pow(2,-1,q))%q
 for ring in (False,True):
  for _ in range(10):
   e,b=rng.integers(q,size=(2,3,q,q,q,2))
   if not ring:e[...,1]=0;b[...,1]=0
   t=(b-curl(e))%q;u=(e+curl(t))%q
   assert np.array_equal((u-curl(t))%q,e) and np.array_equal((t+curl(e))%q,b)
   assert np.array_equal(div(u),div(e)) and np.array_equal(div(t),div(b))
   assert energy(u,t)==energy(e,b)
 print('XIII',q,'10 scalar + 10 quadratic-ring cases passed')
