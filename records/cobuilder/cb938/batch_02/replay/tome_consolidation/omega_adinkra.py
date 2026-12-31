from itertools import product
def audit(m):
 X=[x for x in product(range(m),repeat=2) if x!=(0,0)]
 def neg(x):return tuple(-a%m for a in x)
 def s(x):return 1 if x<neg(x) else -1
 def q(i,v):
  x,b,z=v
  return (x,1-b,z) if i==0 else (neg(x),1-b,z*s(x)*(-1)**b)
 for x in X:
  for b in (0,1):
   v=(x,b,1)
   for i in (0,1):
    if q(i,q(i,v))!=v:raise ValueError('square')
   a=q(0,q(1,v));c=q(1,q(0,v))
   if a[:2]!=c[:2] or a[2]!=-c[2]:raise ValueError('anticommutator')
 print(m,2*len(X),'basis states',len(X)//2,'four-vertex components')
if __name__=='__main__':
 for m in (3,9,27,81):audit(m)
