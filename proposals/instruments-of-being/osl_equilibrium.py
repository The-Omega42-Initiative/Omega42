from itertools import product, combinations
import numpy as np
P=list(product(range(3),repeat=3)); ix={p:i for i,p in enumerate(P)}
L=np.array(sorted({tuple(sorted((i,j,ix[tuple((-a-b)%3 for a,b in zip(P[i],P[j]))]))) for i,j in combinations(range(27),2)}))
def energy(X):
 u=X[L[:,1]]-X[L[:,0]];v=X[L[:,2]]-X[L[:,0]]
 return np.sum(np.sum(u*u,1)*np.sum(v*v,1)-np.sum(u*v,1)**2)
def verify():
 X=np.array(P,dtype=float)-1; X/=np.sqrt(54)
 Y=np.zeros_like(X);Y[:,0]=X[:,0]*np.sqrt(3)
 Z=X.copy();Z[:,1:]*=.01;Z/=np.linalg.norm(Z)
 for A in (X,Y,Z): print('rank',np.linalg.matrix_rank(A),'energy',energy(A),'trace',np.sum(A*A))
 if not (abs(energy(Y))<1e-12 and energy(Z)<energy(X) and np.linalg.matrix_rank(Z)==3):raise RuntimeError('collapse test')
 print('PASS')
if __name__=='__main__':verify()
