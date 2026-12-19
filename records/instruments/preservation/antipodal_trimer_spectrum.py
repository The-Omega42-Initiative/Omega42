import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
for L in [24,72,216]:
 j=np.arange(L); k=4*np.sin(np.pi*j/L)**2; a=np.where(j%2,2,k); q,r=np.meshgrid(j,j,indexing='ij')
 D=lambda x:(x%L==0).astype(float)-(x%L==L//2).astype(float)
 V=D(q)+D(r)+D(q-r); K=a[(-q-r)%L]+k[q]+k[r]
 for g in [1,4,16]:
  def mv(v):return (np.fft.ifft2(K*np.fft.fft2(v.reshape(L,L))).real+g*V*v.reshape(L,L)).ravel()
  E=eigsh(LinearOperator((L*L,L*L),matvec=mv,dtype=float),k=1,which='SA',tol=1e-9,return_eigenvectors=False)[0]
  eKK=4-np.sqrt(16+g*g); eAK=4-np.sqrt(10+np.sqrt(36+g**4))
  print(L,g,E,eKK,eAK,min(eKK,eAK)-E)
