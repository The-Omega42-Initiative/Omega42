# CB628, ChatGPT research Co-Builder; python cb628.py; networkx 3.x, numpy
# Graph construction reuses CB623; single-target decoder, not all-state runtime.
from collections import Counter
import random, networkx as nx, numpy as np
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
E=sorted(tuple(sorted(e)) for e in G.edges); ix={e:i for i,e in enumerate(E)}
P=list(nx.edge_disjoint_paths(G,0,1,cutoff=104)); assert len(P)==104
paths=[[(ix[tuple(sorted((a,b)))],1 if a<b else -1) for a,b in zip(p,p[1:])] for p in P]
assert len({i for p in paths for i,s in p})==sum(map(len,paths))
assert all(p[0]==0 and p[-1]==1 for p in P)
print('graph',n,len(E),'paths',len(P),'lengths',dict(Counter(map(len,paths))),flush=True)
rng=np.random.default_rng(42); z=rng.integers(0,9,(n,2));z[0]=0; states=np.array([(a,b) for a in range(9) for b in range(9)])
truth=tuple(z[1]);ends=np.array(E);diff=(z[ends[:,1]]-z[ends[:,0]])%9
for name,M in [('Fibonacci',[[0,1],[1,1]]),('Alternative',[[0,1],[1,2]]),('Swap',[[0,1],[1,0]]),('Shear',[[1,1],[0,1]])]:
 R=[];row=np.array([1,0]);M=np.array(M)
 for _ in range(24):R.append(row);row=row@M%9
 R=np.array(R);C=states@R.T%9;d=int(np.min(np.count_nonzero(C[1:],axis=1)));D=104*d
 delta=states[1+np.argmin(np.count_nonzero(C[1:],axis=1))]; alt=tuple((z[1]+delta)%9)
 base=diff@R.T%9; shift=delta@R.T%9
 cut=[(ix[tuple(sorted((1,w)))],1 if w<1 else -1) for w in G[1]]
 cells=[(i,t,int(s*shift[t])) for i,s in cut for t in range(24) if shift[t]];assert len(cells)==D
 def decode(y):
  obs=np.full((104,24),-1)
  for j,p in enumerate(paths):
   idx,sign=zip(*p);v=y[list(idx)];valid=np.all(v>=0,axis=0);obs[j,valid]=(np.array(sign)@v[:,valid])%9
  scores=np.count_nonzero((obs[None,:,:]>=0)&(C[:,None,:]!=obs[None,:,:]),axis=(1,2)); best=np.flatnonzero(scores==scores.min());return [tuple(states[i]) for i in best],int(scores.min())
 print(name,'distance',d,D,'truth',truth,'rival',alt,flush=True)
 for e,s in [(0,0),(D//2-1,0),(D//2,0),(D//2+1,0),(D//4,D-2*(D//4)-1),(D//4,D-2*(D//4)),(0,D-1),(0,D)]:
  y=base.copy()
  for i,t,k in cells[:e]:y[i,t]=(y[i,t]+k)%9
  for i,t,k in cells[e:e+s]:y[i,t]=-1
  best,score=decode(y);print('cut',e,s,'best',len(best),'truth',truth in best,'rival',alt in best,'score',score,flush=True)
  if 2*e+s<D:assert best==[truth]
  if 2*e+s==D:assert truth in best and alt in best
  if 2*e+s>D:assert truth not in best
 y=base.copy();flat=y.reshape(-1);inds=rng.choice(flat.size,size=D//2-1+100,replace=False);flat[inds[:D//2-1]]=(flat[inds[:D//2-1]]+1)%9;flat[inds[D//2-1:]]=-1
 best,score=decode(y);print('random',D//2-1,100,'best',len(best),'truth',truth in best,'score',score,flush=True)
