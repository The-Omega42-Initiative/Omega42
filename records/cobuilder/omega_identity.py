from collections import Counter
from itertools import product
P=list(product(range(9),repeat=2))
def T(x):a,b=x;return b,(a+b)%9
def norm(x):a,b=x;return (a*a+a*b-b*b)%9
orbits=[];seen=set()
for x in P:
 if x in seen:continue
 o=[];y=x
 while y not in seen:o.append(y);seen.add(y);y=T(y)
 orbits.append(o)
for o in orbits:print(len(o),o[0],Counter(norm(x) for x in o))
for x in P:
 if norm(T(x))!=(-norm(x))%9:raise RuntimeError('norm')
labels={x:i for i,o in enumerate(orbits) for x in o}
for i,o in enumerate(orbits):
 print(i,[dict(sorted(Counter(labels[((a+c)%9,(b+d)%9)] for a,b in o for c,d in p).items())) for p in orbits])
print('orbit lengths',sorted(map(len,orbits)))
