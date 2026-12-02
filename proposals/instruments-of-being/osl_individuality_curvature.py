import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
from osl_individuality import evaluate,P

def curvature(z,h=1e-5):
 X=z.reshape(27,3).copy();X-=X.mean(0);X/=np.linalg.norm(X);z=X.ravel()
 H=np.column_stack([(evaluate(z+h*v)[1]-evaluate(z-h*v)[1])/(2*h) for v in np.eye(81)])
 Q=null_space(np.vstack([np.tile(np.eye(3),(1,27)),z]))
 return np.linalg.eigvalsh(Q.T@((H+H.T)/2)@Q),np.linalg.norm(H-H.T),np.linalg.norm(evaluate(z)[1])
def verify():
 rng=np.random.default_rng(42)
 for X in [np.array(P,dtype=float)-1,rng.normal(size=(27,3))]:
  z=X.ravel();rng.normal(size=z.shape)
  res=minimize(evaluate,z,jac=True,method='L-BFGS-B',options={'maxiter':3000,'gtol':1e-10,'ftol':1e-15})
  for h in [1e-5,5e-6]:
   w,err,g=curvature(res.x,h);tol=1e-5
   print(res.fun,h,'inertia',sum(w>tol),sum(w<-tol),sum(abs(w)<=tol),'lowest',w[:8],'asymmetry',err,'gradient',g)
   if g>1e-6 or sum(abs(w)<=tol)<3:raise RuntimeError('stationarity or symmetry')
if __name__=='__main__':verify()
