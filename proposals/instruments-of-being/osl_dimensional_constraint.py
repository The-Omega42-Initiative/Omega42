"""Experimental dimensional constraint instrument; NumPy required."""
import numpy as np
from itertools import product
P=np.array(list(product(range(3),repeat=3)))
H=np.eye(27)-np.ones((27,27))/27
def gram(D): return -H@D@H/2
def dimension(G): return int(np.linalg.matrix_rank(G,1e-8))
def constrain(G,d=3):
    e=np.linalg.eigvalsh(G)
    return float(np.sum(np.minimum(e,0)**2)+np.sum(np.maximum(e[:-d],0)**2)) if d else float(np.sum(e**2))
def embed(G,d=3):
    e,V=np.linalg.eigh(G);return V[:,-d:]*np.sqrt(np.maximum(e[-d:],0))
def tangent(X):
    U,s,_=np.linalg.svd(H@X,full_matrices=False);U=U[:,s>1e-8];Q=H-U@U.T
    return lambda Z:H@Z@H-Q@Z@Q
def normal(X):
    t=tangent(X);return lambda Z:H@Z@H-t(Z)
def verify():
    X=H@P;D=np.sum((X[:,None]-X[None,:])**2,axis=2);G=gram(D)
    if dimension(G)!=3 or not np.allclose(embed(G)@embed(G).T,G):raise ValueError('metric')
    dirs=[p for p in P if any(p) and p[np.flatnonzero(p)[0]]==1]
    V=np.column_stack([f(2*np.pi*(P@p)/3)*np.sqrt(2/27) for p in dirs for f in (np.cos,np.sin)])
    if not np.allclose(V.T@V,np.eye(26)):raise ValueError('Fourier')
    print('rank 3; 13 direction planes')
if __name__=='__main__':verify()
