from itertools import permutations,product
from random import Random
G=list(permutations(range(3))); I=G[0]
def mul(a,b):return tuple(a[b[i]] for i in range(3))
def inv(a):return tuple(a.index(i) for i in range(3))
def compress(n,edges,B):
 adj=[[] for _ in range(n)]
 for u,v,g in edges:adj[u].append((v,g));adj[v].append((u,inv(g)))
 p={};root={};groups={};loops={}
 for s in range(n):
  if s in p:continue
  p[s]=I;root[s]=s;stack=[s]
  while stack:
   u=stack.pop()
   for v,g in adj[u]:
    if v not in p:p[v]=mul(g,p[u]);root[v]=s;stack.append(v)
 for u,v,g in edges:
  h=mul(inv(p[v]),mul(g,p[u]));loops.setdefault(root[u],set()).add(h)
 for b in B:groups.setdefault(root[b],[]).append(b)
 return [(s,[(b,p[b]) for b in groups.get(s,[])],tuple(sorted(loops.get(s,{I})))) for s in sorted(set(root.values()))]
def projection(summary,B):
 rows=[{}]
 for s,bs,hs in summary:
  allowed=[x for x in range(3) if all(h[x]==x for h in hs)]
  rows=[dict(r,**{str(b):p[x] for b,p in bs}) for r in rows for x in allowed]
 return {tuple(r[str(b)] for b in B) for r in rows}
def test():
 r=Random(42);count=0;nonflat=0;nonflat_sat=0
 for k in range(240):
  n=5;edges=[(r.randrange(n),r.randrange(n),r.choice(G)) for _ in range(k%9)];B=sorted(r.sample(range(n),k%6));s=compress(n,edges,B)
  exact={tuple(x[b] for b in B) for x in product(range(3),repeat=n) if all(x[v]==g[x[u]] for u,v,g in edges)}
  if projection(s,B)!=exact:raise RuntimeError(k)
  curved=any(h!=I for _,_,hs in s for h in hs);nonflat+=curved;nonflat_sat+=curved and bool(exact);count+=1
 print(count,'exact projections;',count*3**5,'assignments;',nonflat,'nontrivial holonomy;',nonflat_sat,'nontrivial yet satisfiable')
 a=(1,0,2);b=(0,2,1);h=mul(mul(mul(a,b),inv(a)),inv(b));print('commutator',h)
 if h==I:raise RuntimeError('commutator')
if __name__=='__main__':test()
