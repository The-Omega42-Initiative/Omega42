"""Norm-indexed layered conductances and a chosen scalar metric response.
Requires NumPy. Static model, not a derivation of physical gravity.
"""
import numpy as np
import math


def need(ok,label):
    if not ok: raise RuntimeError(label)


def norm_coordinate(k):
    m=3**k;q=m//3
    lookup={pow(256,j,m):j for j in range(q)}
    need(len(lookup)==q,'norm labels')
    def N(x):a,b=x;return (a*a+a*b-b*b)%m
    def A(x):return x[1],sum(x)%m
    def T(x):return tuple(pow(N(x),-1,m)*a%m for a in A(x))
    x=(1,0);count=0
    for j in range(q):
        y=x
        for i in range(4*q):
            z=N(y)**2%m
            need(lookup[z]==((-1)**i*j)%q,'norm coordinate')
            need(N(A(y))**2%m==z,'A invariant')
            y=T(y);count+=1
        x=tuple(4*a%m for a in x)
    return count


def solve(q,eps,eta):
    # Coordinate y=2*pi*j/q, fixed circumference, h is coordinate spacing.
    h=2*math.pi/q;y=h*np.arange(q);s=eps*np.cos(y)
    lam=1+eta*4*np.sin(np.pi*np.arange(q)/q)**2/h**2
    u=np.fft.ifft(np.fft.fft(s)/lam).real
    res=u+eta*(2*u-np.roll(u,1)-np.roll(u,-1))/h**2-s
    need(np.max(np.abs(res))<1e-11,'response residual')
    amplitude=eps/(1+eta*4*math.sin(math.pi/q)**2/h**2)
    need(np.max(np.abs(u-amplitude*np.cos(y)))<1e-12,'mode solution')
    f=1+u;need(f.min()>0,'metric positivity')
    return h,y,f,amplitude


def metric(M):
    # Three-dimensional divergence-form conductivity -> volume metric.
    return np.linalg.det(M)*np.linalg.inv(M)


def curvature(q,eps,eta):
    h,y,f,amp=solve(q,eps,eta)
    # M=diag(1,f^2,1); g=diag(f^2,1,f^2).
    for v in f:
        M=np.diag([1.,v*v,1.]);g=metric(M)
        need(np.max(np.abs(g-np.diag([v*v,1.,v*v])))<1e-12,'metric')
        need(np.max(np.abs(np.sqrt(np.linalg.det(g))*np.linalg.inv(g)-M))<1e-12,'density')
        # flat coordinate control M=diag(v,1/v,v), g=diag(1,v^2,1).
        need(np.max(np.abs(metric(np.diag([v,1/v,v]))-np.diag([1.,v*v,1.])))<1e-12,'flat control metric')
    fp=(np.roll(f,-1)-np.roll(f,1))/(2*h)
    fpp=(np.roll(f,-1)-2*f+np.roll(f,1))/h**2
    R=-4*fpp/f-2*(fp/f)**2
    exact=4*amp*np.cos(y)/f-2*(amp*np.sin(y)/f)**2
    err=float(np.max(np.abs(R-exact)))
    need(np.max(np.abs(f-f[(-np.arange(q))%q]))<1e-12,'reflection')
    # Transverse face weight from endpoints, exact A reflection covariance.
    c=((f+np.roll(f,-1))/2)**2
    need(np.max(np.abs(c-c[(-np.arange(q)-1)%q]))<1e-12,'edge covariance')
    # Balanced layer source, per transverse chain. Dense solve on q-cycle.
    src=np.zeros(q);src[0]=1;src[q//2]=-1
    D=np.eye(q)-np.roll(np.eye(q),1,axis=1)
    L=D.T@(c[:,None]*D)
    phi=np.linalg.solve(L+np.ones((q,q))/q,src)
    need(np.max(np.abs(L@phi-src))<1e-10,'probe residual')
    r1=sum(1/c[:q//2]);r2=sum(1/c[q//2:]);resistance=r1*r2/(r1+r2)
    need(abs(src@phi-resistance)<1e-10,'resistance identity')
    flat=(q//2)*(q-q//2)/q
    print('q',q,'eps',eps,'amplitude',f'{amp:.9f}','R min/max',f'{R.min():.9f}',f'{R.max():.9f}','curvature error',f'{err:.9g}','probe R/R0',f'{resistance/flat:.9f}')
    return err


def main():
    total=sum(norm_coordinate(k) for k in range(2,6));print('norm coordinate checks',total)
    errors=[curvature(q,.4,.5) for q in (9,27,81,243)]
    need(all(a/b>8 for a,b in zip(errors,errors[1:])),'second order convergence')
    need(curvature(27,0.,.5)<1e-12,'zero source flat')
    # Small source response in continuum: R=4*u cosine amplitude to first order.
    for eps in (.01,.001,.0001):
        _,y,f,a=solve(81,eps,.5)
        R=4*a*np.cos(y)/f-2*(a*np.sin(y)/f)**2
        need(np.max(np.abs(R-4*a*np.cos(y)))<8*a*a,'linear curvature response')
    print('RESPONSIVE METRIC PASS 4 depths; 4 curvature refinements; flat and linear controls')


if __name__=='__main__':main()
