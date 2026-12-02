import numpy as np
from scipy.optimize import minimize
from osl_individuality import evaluate,I,J,P
from osl_persistent_unity import field
MU=.001; GAMMA=.0001; ALPHA=.1
rho=np.eye(27)[0]-np.eye(27)[26]
def fun(z):
 e,g=evaluate(z,mu=0); X=z.reshape(27,3); X=X-X.mean(0); n=np.linalg.norm(X); X=X/n
 d=X[I]-X[J]; s=np.sum(d*d,1); R=np.mean(1/(13*s))-1
 f=-2*MU/351/13*d/s[:,None]**2; k=np.zeros_like(X);np.add.at(k,I,f);np.add.at(k,J,-f);k=(k-X*np.sum(k*X))/n;k-=k.mean(0)
 v,h,_=field(z,rho,ALPHA);return e+MU*R+GAMMA*v,g+k.ravel()+GAMMA*h
if __name__=='__main__':
 rng=np.random.default_rng(42);z=rng.normal(size=81);v=rng.normal(size=81);h=1e-6;err=abs((fun(z+h*v)[0]-fun(z-h*v)[0])/(2*h)-fun(z)[1]@v)
 grid=(np.array(P,float)-1).ravel(); upper=fun(grid)[0]; B=26*GAMMA/(27*ALPHA); lower=11/14-B; D=(1/(13*351*(1+(upper-16/21+B)/MU)))**.5
 print('gradient error',err,'upper',upper,'other rank lower',lower,'separation bound',D)
 if err>1e-7 or upper>=lower:raise RuntimeError('certificate')
 for z in [grid,z]:
  res=minimize(fun,z,jac=True,method='L-BFGS-B',options={'maxiter':3000,'ftol':1e-15,'gtol':1e-10});X=res.x.reshape(27,3);X=X-X.mean(0);X/=np.linalg.norm(X);d=np.min(np.linalg.norm(X[I]-X[J],axis=1));g=np.linalg.norm(res.jac);print('opt',res.fun,d,g,res.success)
  if g>1e-6 or d<D or res.fun>upper:raise RuntimeError('optimization')
 print('PASS')
