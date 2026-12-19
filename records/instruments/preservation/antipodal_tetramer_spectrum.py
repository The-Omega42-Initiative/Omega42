import numpy as np
from scipy.sparse.linalg import eigsh,LinearOperator
for L in [8,24]:
 j=np.arange(L);k=4*np.sin(np.pi*j/L)**2;a=np.where(j%2,2,k)
 for N in [2,3,4]:
  q=np.indices((L,)*(N-1))
  D=lambda x:(x%L==0).astype(float)-(x%L==L//2).astype(float)
  V=sum(D(x) for x in q)+sum(D(q[i]-q[h]) for i in range(N-1) for h in range(i));shape=V.shape
  for typ in ['A','B']:
   K=(a if typ=='A' else k)[(-q.sum(axis=0))%L]+k[q].sum(axis=0)
   for g in [4,16]:
    def mv(v):return (np.fft.ifftn(K*np.fft.fftn(v.reshape(shape))).real+g*V*v.reshape(shape)).ravel()
    e,v=eigsh(LinearOperator((V.size,V.size),matvec=mv,dtype=float),k=1,which='SA',tol=1e-10,v0=np.ones(V.size))
    print(L,N,typ,g,e[0],np.linalg.norm(mv(v[:,0])-e[0]*v[:,0]))
