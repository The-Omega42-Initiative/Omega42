import numpy as np
from itertools import product,combinations
# ring operations, independent scalar recurrence
q=9
def mul(x,y):
 a,b=np.moveaxis(np.asarray(x),-1,0);c,d=np.moveaxis(np.asarray(y),-1,0);return np.stack(((a*c+b*d)%q,(a*d+b*c+b*d)%q),-1)
phi=[np.array([1,0])]
for i in range(23):phi.append(mul(phi[-1],[0,1]))
p=mul(mul((phi[2]+phi[4])%9,[5,0]),phi[21]); K={(1,0):np.array([1,0]),(-1,0):np.array([1,0]),(0,1):-p,(0,-1):-p}
rng=np.random.default_rng(42); f=np.zeros((27,9,2),int);f[:2]=rng.integers(0,9,(2,9,2))
for t in range(1,26):f[t+1]=(mul(p,np.roll(f[t],1,axis=0)+np.roll(f[t],-1,axis=0))-f[t-1])%9
D=lambda P,i:{e:c*e[i] for e,c in P.items()}
O=lambda P,g:sum(mul(c,np.roll(g,tuple(-i for i in e),axis=(0,1))) for e,c in P.items())%9
V=[D(K,i) for i in range(2)]; t,x=np.indices((27,9)); M=lambda g:(t[...,None]*O(V[1],g)-x[...,None]*O(V[0],g))%9
sl=slice(6,-6);assert not O(K,f)[sl].any();assert not O(K,M(f))[sl].any()
for c in range(2):
 lhs=(M(O(V[c],f))-O(V[c],M(f)))%9;rhs=(O(V[0],O(D(V[c],1),f))-O(V[1],O(D(V[c],0),f)))%9
 assert np.array_equal(lhs[sl],rhs[sl]);assert lhs[sl].any();print('operator',c,'nonzero ring entries',np.count_nonzero(np.any(lhs[sl],axis=-1)))
# independent continuous shell: 4-channel trace cos x cos y cos z +/- sin x sin y sin z; sign irrelevant symmetric sampling
rng=np.random.default_rng(7)
for th in [.3,.9]:
 for d in [1,3]:
  out=[]
  for cap in [.025,.05,.1,.2,.4,np.pi]:
   k=rng.uniform(-cap,cap,(4000,d));c=np.cos(th); C=np.cos(k);S=np.sin(k)
   F=np.prod(C,axis=1)+(np.prod(S,axis=1) if d==3 else 0);w=np.arccos(np.clip(c*F,-1,1));V=np.zeros((d+1,len(k)));H=np.zeros((d+1,d+1,len(k)));V[0]=-2*np.sin(w);H[0,0]=-2*np.cos(w)
   for i in range(d):
    other=[j for j in range(d) if j!=i];df=-S[:,i]*np.prod(C[:,other],axis=1)+(C[:,i]*np.prod(S[:,other],axis=1) if d==3 else 0);V[i+1]=-2*c*df;H[i+1,i+1]=2*c*F
    for j in other:
     rem=[l for l in other if l!=j];dd=S[:,i]*S[:,j]*np.prod(C[:,rem],axis=1)+(C[:,i]*C[:,j]*np.prod(S[:,rem],axis=1) if d==3 else 0);H[i+1,j+1]=-2*c*dd
   X=(V/np.sqrt(np.mean(V*V,axis=1))[:,None]).T;num=den=0
   for a,b in combinations(range(d+1),2):
    for j in range(d+1):
     y=V[b]*H[a,j]-V[a]*H[b,j];r=y-X@np.linalg.lstsq(X,y,rcond=None)[0];num+=r@r;den+=y@y
   out.append(np.sqrt(num/den))
  print(th,d,np.array(out), 'powers',np.log2(np.array(out[1:5])/out[:4]))
