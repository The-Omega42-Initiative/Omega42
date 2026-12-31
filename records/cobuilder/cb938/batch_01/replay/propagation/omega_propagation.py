import numpy as np

def solve(rho):
    n=rho.shape[0]; a=4*np.sin(np.pi*np.arange(n)/n)**2
    L=a[:,None,None]+a[None,:,None]+a[None,None,:]; L[0,0,0]=1
    f=np.fft.fftn(rho); f[0,0,0]=0
    return np.fft.ifftn(f/L).real

def lap(u):
    return sum(2*u-np.roll(u,1,j)-np.roll(u,-1,j) for j in range(3))
for n in (9,27,81):
    d=np.zeros((n,n,n));d[0,0,0]=1;d-=d.mean();u=solve(d)
    v=np.roll(d,2,0);err=np.max(np.abs(lap(u)-d));sup=np.max(np.abs(solve(d+v)-u-solve(v)))
    if err>1e-10 or sup>1e-10 or abs(u.mean())>1e-10:raise RuntimeError('certificate')
    print(n,err,sup,[(r,round(float(4*np.pi*r*r*(u[r,0,0]-u[r+1,0,0])),6)) for r in range(1,min(8,n//2))])
