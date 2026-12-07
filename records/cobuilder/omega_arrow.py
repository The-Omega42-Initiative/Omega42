from itertools import product
from collections import Counter
from math import log2
W=list(product(range(9),repeat=2))
def T(x):return x[1],sum(x)%9
def step(z):
 a,b,u,v=z
 return b,(a+b)%9,(u+a)%9,(v+b)%9
def inv(z):
 b,c,u,v=z;a=(c-b)%9
 return a,b,(u-a)%9,(v-b)%9
def H(xs):
 c=Counter(xs);n=sum(c.values());return -sum(v/n*log2(v/n) for v in c.values())
for z in product(range(9),repeat=4):
 if inv(step(z))!=z:raise RuntimeError('inverse')
z=[(*x,0,0) for x in W]
for t in range(25):
 print(t,round(H([p[2:] for p in z]),9),len(set(p[2:] for p in z)))
 if t==24 and z!=[(*x,0,0) for x in W]:raise RuntimeError('closure')
 z=list(map(step,z))
