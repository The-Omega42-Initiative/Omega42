import numpy as np
from itertools import product

def solve(n=3, coupling=1., mass=0.):
    pts=list(product(range(n),repeat=3)); idx={p:i for i,p in enumerate(pts)}
    L=np.zeros((len(pts),len(pts)))
    for i,p in enumerate(pts):
        for axis in range(3):
            for s in (-1,1):
                q=list(p); q[axis]=(q[axis]+s)%n
                L[i,i]+=1; L[i,idx[tuple(q)]]-=1
    d=np.zeros(len(pts)); d[0]=np.log2(9); d-=d.mean()
    K=L+mass**2*np.eye(len(pts))
    u=coupling*np.linalg.pinv(K,hermitian=True)@d
    return pts,L,d,u

def check():
    for n in (3,5):
        for mass in (0.,.5):
            pts,L,d,u=solve(n,1.,mass)
            K=L+mass**2*np.eye(len(pts))
            if np.max(np.abs(K@u-d))>1e-9: raise RuntimeError('response')
            if abs(u.sum())>1e-9: raise RuntimeError('mean')
            if np.max(np.abs(solve(n,2.,mass)[3]-2*u))>1e-9: raise RuntimeError('linearity')
            if not u[0]>max(u[1:]): raise RuntimeError('peak')
            print(n,mass,'residual',np.max(np.abs(K@u-d)), 'peak',u[0])
    print('16/16 checks passed')
if __name__=='__main__': check()
