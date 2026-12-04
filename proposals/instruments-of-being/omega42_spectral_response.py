import numpy as np

def green(n,d,m=0):
    k=np.arange(n)*2*np.pi/n
    lam=sum(2-2*np.cos(a) for a in np.meshgrid(*([k]*d),indexing='ij'))+m*m
    inv=np.zeros_like(lam); np.divide(1,lam,out=inv,where=lam>1e-12)
    return np.fft.ifftn(inv).real

def selftest():
    for d in (2,3):
        g=green(81,d); lap=2*d*g-sum(np.roll(g,s,axis=i) for i in range(d) for s in (-1,1)); target=np.full(g.shape,-1/g.size);target[(0,)*d]+=1
        assert np.max(abs(lap-target))<1e-10
        print(d,[(r,round(float(g[(r,)+(0,)*(d-1)]),8)) for r in (1,2,4,8,16)])
    for m in (0,.5,1):
        g=green(81,3,m); print('mass',m,'G(8)',g[8,0,0])
if __name__=='__main__':selftest()
