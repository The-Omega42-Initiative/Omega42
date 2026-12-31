"""Off-axis Green differences for weighted and diagonally coupled CB-208 tori."""
import math
import numpy as np

MODELS = ((1.,1.,1.,0.), (1.,2.,4.,0.), (1.,1.,1.,1.))
DIRECTIONS = ((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(1,0,-1),(1,1,1))


def need(ok,label):
    if not ok: raise RuntimeError(label)


def metric(weights):
    a,b,c,w=weights
    return np.array([[a+w,0,w],[0,b,0],[w,0,c+w]])


def transverse(shape,weights):
    nx,ny,nz=shape;a,b,c,w=weights
    x=2*np.pi*np.arange(nx)[:,None]/nx
    z=2*np.pi*np.arange(nz)[None,:]/nz
    l=4*(a*np.sin(x/2)**2+c*np.sin(z/2)**2+w*np.sin((x+z)/2)**2)
    alpha=2*np.arcsinh(np.sqrt(l.ravel()[1:]/b)/2)
    denom=-np.expm1(-ny*alpha)*2*b*np.sinh(alpha)
    return x,z,alpha,denom


def difference(shape,weights,data,v):
    nx,ny,nz=shape;a,b,c,w=weights
    x,z,alpha,denom=data
    vx,vy,vz=v
    phase=(vx*x+vz*z).ravel()[1:]
    def K(j):
        j=j%ny
        return (np.exp(-alpha*j)+np.exp(-alpha*(ny-j)))/denom
    j=vy%ny;k=(2*vy)%ny
    zero=(k*(ny-k)-j*(ny-j))/(2*b*ny)
    return (np.sum(np.cos(phase)*K(j)-np.cos(2*phase)*K(k))+zero)/(nx*nz)


def continuum(v,M):
    rho=math.sqrt(np.array(v)@np.linalg.solve(M,v))
    return 1/(8*math.pi*math.sqrt(np.linalg.det(M))*rho)


def fft_green(shape,weights):
    nx,ny,nz=shape;a,b,c,w=weights
    x=2*np.pi*np.arange(nx)[:,None,None]/nx
    y=2*np.pi*np.arange(ny)[None,:,None]/ny
    z=2*np.pi*np.arange(nz)[None,None,:]/nz
    l=4*(a*np.sin(x/2)**2+b*np.sin(y/2)**2+c*np.sin(z/2)**2+w*np.sin((x+z)/2)**2)
    inv=np.zeros_like(l);np.divide(1,l,out=inv,where=l>0)
    return np.fft.ifftn(inv).real


def audit():
    cases=0
    shape=(12,9,15)
    for weights in MODELS:
        G=fft_green(shape,weights); data=transverse(shape,weights)
        src=np.full(shape,-1/math.prod(shape));src.flat[0]+=1
        L=np.zeros_like(G)
        for v,w in zip(((1,0,0),(0,1,0),(0,0,1),(1,0,1)),weights):
            L+=w*(2*G-np.roll(G,v,axis=(0,1,2))-np.roll(G,tuple(-a for a in v),axis=(0,1,2)))
        need(np.max(np.abs(L-src))<1e-12,'residual')
        for d in DIRECTIONS:
            for r in (1,2):
                v=tuple(r*a for a in d); x=tuple(a%n for a,n in zip(v,shape));y=tuple(2*a%n for a,n in zip(v,shape))
                need(abs(difference(shape,weights,data,v)-(G[x]-G[y]))<1e-12,'FFT control')
                cases+=1
        # A acts by (i+1,-j,z); each generator goes to itself or its inverse.
        need(np.allclose(G,G[:,(-np.arange(shape[1]))%shape[1],:],atol=1e-13,rtol=0),'reflection')
    print('FFT controls',cases,'differences; 3 residuals; 3 reflection controls')
    for q,r in ((27,3),(81,6),(243,12)):
        shape=(4*q,q,13*q)
        for name,weights in zip(('uniform','weighted','diagonal'),MODELS):
            M=metric(weights);data=transverse(shape,weights)
            ratios=[];raw=[]
            for d in DIRECTIONS:
                v=tuple(r*a for a in d);D=difference(shape,weights,data,v)
                ratios.append(D/continuum(v,M));raw.append(D/continuum(v,np.eye(3)))
            print('q',q,'r',r,name,'metric ratios',*[f'{x:.8f}' for x in ratios], 'raw range',f'{min(raw):.8f}',f'{max(raw):.8f}')
            if q==243:
                need(max(abs(x-1) for x in ratios)<.03,'metric scaling window')
                if name!='uniform':need(max(abs(x-1) for x in raw)>.15,'raw negative control')
            del data
    print('METRIC RESPONSE PASS 42 FFT differences; 63 scaling comparisons')


if __name__=='__main__':audit()
