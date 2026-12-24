from collections import Counter

def step(x,n,c=1):
 a,b=x;return b,(a+b+c*b*b)%n

def census(k,c=1):
 n=3**k;seen=set();out=Counter()
 for a in range(n):
  for b in range(n):
   x=(a,b)
   if x in seen:continue
   y=x;l=0
   while y not in seen:
    seen.add(y);l+=1;y=step(y,n,c)
   assert y==x
   out[l]+=1
 return out

def lift(k,x,L,c=1):
 n=3**k;m=3*n
 def ret(u,v):
  y=(x[0]+n*u,x[1]+n*v)
  for _ in range(L):y=step(y,m,c)
  return ((y[0]-x[0])//n,(y[1]-x[1])//n)
 z=ret(0,0);e=ret(1,0);f=ret(0,1)
 def affine(q):return tuple((z[i]+(e[i]-z[i])*q[0]+(f[i]-z[i])*q[1])%3 for i in range(2))
 assert all(ret(u,v)==affine((u,v)) for u in range(3) for v in range(3))
 seen=set();out=[]
 for u in range(3):
  for v in range(3):
   q=(u,v)
   if q in seen:continue
   y=q;l=0
   while y not in seen:seen.add(y);l+=1;y=affine(y)
   out.append(((x[0]+n*u,x[1]+n*v),L*l))
 return out

def tower(K,c=1):
 roots=[];seen=set()
 for a in range(3):
  for b in range(3):
   x=(a,b)
   if x in seen:continue
   y=x;l=0
   while y not in seen:seen.add(y);l+=1;y=step(y,3,c)
   roots.append((x,l))
 for k in range(1,K+1):
  h=Counter(L for x,L in roots);assert sum(L*v for L,v in h.items())==9**k
  yield k,h
  if k<K:roots=[r for x,L in roots for r in lift(k,x,L,c)]
if __name__=='__main__':
 for c in [0,1,2,3,9]:
  for k,h in tower(4,c):assert h==census(k,c)
 print('20 independent census comparisons passed')
 for k,h in tower(6):print(k,sum(h.values()),sorted(h.items()))
