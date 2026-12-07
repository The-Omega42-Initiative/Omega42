from itertools import product
def audit(m):
 seen=set()
 for a,b in product(range(m),repeat=2):
  if (a,b)==(0,0) or (a,b) in seen:continue
  x=(a,b);L=0
  while x not in seen:
   seen.add(x);L+=1;x=(x[1],sum(x)%m)
  def Q(i,v):
   t,g,z=v
   return (t,1-g,z) if i==0 else ((t+L//2)%L,1-g,z*(1 if t<L//2 else -1)*(-1)**g)
  def R(v):
   t,g,z=v
   return ((t+1)%L,g,z*(-1 if t==L-1 else 1))
  for t,g in product(range(L),range(2)):
   v=(t,g,1)
   for i in range(2):
    if R(Q(i,v))!=Q(i,R(v)):raise ValueError('commutation')
   w=v
   for _ in range(L):w=R(w)
   if w!=(t,g,-1):raise ValueError('closure')
 print(m,len(seen),'nonzero states verified')
if __name__=='__main__':
 for m in (3,9,27,81):audit(m)
