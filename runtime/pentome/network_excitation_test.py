from fractions import Fraction as Q
import random
rng=random.Random(421)
def solve(g,b):
 n=len(g);a=[2+x for x in g];b=list(b)
 for i in range(1,n):
  a[i]-=1/a[i-1];b[i]+=b[i-1]/a[i-1]
 v=[Q(0)]*n;v[-1]=b[-1]/a[-1]
 for i in range(n-2,-1,-1):v[i]=(b[i]+v[i+1])/a[i]
 return [Q(0)]+v+[Q(0)]
for n in (12,32,64):
 for eps in (Q(1,10**6),Q(1,10**9)):
  counts=[[0,0],[0,0]]
  for t in range(40):
   ids=set(rng.sample(range(1,n+1),4));g=[Q(3,2) if i in ids else Q(1) for i in range(1,n+1)]
   for arm in range(2):
    b=[Q(1) if arm or i==0 else Q(0) for i in range(n)]
    v=solve(g,b)
    if arm: assert min(v[1:-1])>=Q(2,7)
    y=[Q(0)]+[x+eps*Q(rng.randint(-100,100),100) for x in v[1:-1]]+[Q(0)]
    for i in range(1,n+1):
     z=y[i-1]+y[i+1]-3*y[i]+b[i-1]
     if abs(z)>5*eps: counts[arm][0 if i in ids else 1]+=1
  print("EXCITE",n,str(eps),counts,flush=True)
  assert counts[1]==[160,0]
