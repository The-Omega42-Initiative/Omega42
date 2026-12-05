from itertools import product, combinations_with_replacement
from collections import Counter, deque
V=list(product(range(3),repeat=3)); ix={v:i for i,v in enumerate(V)}
def perm(f): return [ix[f(v)] for v in V]
gens=[]
for i in range(3):
 gens.append(perm(lambda v:tuple((x+(j==i))%3 for j,x in enumerate(v))))
 gens.append(perm(lambda v:tuple((-x if j==i else x)%3 for j,x in enumerate(v))))
 for k in range(3):
  if i!=k: gens.append(perm(lambda v:tuple((x+(v[k] if j==i else 0))%3 for j,x in enumerate(v))))
remaining=set(combinations_with_replacement(range(27),4)); total=len(remaining); orbits=[]
while remaining:
 seed=min(remaining); remaining.remove(seed); queue=deque([seed]); orbit=[seed]
 while queue:
  a=queue.popleft()
  for g in gens:
   b=tuple(sorted(g[i] for i in a))
   if b in remaining: remaining.remove(b); queue.append(b); orbit.append(b)
 typ=tuple(sorted(Counter(seed).values(),reverse=True)); orbits.append((typ,len(orbit),seed))
assert sum(x[1] for x in orbits)==total
print('monomials',total,'orbits',len(orbits));print(*orbits,sep='\n')
