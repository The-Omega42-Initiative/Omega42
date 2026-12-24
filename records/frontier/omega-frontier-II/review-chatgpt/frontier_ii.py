from collections import Counter

def census(p,k,b,c=1,d=0):
 q=p**k; seen=bytearray(q*q); out=Counter()
 for i in range(q*q):
  if seen[i]:continue
  a,z=divmod(i,q); L=0
  while not seen[a*q+z]:
   seen[a*q+z]=1; L+=1; a,z=z,(a+b*z+c*z*z+d*z*z*z)%q
  out[L]+=1
 assert sum(l*n for l,n in out.items())==q*q
 return out
if __name__=='__main__':
 for p in (3,5,7,11):
  for b in range(5):
   print(p,b,[(sum((h:=census(p,k,b)).values()),dict(sorted(h.items()))) for k in (1,2)])

def lift(p,k,b,parents,c=1,d=0):
 q=p**k; Q=q*p; children=[]
 for a,z,L in parents:
  def ret(u,v):
   x,y=a+q*u,z+q*v
   for _ in range(L):x,y=y,(x+b*y+c*y*y+d*y*y*y)%Q
   assert (x%q,y%q)==(a,z)
   return x//q,y//q
  t=ret(0,0); e=ret(1,0); f=ret(0,1)
  def R(u,v):return tuple((t[i]+(e[i]-t[i])*u+(f[i]-t[i])*v)%p for i in range(2))
  seen=set()
  for u in range(p):
   for v in range(p):
    if (u,v) in seen:continue
    x,y=u,v;m=0
    while (x,y) not in seen:
     seen.add((x,y));m+=1;x,y=R(x,y)
    children.append((a+q*u,z+q*v,L*m))
 assert sum(L for a,z,L in children)==Q*Q
 return children

def check():
 for p in (3,5,7,11):
  for b in range(5):
   for d in (0,1):
    a=lift(p,0,b,[(0,0,1)],d=d) if False else None
    # start with direct mod-p representatives
    seen=set();a=[]
    for x in range(p):
     for y in range(p):
      if (x,y) in seen:continue
      u,v=x,y;L=0
      while (u,v) not in seen:
       seen.add((u,v));L+=1;u,v=v,(u+b*v+v*v+d*v*v*v)%p
      a.append((x,y,L))
    for k in (1,2) if p<11 else (1,):
     a=lift(p,k,b,a,d=d)
     assert Counter(L for x,y,L in a)==census(p,k+1,b,d=d)
 print('70 lift comparisons passed')
