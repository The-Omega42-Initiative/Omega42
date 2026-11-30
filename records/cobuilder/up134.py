import numpy as np
from itertools import product
from scipy.linalg import eigvals
V=list(product(range(3),repeat=3)); A=np.array([[sum(a!=b for a,b in zip(x,y))==1 for y in V] for x in V],float); L=6*np.eye(27)-A
# Exact plane wave on one coordinate, uniform magnitude: full field
for G in [3,30,60,120]:
 u=np.exp(2j*np.pi*np.array(V)[:,0]/3)/np.sqrt(27); mu=3-G/27
 D=L-mu*np.eye(27)-2*G*np.diag(abs(u)**2); B=-G*np.diag(u*u)
 M=-1j*np.block([[D,B],[-B.conj(),-D.conj()]])
 print('plane',G,np.max(abs(L@u-G*abs(u)**2*u-mu*u)),max(eigvals(M).real))
# exact isolated triangle, circulating state
for G in [1,3,6,12,30,60,120]:
 u=np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3); L3=3*np.eye(3)-np.ones((3,3)); mu=3-G/3
 D=L3-mu*np.eye(3)-2*G*np.diag(abs(u)**2); B=-G*np.diag(u*u)
 M=-1j*np.block([[D,B],[-B.conj(),-D.conj()]])
 print('triad',G,max(eigvals(M).real),np.round(eigvals(M),6))
assert np.allclose(sum(u),0)
print('PASS')
