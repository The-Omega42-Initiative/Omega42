"""Independent real linearization in fixed norm modulo global phase."""
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import block_diag, null_space, eigvals
A=3*np.eye(3)-np.ones((3,3))
I=np.eye(3)
Q=np.kron(A,I)+np.kron(I,A)
L=np.kron(A,np.eye(9))+np.kron(I,Q)
J=np.kron([[0,1],[-1,0]],np.eye(27))
def check(u,mu,g):
 H=L-mu*np.eye(27)-g*np.diag(abs(u)**2)
 assert np.max(abs(H@u))<1e-8
 v=np.r_[u.real,u.imag]
 C=np.vstack([np.diag(u.real),np.diag(u.imag)])
 K=block_diag(H,H)-2*g*C@C.T
 W=null_space(np.vstack((v,J@v)))
 assert W.shape==(54,52) and np.linalg.norm(K@J@v)<1e-8
 z=eigvals(W.T@J@K@W)
 print('G',g,'residual %.2g'%np.max(abs(H@u)),'reduced max real %.4g'%max(z.real),'min |eigenvalue| %.4g'%min(abs(z)))
for dist in (1,2,3):
 print('UP133 distance',dist)
 for g in (30,60,120):
  x=np.zeros(27);x[0]=1/np.sqrt(2);x[sum([9,3,1][:dist])]=-x[0]
  def eq(y):
   f=y[:-1];return np.r_[L@f/g-f**3-y[-1]*f,f@f-1]
  r=least_squares(eq,np.r_[x,-.5],gtol=1e-14,ftol=1e-14,xtol=1e-14)
  check(r.x[:-1],g*r.x[-1],g)
print('UP135 winding')
for g in (30,60,120,240,480):
 def eq(y):
  f=y[:-1];return np.r_[Q@f/g-f**3-y[-1]*f,3*f@f-1]
 r=least_squares(eq,np.r_[1/np.sqrt(3),np.zeros(8),-1/3],gtol=1e-14,ftol=1e-14,xtol=1e-14)
 check(np.kron(np.exp(2j*np.pi*np.arange(3)/3),r.x[:-1]),3+g*r.x[-1],g)
