import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
from osl_individuality import evaluate,P
def verify():
 rng=np.random.default_rng(42);rng.normal(size=81)
 z=rng.normal(size=(27,3)).ravel()
 res=minimize(evaluate,z,jac=True,method='L-BFGS-B',options={'maxiter':3000,'gtol':1e-10,'ftol':1e-15})
 X=res.x.reshape(27,3).copy();X-=X.mean(0);X/=np.linalg.norm(X);z=X.ravel();h=5e-6
 H=np.column_stack([(evaluate(z+h*v)[1]-evaluate(z-h*v)[1])/(2*h) for v in np.eye(81)]);H=(H+H.T)/2
 R=np.array([np.cross(X,e).ravel() for e in np.eye(3)])
 Q=null_space(np.vstack([np.tile(np.eye(3),(1,27)),z,R]));K=Q.T@H@Q;w=np.linalg.eigvalsh(K)
 f=np.zeros((27,3));f[13,0]=1;f=Q.T@f.ravel();u=Q@np.linalg.solve(K,f);err=np.linalg.norm(Q.T@H@u-f)
 d=np.linalg.norm(X-X[13],axis=1);a=np.linalg.norm(u.reshape(27,3),axis=1);mask=np.arange(27)!=13
 print('energy',res.fun,'gradient',np.linalg.norm(evaluate(z)[1]),'dimension',Q.shape[1],'min,max',w[[0,-1]],'rotation residual',np.linalg.norm(H@R.T),'solve residual',err,'correlation',np.corrcoef(d[mask],a[mask])[0,1],'nonlocal norm',np.linalg.norm(a[mask]))
 if Q.shape[1]!=74 or w[0]<=0 or err>1e-8 or np.linalg.norm(H@R.T)>1e-6:raise RuntimeError('response verification')
 if np.linalg.norm(Q.T@np.tile([1.,0,0],27))>1e-10:raise RuntimeError('translation leakage')
 print('PASS')
if __name__=='__main__':verify()
