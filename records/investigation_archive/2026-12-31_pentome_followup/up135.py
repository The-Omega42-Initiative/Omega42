import numpy as np
from itertools import product
from scipy.optimize import root
from scipy.linalg import eigvals
V=list(product(range(3),repeat=3)); W=list(product(range(3),repeat=2))
def lap(V):
 A=np.array([[sum(a!=b for a,b in zip(x,y))==1 for y in V] for x in V],float); return np.diag(A.sum(1))-A
L=lap(V); Q=lap(W)
for G in [30,60,120,240,480]:
 def fun(y):
  f=y[:-1]; nu=y[-1]; return np.r_[Q@f/G-f**3-nu*f,3*f@f-1]
 y=np.zeros(10);y[0]=1/np.sqrt(3);y[-1]=-1/3
 r=root(fun,y,tol=1e-11); f=r.x[:-1];mu=3+G*r.x[-1];u=np.array([np.exp(2j*np.pi*a/3)*f[W.index((b,c))] for a,b,c in V]);res=max(abs(L@u-G*abs(u)**2*u-mu*u)); assert res<1e-8
 D=L-mu*np.eye(27)-2*G*np.diag(abs(u)**2);B=-G*np.diag(u*u);M=-1j*np.block([[D,B],[-B.conj(),-D.conj()]])
 ev=eigvals(M);print(G, 'retention',3*f[0]**2,'current',np.sqrt(3)*f[0]**2,'residual',res,'growth',max(ev.real))
