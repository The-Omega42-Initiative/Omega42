from fractions import Fraction as Q
import random
def solve(g,b):
 n=len(g);a=[2+x for x in g];b=list(b)
 for i in range(1,n):
  a[i]-=1/a[i-1];b[i]+=b[i-1]/a[i-1]
 v=[Q(0)]*n;v[-1]=b[-1]/a[-1]
 for i in range(n-2,-1,-1):v[i]=(b[i]+v[i+1])/a[i]
 return [Q(0)]+v+[Q(0)]
def design(n,eps):
 for m in range(1,n+1):
  sites=[((2*j+1)*n)//(2*m) for j in range(m)]
  d=max(min(abs(i-j) for j in sites) for i in range(n))
  lower=Q(1,m)*Q(2,7)**(d+1)
  if lower/2>10*eps:return sites,lower
 raise ValueError("no certificate")
rng=random.Random(422)
for n in (12,32,64):
 for eps in (Q(1,10**6),Q(1,10**9)):
  sites,lower=design(n,eps);m=len(sites)
  counts=[[0,0] for _ in range(3)]
  for t in range(40):
   ids=set(rng.sample(range(n),4));g=[Q(3,2) if i in ids else Q(1) for i in range(n)]
   noise=[Q(0)]+[eps*Q(rng.randint(-100,100),100) for i in range(n)]+[Q(0)]
   for arm,b in enumerate([[Q(i==0) for i in range(n)],[Q(1,n)]*n,[Q(1,m) if i in sites else Q(0) for i in range(n)]]):
    assert sum(b)==1
    v=solve(g,b)
    if arm==2:assert min(v[1:-1])>=lower
    y=[x+e for x,e in zip(v,noise)]
    for i in range(1,n+1):
     z=y[i-1]+y[i+1]-3*y[i]+b[i-1]
     if abs(z)>5*eps:counts[arm][0 if i-1 in ids else 1]+=1
  assert counts[2]==[160,0] and counts[1]==[160,0]
  print("BUDGET",n,str(eps),"sites",m,"lower",str(lower),"counts",counts,flush=True)
