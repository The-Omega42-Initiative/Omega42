import numpy as np
for L in [24,72,216]:
 T=np.roll(np.eye(L),1,axis=0); P=np.linalg.matrix_power(T,L//2); B=P@T; K=lambda U:2*np.eye(L)-U-U.T
 H0=1.5*K(T)+.5*K(B); D=np.diag([1 if j==0 else -1 if j==L//2 else 0 for j in range(L)])
 for lam in [0,.5,1,2]:
  H=np.kron(H0+4*D,np.eye(2))+np.kron(np.eye(L),np.diag([0.,2.]))+lam*np.kron(D,np.array([[0,1],[1,0]]))
  e,v=np.linalg.eigh(H); psi=v[:,0].reshape(L,2); rho=psi.T@psi; w=np.linalg.eigvalsh(rho); S=-sum(x*np.log2(x) for x in w if x>1e-15)
  print(L,lam,round(e[0],9),round(rho[1,1],9),round(S,9),np.linalg.norm(H@v[:,0]-e[0]*v[:,0]))
