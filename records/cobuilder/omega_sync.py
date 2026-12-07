from itertools import product
from collections import Counter
W=list(product(range(9),repeat=2))
def T(x):return x[1],sum(x)%9
def C(z):
 x,y=z;return tuple((2*a+b)%9 for a,b in zip(x,y)),tuple(-a%9 for a in x)
def R(z):return tuple(map(T,z))
def D(z):return R(C(z))
def census(f):
 seen=set();h=Counter()
 for z in product(W,repeat=2):
  if z in seen:continue
  p=z;n=0
  while p not in seen:seen.add(p);n+=1;p=f(p)
  if p!=z:raise RuntimeError('not permutation')
  h[n]+=1
 return dict(sorted(h.items()))
for z in product(W,repeat=2):
 if R(C(z))!=C(R(z)):raise RuntimeError('commutation')
print('R',census(R),'C',census(C),'D',census(D))
