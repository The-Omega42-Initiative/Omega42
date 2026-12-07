from itertools import product
from collections import Counter
W=list(product(range(9),repeat=2))
def q(x):
 a,b=x;return (a*a+a*b-b*b)**2%9
def C(x,y):return tuple((2*a+b)%9 for a,b in zip(x,y)),tuple(-a%9 for a in x)
def e(x,y):return q(x)+q(y)
counts=Counter(); lengths=Counter(); seen=set()
for x,y in product(W,repeat=2):
 u,v=C(x,y);d=e(u,v)-e(x,y);counts[d]+=1
 for b in range(15):
  if b-d>=0:
   if e(x,y)+b!=e(u,v)+b-d:raise RuntimeError('energy')
 if (x,y) in seen:continue
 o=[];z=(x,y)
 while z not in seen:
  seen.add(z);o.append(z);z=C(*z)
 if z!=(x,y) or sum(e(*C(*p))-e(*p) for p in o)!=0:raise RuntimeError('cycle')
 lengths[len(o)]+=1
print('delta histogram',sorted(counts.items()))
print('cycles',sorted(lengths.items()),'states',len(seen),'elastic',counts[0])
