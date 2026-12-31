import numpy as np
from math import pi,sqrt
# Gaussian trial family, unit norm, energy T - g² Coulomb/2
for g in (.5,1.,2.,4.):
    A=.75; B=g*g/(4*pi*sqrt(2*pi)); R=2*A/B
    E=lambda r:A/r**2-B/r
    if not E(R)<min(E(R*.9),E(R*1.1),0):raise RuntimeError('minimum')
    print(g,R,E(R),2*A/R**2-B/R)
# finite periodic graph: uniform state loses stability in lowest Fourier mode
for n in (3,9,27):
    N=n**3; gap=4*np.sin(pi/n)**2; gc=gap*sqrt(N)/2
    x=np.arange(n)[:,None,None]; v=np.broadcast_to(np.cos(2*pi*x/n),(n,n,n));v=v/np.linalg.norm(v)
    a=4*np.sin(pi*np.arange(n)/n)**2; L=a[:,None,None]+a[None,:,None]+a[None,None,:]; L[0,0,0]=1
    def energy(p,g):
        d=p*p; f=np.fft.fftn(d);f[0,0,0]=0
        u=np.fft.ifftn(f/L).real
        return .5*sum(np.sum((p-np.roll(p,1,j))**2) for j in range(3))-.5*g*g*np.sum(d*u)
    p=np.ones((n,n,n))/sqrt(N); e=.000001
    for ratio in (.5,2):
        g=gc*ratio; q=(p+e*v)/sqrt(1+e*e); actual=energy(q,g)/e**2; expected=.5*gap-2*g*g/(N*gap)
        if abs(actual-expected)>1e-5*gap:raise RuntimeError((n,actual,expected))
        print(n,ratio,g,actual,expected)
