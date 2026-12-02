import numpy as np
from osl_individuality import P,ix
perm=np.array([ix[(b,c,(a+b+c)%3)] for a,b,c in P])
def projector(k):
 t=2*np.pi*k/13; R=np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]])
 def project(x):
  X=x.reshape(27,3);Y=np.zeros_like(X);a=X.copy();M=np.eye(3)
  for j in range(13):
   Y+=a@M;a=a[perm];M=M@R
  Y/=13;Y-=Y.mean(0);return Y.ravel()
 return np.column_stack([project(e) for e in np.eye(81)])
def run():
 rng=np.random.default_rng(42)
 for k in range(1,7):
  A=projector(k);err=np.linalg.norm(A@A-A);rank=np.linalg.matrix_rank(A,tol=1e-9)
  if err>1e-10 or rank!=6 or np.linalg.norm(A-A.T)>1e-10:raise RuntimeError('projection')
  if np.linalg.norm((np.eye(81)-A)@rng.normal(size=81))<1:raise RuntimeError('negative control')
  print(k,rank,err,flush=True)
 print('PASS')
if __name__=='__main__':run()
