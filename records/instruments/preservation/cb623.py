# CB623, ChatGPT research Co-Builder. Run python cb623.py; requires networkx 3.x.
from collections import Counter
import random, networkx as nx
q=27;n=q*q
def add(a,b):return sum(((a//3**i+b//3**i)%3)*3**i for i in range(3))
def mul(a,b):
 c=[0]*5
 for i in range(3):
  for j in range(3):c[i+j]+=(a//3**i%3)*(b//3**j%3)
 for k in (4,3):c[k-2]+=c[k];c[k-3]-=c[k]
 return sum(c[i]%3*3**i for i in range(3))
def transform(v,t,j):
 a,b=v%q,v//q
 for _ in range(j):a,b=b,add(a,b)
 return mul(a,t)+q*mul(b,t)
H={(transform(1,t,j)%q,transform(1,t,j)//q) for t in range(1,q) for j in range(4)}
G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from((v,add(v%q,a)+q*add(v//q,b)) for v in range(n) for a,b in H)
assert len(H)==104 and G.number_of_edges()==37908
P={}; reps=[]
for v in range(1,n):
 if v in P:continue
 paths=list(nx.edge_disjoint_paths(G,0,v,cutoff=104));assert len(paths)==104
 reps.append(v)
 for t in range(1,q):
  for j in range(4):
   w=transform(v,t,j);P[w]=[[transform(x,t,j) for x in p] for p in paths]
assert len(P)==728
for v,paths in P.items():
 edges=[tuple(sorted((a,b))) for p in paths for a,b in zip(p,p[1:])];assert len(edges)==len(set(edges)) and all(G.has_edge(*e) for e in edges) and all(p[0]==0 and p[-1]==v for p in paths)
print('representatives',reps,'certified paths',sum(map(len,P.values())), 'length census',dict(Counter(len(p)-1 for ps in P.values() for p in ps)),flush=True)
r=random.Random(42); z=[0]+[r.randrange(9) for _ in range(n-1)]; E=sorted(tuple(sorted(e)) for e in G.edges); y0={ (a,b):(z[b]-z[a])%9 for a,b in E}; star=sorted(tuple(sorted((0,w))) for w in G[0]);
def decode(y):
 out=[0];ties=0
 for v in range(1,n):
  c=Counter(sum(y[a,b] if a<b else -y[b,a] for a,b in zip(p,p[1:]))%9 for p in P[v]); m=c.most_common();out.append(m[0][0]);ties+=m[0][1]==m[1][1] if len(m)>1 else 0
 return sum(a!=b for a,b in zip(out,z)),ties
for k in [0,15,16,51,52,53]:
 for mode in ['random','root-star']:
  y=y0.copy()
  for e in (r.sample(E,k) if mode=='random' else star[:k]):y[e]=(y[e]+1)%9
  print(k,mode,decode(y),flush=True)
# Exact midpoint certificate: shift root alone by -1, equivalent to +1 on every other vertex with root anchored.
y=y0.copy()
for e in star[:52]:y[e]=(y[e]+1)%9
alt={e:(v+int(e in star))%9 for e,v in y0.items()}
assert sum(y[e]!=y0[e] for e in E)==sum(y[e]!=alt[e] for e in E)==52
print('midpoint distances 52,52')
