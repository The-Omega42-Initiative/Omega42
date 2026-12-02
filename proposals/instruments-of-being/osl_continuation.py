import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
import osl_robust as r

def run():
 x=np.random.default_rng(42).normal(size=81)
 for gamma in [.0001,.0002,.0005,.001,.002,.005,.01,.02]:
  r.GAMMA=gamma
  res=minimize(r.fun,x,jac=True,method='L-BFGS-B',options={'maxiter':3000,'ftol':1e-15,'gtol':1e-10})
  X=res.x.reshape(27,3).copy();X-=X.mean(0);X/=np.linalg.norm(X);x=X.ravel()
  Q=null_space(np.array([np.tile(e,(27,1)).ravel() for e in np.eye(3)]+[np.cross(X,e).ravel() for e in np.eye(3)]+[x]))
  ev=[]
  for h in [1e-5,5e-6]:
   K=Q.T@np.column_stack([(r.fun(x+h*v)[1]-r.fun(x-h*v)[1])/(2*h) for v in Q.T]);ev.append(np.linalg.eigvalsh((K+K.T)/2))
  g=np.linalg.norm(r.fun(x)[1]);err=np.max(abs(ev[0]-ev[1]));d=np.min(np.linalg.norm(X[r.I]-X[r.J],axis=1))
  print(gamma,res.fun,g,d,ev[1][0],sum(ev[1]<-1e-5),err,flush=True)
  if g>1e-6 or err>1e-5 or Q.shape!=(81,74):raise RuntimeError('numerical check')
  if gamma==.0001 and ev[1][0]<=1e-5:raise RuntimeError('baseline regression')
 print('PASS')
if __name__=='__main__':run()
