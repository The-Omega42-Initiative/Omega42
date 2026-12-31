"""Bounded exact permutation-constraint dispatcher; no external dependencies."""
from itertools import product
from random import Random
from hashlib import sha256
import json
VERSION='2'
class Limit(Exception):pass
class Engine:
 def __init__(self,budget=1000000):
  if type(budget)!=int or not 1<=budget<=10000000:raise ValueError('budget')
  self.budget=budget;self.cache={}
 def run(self,n,q,edges,keep=()):
  if type(n)!=int or type(q)!=int or not 1<=n<=100000 or not 2<=q<=81:raise ValueError('domain')
  if len(edges)>200000 or len(keep)>n or len(set(keep))!=len(keep):raise ValueError('size')
  def vertex(v):return type(v)==int and 0<=v<n
  if not all(map(vertex,keep)):raise ValueError('boundary')
  E=[]
  for u,v,p in edges:
   if not vertex(u) or not vertex(v) or len(p)!=q or any(type(x)!=int for x in p) or set(p)!=set(range(q)):raise ValueError('edge')
   E.append((u,v,tuple(p)))
  key=sha256(json.dumps([VERSION,n,q,E,list(keep)],separators=(',',':')).encode()).hexdigest()
  if key in self.cache:return dict(self.cache[key],cached=True)
  work=0
  def tick(k=1):
   nonlocal work
   work+=k
   if work>self.budget:raise Limit()
  try:
   tick(n*q+len(E)*q);adj=[[] for _ in range(n)]
   for u,v,p in E:
    inv=[0]*q
    for i,j in enumerate(p):inv[j]=i
    adj[u].append((v,p));adj[v].append((u,tuple(inv)))
   keep_set=set(keep);seen=set();count=1;witness=[0]*n;boundary=[];components=0
   for root in range(n):
    if root in seen:continue
    components+=1;P={root:tuple(range(q))};stack=[root];allowed=set(range(q));seen.add(root)
    while stack:
     u=stack.pop()
     for v,p in adj[u]:
      tick(q);t=tuple(p[x] for x in P[u])
      if v in P:allowed.intersection_update(i for i in range(q) if t[i]==P[v][i])
      else:P[v]=t;seen.add(v);stack.append(v)
    count*=len(allowed)
    if allowed:
     a=min(allowed)
     for v,p in P.items():witness[v]=p[a]
    B=tuple(v for v in P if v in keep_set);B=tuple(sorted(B));tick(len(B)*len(allowed));boundary.append((B,tuple(sorted({tuple(P[v][a] for v in B) for a in allowed}))))
   if count and not all(witness[v]==p[witness[u]] for u,v,p in E):raise RuntimeError('witness')
   result=dict(status='EXACT',count=count,witness=tuple(witness) if count else None,boundary=tuple(boundary),components=components,work=work,key=key,route='permutation propagation')
   if len(self.cache)>=16:self.cache.pop(next(iter(self.cache)))
   self.cache[key]=result;return dict(result,cached=False)
  except Limit:return dict(status='UNRESOLVED_BUDGET',work=work)
def test():
 r=Random(42);e=Engine();checks=0
 for k in range(300):
  q=2+k%3;n=5;E=[(r.randrange(n),r.randrange(n),tuple(r.sample(range(q),q))) for _ in range(k%9)];B=(0,4)
  a=e.run(n,q,E,B);sol=[x for x in product(range(q),repeat=n) if all(x[v]==p[x[u]] for u,v,p in E)]
  if a['count']!=len(sol):raise RuntimeError(k)
  rows=[{}]
  for vs,rs in a['boundary']:rows=[d|dict(zip(vs,t)) for d in rows for t in rs]
  if {tuple(d[v] for v in B) for d in rows}!={tuple(x[v] for v in B) for x in sol}:raise RuntimeError('projection')
  if not e.run(n,q,E,B)['cached']:raise RuntimeError('cache')
  checks+=1
 for args in [(True,3,[]),(2,3,[(0,1,(0,0,1))]),(2,3,[(-1,1,(0,1,2))]),(2,3,[],(2,))]:
  try:e.run(*args)
  except ValueError:continue
  raise RuntimeError('validation')
 if Engine(1000).run(100,81,[],tuple(range(100)))['status']!='UNRESOLVED_BUDGET':raise RuntimeError('isolated budget')
 if Engine(1).run(2,3,[])['status']!='UNRESOLVED_BUDGET':raise RuntimeError('budget')
 # 1000 components, each 24 vertices; Fibonacci transport with conjugation closure.
 q=81;A=tuple(b*9+(a+b)%9 for a in range(9) for b in range(9));J=tuple(((a+b)%9)*9+(-b)%9 for a in range(9) for b in range(9));E=[]
 for c in range(1000):
  s=24*c
  E.extend((s+i,s+(i+1)%24,A) for i in range(24));E.append((s,s,J))
 a=Engine(10000000).run(24000,q,E)
 if a['count']!=9**1000:raise RuntimeError('challenge')
 print('PASS',checks,'count/projection/cache cases; 4 invalid inputs; budget control')
 print('challenge',a['components'],a['work'],'work units; digits',len(str(a['count'])),'count=9^1000')
 E.append((0,0,tuple((i+1)%81 for i in range(81))))
 if Engine(10000000).run(24000,q,E)['count']!=0:raise RuntimeError('negative control')
 print('PASS contradictory loop control')
if __name__=='__main__':test()
