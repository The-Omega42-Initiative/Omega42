import numpy as np
from itertools import product
from scipy.optimize import root
from scipy.linalg import eigvals
W=list(product(range(3),repeat=2)); Q=np.array([[4 if x==y else -int(sum(a!=b for a,b in zip(x,y))==1) for y in W] for x in W],float)
for G in [30,60,120,240,480]:
 def fun(y):
  f=y[:-1]; return np.r_[Q@f/G-f**3-y[-1]*f,3*f@f-1]
 y=np.zeros(10);y[0]=1/np.sqrt(3);y[-1]=-1/3
 r=root(fun,y,tol=1e-12); f=r.x[:-1]; nu=r.x[-1]; assert max(abs(fun(r.x)))<1e-12
 B=-G*np.diag(f*f); D=Q-G*nu*np.eye(9)+2*B
 # q=0 block: real symmetric Lminus and Lplus; remove phase via orthogonal complement
 _,_,vh=np.linalg.svd(f.reshape(1,-1)); P=vh[1:].T
 lm=P.T@(D-B)@P; lp=P.T@(D+B)@P
 ev0=eigvals(np.block([[np.zeros((8,8)),lm],[-lp,np.zeros((8,8))]]))
 # q=1: particle coordinate momentum 2, hole momentum 0; q=2 conjugate partner
 M=-1j*np.block([[D,B],[-B,-D+3*np.eye(9)]])
 ev=eigvals(M)
 print(G,'q0 growth',max(abs(ev0.real)),'q1 growth',max(abs(ev.real)), 'min Lminus',min(np.linalg.eigvalsh(lm)))
