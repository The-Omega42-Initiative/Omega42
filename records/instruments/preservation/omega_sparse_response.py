"""Gaussian response on CB-202's sparse quotient. Chosen quadratic model, not gravity."""
import math
import numpy as np


def need(ok, label):
    if not ok: raise RuntimeError(label)


def adj(x):
    return sum(np.roll(x,s,axis=a) for a in (0,1) for s in (-1,1))


def green(q, mu):
    h=4*q
    a=2-2*np.cos(2*np.pi*np.arange(h)/h)
    b=2-2*np.cos(2*np.pi*np.arange(q)/q)
    return np.fft.ifft2(1/(mu+a[:,None]+b[None,:])).real


def cyclic_green(q,mu):
    r=2/(2+mu+math.sqrt(mu*(mu+4)))
    j=np.arange(q)
    return (r**j+r**(q-j))/((1-r**q)*math.sqrt(mu*(mu+4)))


def solve_iter(src,mu):
    x=np.zeros_like(src)
    for i in range(20000):
        y=(src+adj(x))/(mu+4)
        if np.max(np.abs(y-x))<1e-14:
            return y,i+1
        x=y
    raise RuntimeError('iteration cap')


def audit(q,mu):
    h=4*q; G=green(q,mu); src=np.zeros((h,q));src[0,0]=1
    need(np.max(np.abs((mu+4)*G-adj(G)-src))<1e-12,'residual')
    need(abs(G.sum()-1/mu)<1e-11,'sum rule')
    need(G.min()>-1e-14,'nonnegative response tolerance')
    i=np.minimum(np.arange(h),h-np.arange(h));j=np.minimum(np.arange(q),q-np.arange(q))
    d=i[:,None]+j[None,:]
    need(np.max(G-(4/(mu+4))**d/mu)<1e-12,'walk bound')
    need(np.max(np.abs(G.sum(axis=0)-cyclic_green(q,mu)))<1e-12,'T-cycle reduction')
    # Reflection in j followed by translation i -> i+1, the A coordinate action.
    def push(x): return np.roll(x[:,(-np.arange(q))%q],1,axis=0)
    need(np.max(np.abs((mu+4)*push(G)-adj(push(G))-push(src)))<1e-12,'A covariance')
    y,it=solve_iter(src,mu)
    need(np.max(np.abs(y-G))<2e-12,'independent iterative solve')
    # Exact quadratic minimization: compare total energy with and without sources.
    b=np.roll(G,2,axis=0); s2=np.roll(src,2,axis=0)
    def E(x,s):return .5*np.sum(x*((mu+4)*x-adj(x)))-np.sum(s*x)
    V=E(G+b,src+s2)-E(G,src)-E(b,s2)
    need(abs(V+G[2,0])<1e-12,'interaction energy')
    need(abs(E(G,src)+G[0,0]/2)<1e-12,'energy identity')
    print('q',q,'mu',mu,'iterations',it,'G0 G1 G2 G4',*[format(G[r,0],'.10g') for r in (0,1,2,4)],'cycle G0 G1',*[format(v,'.10g') for v in cyclic_green(q,mu)[:2]])


def main():
    for q in (3,9,27,81):
        for mu in (.25,1.,4.):audit(q,mu)
    # Nonnegative uniform net source cannot solve Lx=s on a finite torus.
    q=9;h=4*q;src=np.zeros((h,q));src[0,0]=1
    a=2-2*np.cos(2*np.pi*np.arange(h)/h);b=2-2*np.cos(2*np.pi*np.arange(q)/q)
    lam=a[:,None]+b[None,:];inv=np.zeros_like(lam);np.divide(1,lam,out=inv,where=lam>0)
    G0=np.fft.ifft2(inv).real
    need(np.max(np.abs(4*G0-adj(G0)-(src-1/(h*q))))<1e-12,'massless neutralized')
    need(abs(G0.sum())<1e-12 and G0.min()<0<G0.max(),'massless sign control')
    print('massless neutralized min/max',format(G0.min(),'.10g'),format(G0.max(),'.10g'))
    print('SPARSE RESPONSE PASS 12 systems; massless control')


if __name__=='__main__':main()
