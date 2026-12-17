import numpy as np
from itertools import product
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2);B=np.block([[0*I,I],[I,0*I]])
worst=0;count=0
for th in [.3,.9,1.4]:
 for k in [(0,0,0),(1,0,0),(1,1,0),(1,2,1)]:
  k=np.array(k)*np.pi/3;A=I.copy()
  for s,t in zip([Z,Y,X],k[::-1]):A=(np.cos(t)*I-1j*np.sin(t)*s)@A
  U=np.block([[np.cos(th)*A,1j*np.sin(th)*I],[1j*np.sin(th)*I,np.cos(th)*A.conj().T]])
  assert np.allclose(U@U.conj().T,np.eye(4));ev,vec=np.linalg.eig(U)
  for e,v in zip(ev,vec.T):
   w=-np.angle(e);v=v/np.linalg.norm(v);err=abs(np.vdot(v,B@v)+np.sin(th)/np.sin(w));worst=max(worst,err);count+=1
 print(th,'rest curvature',1/np.tan(th))
print('modes',count,'max beta error',worst)
# exact bilinear kernel divergence on independently generated scalar solutions mod9
from collections import defaultdict
rng=np.random.default_rng(44)
for d in [1,2,3]:
 shape=(9,)+(5,)*d;zero=(0,)*(d+1);K={(1,)+zero[1:]:1,(-1,)+zero[1:]:1}
 for j in range(d):
  for s in [-1,1]:
   e=list(zero);e[j+1]=s;K[tuple(e)]=-1
 def field():
  f=np.zeros(shape,dtype=np.int64);f[:2]=rng.integers(0,9,(2,)+shape[1:]);
  for t in range(1,8):f[t+1]=(sum(np.roll(f[t],s,j) for j in range(d) for s in [-1,1])-f[t-1])%9
  return f
 f,g=field(),field();V=[defaultdict(int) for _ in zero]
 for e,c in K.items():
  done=list(zero)
  for j,n in enumerate(e):
   for l in (range(n) if n>0 else range(n,0)):
    w=done.copy();w[j]=l;V[j][(tuple(a-b for a,b in zip(w,e)),tuple(w))]+=c*(1 if n>0 else -1)
   done[j]=n
 def shift(f,e):return np.roll(f,tuple(-i for i in e),tuple(range(d+1)))
 T={}
 for a in range(d+1):
  for b in range(d+1):
   T[a,b]=-sum(c*h*shift(f,tuple(i+j for i,j in zip(x,u)))*shift(g,tuple(i+j for i,j in zip(y,v))) for (x,y),c in V[a].items() for (u,v),h in V[b].items())%9
 for b in range(d+1):
  div=sum(np.roll(T[a,b],-1,a)-T[a,b] for a in range(d+1))%9;assert not div[3:-3].any()
 print('scalar kernel conservation',d,'D exact')
