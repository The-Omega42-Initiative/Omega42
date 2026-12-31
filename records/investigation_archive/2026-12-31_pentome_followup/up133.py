import numpy as np
from itertools import product
from scipy.optimize import root
V=np.array(list(product(range(3),repeat=3)))
L=6*np.eye(27)-(np.sum(V[:,None]!=V[None,:],axis=2)==1).astype(float)
for d in (1,2,3):
 j=np.where(np.all(V==[1]*d+[0]*(3-d),axis=1))[0][0]
 for G in (30,60,120):
  u=np.zeros(27);u[0]=1/np.sqrt(2);u[j]=-u[0]
  def f(v):
   q=v[:-1];return np.r_[L@q/G-q**3-v[-1]*q,q@q-1]
  r=root(f,np.r_[u,-.5],tol=1e-12);u=r.x[:-1];mu=r.x[-1]*G
  B=L-mu*np.eye(27)-G*np.diag(u*u); C=L-mu*np.eye(27)-3*G*np.diag(u*u)
  M=np.block([[np.zeros_like(L),B],[-C,np.zeros_like(L)]])
  eig=np.linalg.eigvals(M);growth=max(eig.real);res=max(abs(f(r.x)))
  assert res<1e-10
  print(d,G,'res',format(res,'.2e'),'growth',format(growth,'.3e'),'pair action',format(u[0]**2+u[j]**2,'.8f'),'mu',format(mu,'.6f'))
