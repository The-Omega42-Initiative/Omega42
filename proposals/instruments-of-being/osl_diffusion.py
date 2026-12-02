import numpy as np
from itertools import product
from scipy.optimize import minimize
from osl_individuality import evaluate

def diffusion(X,p):
 d=np.linalg.norm(X[:,None]-X[None,:],axis=2); mask=~np.eye(len(X),dtype=bool)
 W=np.zeros_like(d); W[mask]=d[mask]**(-p); W/=W.sum()/len(X)
 L=np.diag(W.sum(1))-W; G=np.linalg.pinv(L,hermitian=True); H=np.eye(len(X))-np.ones_like(L)/len(X)
 if np.linalg.norm(L@G-H)>1e-8: raise RuntimeError('inverse')
 return d,L,G

def verify():
 rng=np.random.default_rng(42);rng.normal(size=81);z=rng.normal(size=81)
 res=minimize(evaluate,z,jac=True,method='L-BFGS-B',options={'maxiter':3000,'gtol':1e-10,'ftol':1e-15})
 X=res.x.reshape(27,3); X=X-X.mean(0);X/=np.linalg.norm(X)
 for name,Y in [('grid',np.array(list(product(range(3),repeat=3)),float)-1),('equilibrium',X)]:
  for p in [0,1,2,3,4]:
   d,L,G=diffusion(Y,p);m=np.triu_indices(27,1);a=1/d[m];b=G[m];corr=np.corrcoef(a,b)[0,1] if p else float('nan');w=np.linalg.eigvalsh(L)
   if p==0 and np.max(abs(G-(np.eye(27)-np.ones((27,27))/27)*26/27))>1e-10:raise RuntimeError('uniform control')
   perm=rng.permutation(27);_,_,Gp=diffusion(Y[perm],p)
   if not np.allclose(Gp,G[np.ix_(perm,perm)],atol=1e-9):raise RuntimeError('covariance')
   print(name,p,'corr',corr,'gap',w[1])
 print('PASS')
if __name__=='__main__':verify()
