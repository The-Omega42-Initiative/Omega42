import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
from osl_robust import fun,P,I,J
def run():
 rng=np.random.default_rng(42)
 for name,z in [('grid',(np.array(P,float)-1).ravel()),('random',rng.normal(size=81))]:
  res=minimize(fun,z,jac=True,method='L-BFGS-B',options={'maxiter':3000,'ftol':1e-15,'gtol':1e-10})
  X=res.x.reshape(27,3);X-=X.mean(0);X/=np.linalg.norm(X);x=X.ravel()
  rigid=np.array([np.tile(e,(27,1)).ravel() for e in np.eye(3)]+[np.cross(X,e).ravel() for e in np.eye(3)]+[x]);Q=null_space(rigid)
  if Q.shape!=(81,74) or np.linalg.norm(fun(x)[1])>1e-6:raise RuntimeError('stationarity or quotient')
  print(name,res.fun,'gradient',np.linalg.norm(fun(x)[1]),'min distance',np.min(np.linalg.norm(X[I]-X[J],axis=1)))
  spectra=[]
  for h in [1e-5,5e-6]:
   H=np.column_stack([(fun(x+h*v)[1]-fun(x-h*v)[1])/(2*h) for v in Q.T]);K=Q.T@H;ev=np.linalg.eigvalsh((K+K.T)/2);spectra.append(ev)
   print(h,'inertia',sum(ev>1e-5),sum(ev< -1e-5),sum(abs(ev)<=1e-5),'extrema',ev[0],ev[-1],'asymmetry',np.linalg.norm(K-K.T))
  if np.max(abs(spectra[0]-spectra[1]))>1e-5:raise RuntimeError('step convergence')
  if np.linalg.norm(Q.T@rigid[0])>1e-10:raise RuntimeError('rigid negative control')
 print('PASS')
if __name__=='__main__':run()
