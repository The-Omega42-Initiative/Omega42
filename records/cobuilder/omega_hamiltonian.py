import numpy as np
from itertools import product
for n in (8,24):
 U=np.roll(np.eye(n),1,axis=0); K=2*np.eye(n)-U-U.T
 for g in (0,.25,1,2):
  H=g*K
  if not np.allclose(H@U,U@H) or not np.allclose(H.sum(1),0):raise RuntimeError('symmetry')
  if not np.allclose(np.linalg.eigvalsh(H),sorted(4*g*np.sin(np.pi*np.arange(n)/n)**2)):raise RuntimeError('spectrum')
 # reciprocal local symmetric coefficients: n diagonal and n edges; invariance and zero rows
 M=[]
 for i in range(n):
  r=np.zeros(2*n);r[i]=1;r[(i+1)%n]=-1;M.append(r)
  r=np.zeros(2*n);r[n+i]=1;r[n+(i+1)%n]=-1;M.append(r)
  r=np.zeros(2*n);r[i]=1;r[n+i]=1;r[n+(i-1)%n]=1;M.append(r)
 rank=np.linalg.matrix_rank(M)
 if rank!=2*n-1:raise RuntimeError('rank')
 print(n,'constraint rank',rank,'nullity',2*n-rank,'spectral checks 4')
 # real symmetric H cannot exponentiate to nonsymmetric U
 if np.allclose(U,U.T):raise RuntimeError('shift symmetric')
print('PASS')
