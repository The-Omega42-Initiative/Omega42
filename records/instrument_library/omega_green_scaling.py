"""Neutralized Green differences on CB-208 product tori. NumPy required."""
import math
import numpy as np


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def axis_difference(shape, axis, r):
    """G(r e_axis)-G(2r e_axis), using transverse Fourier modes."""
    n=shape[axis]
    need(0<4*r<=n, 'distance outside window')
    other=[v for i,v in enumerate(shape) if i!=axis]
    lam=np.zeros(tuple(other))
    for a,m in enumerate(other):
        s=[1]*len(other);s[a]=m
        lam+= (4*np.sin(np.pi*np.arange(m)/m)**2).reshape(s)
    l=lam.ravel()[1:]
    alpha=2*np.arcsinh(np.sqrt(l)/2)
    # Difference of periodic one-dimensional resolvents, evaluated stably.
    num=-np.expm1(-alpha*r)*(np.exp(-alpha*r)-np.exp(-alpha*(n-2*r)))
    positive=num/(-np.expm1(-alpha*n)*2*np.sinh(alpha))
    # The zero transverse mode uses the cycle pseudoinverse.
    zero=r*(n-3*r)/(2*n)
    return (positive.sum()+zero)/math.prod(other)


def fft_green(shape):
    lam=np.zeros(shape)
    for a,n in enumerate(shape):
        s=[1]*len(shape);s[a]=n
        lam+=(4*np.sin(np.pi*np.arange(n)/n)**2).reshape(s)
    inv=np.zeros_like(lam);np.divide(1,lam,out=inv,where=lam>0)
    return np.fft.ifftn(inv).real


def selftest():
    cases=0
    for shape in ((12,9),(12,9,15),(36,9,117)):
        G=fft_green(shape);src=np.full(shape,-1/math.prod(shape));src.flat[0]+=1
        L=2*len(shape)*G-sum(np.roll(G,s,axis=a) for a in range(len(shape)) for s in (-1,1))
        need(np.max(np.abs(L-src))<1e-12 and abs(G.sum())<1e-10,'neutralized FFT residual')
        for a,n in enumerate(shape):
            for r in range(1,min(3,n//4)+1):
                x=[0]*len(shape);y=x.copy();x[a]=r;y[a]=2*r
                need(abs(axis_difference(shape,a,r)-(G[tuple(x)]-G[tuple(y)]))<1e-12,'axis vs FFT')
                cases+=1
    print('FFT controls',cases,'differences; 3 residual checks')
    for q,r in ((27,3),(81,6),(243,12)):
        two=(4*q,q);three=(4*q,q,13*q)
        D2=[axis_difference(two,a,r) for a in range(2)]
        D3=[axis_difference(three,a,r) for a in range(3)]
        a2=[x*2*math.pi/math.log(2) for x in D2];a3=[x*8*math.pi*r for x in D3]
        print('q',q,'r',r,'2D ratios',*[f'{x:.9f}' for x in a2],'3D ratios',*[f'{x:.9f}' for x in a3])
        if q==243:
            need(max(abs(x-1) for x in a2)<.05 and max(abs(x-1) for x in a3)<.05,'scaling window')
    # At a fixed q, compare three separations; distinguish 2D logarithm from 3D inverse distance.
    q=243
    for r in (4,8,16,32):
        d2=axis_difference((4*q,q),0,r);d3=axis_difference((4*q,q,13*q),0,r)
        print('fixed q',q,'r',r,'D2',f'{d2:.10g}','D3',f'{d3:.10g}','8pi r D3',f'{8*math.pi*r*d3:.9f}')
    print('GREEN SCALING PASS',cases,'FFT differences; 3 scaling windows; 4 fixed-depth comparisons')


if __name__=='__main__':selftest()
