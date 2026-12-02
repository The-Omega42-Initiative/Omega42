from itertools import product, combinations
import numpy as np
from scipy.optimize import minimize
P=list(product(range(3),repeat=3)); ix={p:i for i,p in enumerate(P)}
I,J=np.array(list(combinations(range(27),2))).T
L=np.array(sorted({tuple(sorted((i,j,ix[tuple((-a-b)%3 for a,b in zip(P[i],P[j]))]))) for i,j in zip(I,J)}))
def evaluate(z,eta=.03,mu=.001):
 X=z.reshape(27,3); X=X-X.mean(0); n=np.linalg.norm(X); X=X/n
 G=X.T@X; e=np.sum(G*G); g=4*X@G
 a,b,c=L.T;u=X[b]-X[a];v=X[c]-X[a];uu=np.sum(u*u,1);vv=np.sum(v*v,1);s=np.sum(u*v,1)
 area=np.sum(uu*vv-s*s);p=2*(vv[:,None]*u-s[:,None]*v);q=2*(uu[:,None]*v-s[:,None]*u)
 np.add.at(g,b,eta*p);np.add.at(g,c,eta*q);np.add.at(g,a,-eta*(p+q))
 d=X[I]-X[J];ds=np.sum(d*d,1)
 if np.min(ds)<=0:return np.inf,np.zeros_like(z)
 R=-np.mean(np.log(13*ds));f=-2*mu/len(I)*d/ds[:,None];np.add.at(g,I,f);np.add.at(g,J,-f)
 g=(g-X*np.sum(g*X))/n;g-=g.mean(0)
 return e+3/7+eta*area+mu*R,g.ravel()
def verify():
 rng=np.random.default_rng(42)
 for X in [np.array(P,dtype=float)-1,rng.normal(size=(27,3))]:
  z=X.ravel();v=rng.normal(size=z.shape);h=1e-6;e,g=evaluate(z)
  if not np.isclose((evaluate(z+h*v)[0]-evaluate(z-h*v)[0])/(2*h),g@v,atol=1e-7):raise RuntimeError('gradient')
  res=minimize(evaluate,z,jac=True,method='L-BFGS-B',options={'maxiter':3000,'gtol':1e-10,'ftol':1e-15});Y=res.x.reshape(27,3);Y-=Y.mean(0);Y/=np.linalg.norm(Y);ds=np.sum((Y[I]-Y[J])**2,1)
  if min(ds)<=0 or np.linalg.matrix_rank(Y)!=3:raise RuntimeError('separation')
  print('energy',res.fun,'min_d2',min(ds),'eigenvalues',np.linalg.eigvalsh(Y.T@Y),'gradient',np.linalg.norm(res.jac),'success',res.success)
if __name__=='__main__':verify()
