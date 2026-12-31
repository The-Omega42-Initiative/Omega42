from collections import Counter
from itertools import product
I=(1,0,0,1); A=(0,1,1,1); J=(1,1,0,-1)
def mul(a,b,m):
 x,y,z,w=a;u,v,s,t=b
 return ((x*u+y*s)%m,(x*v+y*t)%m,(z*u+w*s)%m,(z*v+w*t)%m)
def act(a,x,m):return ((a[0]*x[0]+a[1]*x[1])%m,(a[2]*x[0]+a[3]*x[1])%m)
def test():
 for m in (3,9,27,81):
  P=8*m//3;g={I};q=[I]
  while q:
   a=q.pop()
   for b in (A,J):
    c=mul(a,b,m)
    if c not in g:g.add(c);q.append(c)
  xs=list(product(range(m),repeat=2));hist=Counter();primitive=Counter()
  for a in g:
   f=[x for x in xs if act(a,x,m)==x];hist[len(f)]+=1
   primitive[sum(x[0]%3!=0 or x[1]%3!=0 for x in f)]+=1
  if len(g)!=2*P or hist[m*m]!=1:raise RuntimeError('group')
  print(m,len(g),sorted(hist.items()),'primitive',sorted(primitive.items()))
if __name__=='__main__':test()
