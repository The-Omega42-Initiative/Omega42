import numpy as np
from itertools import product
V=list(product(range(3),repeat=3)); n=27
A=np.array([[sum(a!=b for a,b in zip(x,y))==1 for y in V] for x in V],float); L=6*np.eye(n)-A
rounds=[[(i,j) for i,x in enumerate(V) for j,y in enumerate(V) if x[d]==a and y[d]==b and all(x[k]==y[k] for k in range(3) if k!=d)] for d in range(3) for a,b in [(0,1),(0,2),(1,2)]]
assert len(set(e for r in rounds for e in r))==81
P=[]
for l in [0,3,6,9]:
 p=np.eye(n)
 for m in [0,3,6,9]:
  if m!=l:p=p@(L-m*np.eye(n))/(l-m)
 P.append(p)
def gate(z,r,kind,sign=1):
 z=z.copy()
 for i,j in r:
  a,b=z[i],z[j]
  if kind=='A':z[i]=a*np.exp(-sign*1j*np.pi/2*abs(b)**2/2);z[j]=b*np.exp(-sign*1j*np.pi/2*abs(a)**2/2)
  else:
   c=np.cos(np.pi/4);s=sign*np.sin(np.pi/4);z[i]=c*a-s*b;z[j]=s*a+c*b
 return z
schedule=[(r,k) for r in rounds for k in ['A','B']]
def run(z,seq,sign=1):
 for r,k in seq:z=gate(z,r,k,sign)
 return z
def spec(z):return np.array([np.linalg.norm(p@z)**2/2 for p in P])
z=np.zeros(n,complex);z[0]=np.sqrt(2);z[1]=2
w=run(z,schedule);v=run(z,[(r,k) for r in rounds for k in ['B','A']]);lin=run(z,[(r,'B') for r in rounds]);back=run(w,schedule[::-1],-1)
print('initial spectrum',spec(z));print('return spectrum',spec(w));print('reverse error',np.max(abs(back-z)));print('order difference',np.linalg.norm(w-v));print('nonlinear vs linear',np.linalg.norm(w-lin));print('total action',np.linalg.norm(w)**2/2);print('support',sum(abs(w)>1e-10))
assert abs(np.linalg.norm(w)**2/2-3)<1e-12 and np.max(abs(back-z))<1e-12
assert np.linalg.norm(spec(w)-spec(z))>0.1 and np.linalg.norm(w-v)>0.1
# Translation symmetry audit for a cyclic shift of first coordinate.
perm=[V.index(((x[0]+1)%3,x[1],x[2])) for x in V]
def shift(z):
 out=np.empty_like(z);out[perm]=z;return out
err=np.linalg.norm(run(shift(z),schedule)-shift(w));print('translation defect',err)
assert err>0.1
print('PASS (numerical tolerance 1e-12 for conservation and inverse)')
