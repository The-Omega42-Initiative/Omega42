"""Joint static norm-layer response. Chosen affine conductance, balanced probe."""
import numpy as np


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def setup(q, eta=.5, eps=.2):
    h=2*np.pi/q
    s=eps*np.cos(h*np.arange(q))
    b=np.zeros(q); b[0]=1; b[q//2]=b[-(q//2)]=-.5
    D=np.roll(np.eye(q),-1,axis=0)-np.eye(q)
    P=(np.eye(q)+np.roll(np.eye(q),-1,axis=0))/2
    K=np.eye(q)+eta*(D.T@D)/h**2
    lam=1+4*eta*np.sin(np.pi*np.arange(q)/q)**2/h**2
    return s,b,D,P,K,lam


def probe(u,b,t):
    c=1+(u+np.roll(u,-1))/2
    need(c.min()>0,'positive conductance')
    inv=1/c
    j=-t*np.cumsum(b);j-=np.dot(j,inv)/inv.sum()
    e=j*inv
    phi=np.r_[0.,np.cumsum(e[:-1])];phi-=phi.mean()
    return c,e,phi


def gradient(u,setup,t):
    s,b,D,P,K,lam=setup
    c,e,phi=probe(u,b,t)
    return K@u-s+.5*P.T@(e*e)


def energy(u,setup,t):
    s,b,D,P,K,lam=setup
    c,e,phi=probe(u,b,t)
    return .5*u@K@u-s@u-.5*t*b@phi


def hessian(u,setup,t):
    s,b,D,P,K,lam=setup
    c,e,phi=probe(u,b,t)
    inv=1/c; W=np.diag(inv)-np.outer(inv,inv)/inv.sum()
    B=e[:,None]*P
    return K-B.T@W@B


def solve(setup,t):
    s,b,D,P,K,lam=setup
    u=np.zeros_like(s)
    for i in range(200):
        c,e,phi=probe(u,b,t)
        rhs=s-.5*P.T@(e*e)
        v=np.fft.ifft(np.fft.fft(rhs)/lam).real
        need(np.max(np.abs(v))<.5,'interior box')
        if np.max(np.abs(v-u))<1e-14:
            return v,i+1
        u=v
    raise RuntimeError('fixed point cap')


def audit(q):
    cfg=setup(q); s,b,D,P,K,lam=cfg
    u0,_=solve(cfg,0); R0=b@probe(u0,b,1)[2]
    for t in (.125,.25):
        u,it=solve(cfg,t);c,e,phi=probe(u,b,t)
        L=D.T@(c[:,None]*D)
        H=hessian(u,cfg,t)
        eig=np.linalg.eigvalsh(H)[0]
        need(np.max(np.abs(D@phi-e))<1e-12,'cycle integration')
        need(np.max(np.abs(L@phi-t*b))<1e-12,'probe residual')
        need(np.max(np.abs(gradient(u,cfg,t)))<1e-10,'geometry residual')
        need(eig>=1-8*t*t-1e-9,'convexity bound')
        need(np.max(np.abs(u-u[(-np.arange(q))%q]))<1e-12,'A reflection')
        need(np.max(np.abs(c-c[(-np.arange(q)-1)%q]))<1e-12,'edge reflection')
        need(np.max(u-u0)<1e-12,'backreaction sign')
        need(energy(u,cfg,t)<=energy(u0,cfg,t)+1e-12,'energy descent')
        direct=np.linalg.solve(L+np.ones((q,q))/q,t*b)
        need(np.max(np.abs(phi-direct))<1e-10,'dense control')
        R=b@probe(u,b,1)[2];need(R>R0,'probe feedback')
        # Independent directional finite differences of gradient and energy.
        d=np.cos(4*np.pi*np.arange(q)/q);d/=np.linalg.norm(d)
        h=1e-5
        fd=(gradient(u+h*d,cfg,t)-gradient(u-h*d,cfg,t))/(2*h)
        need(np.linalg.norm(fd-H@d)<1e-7,'Hessian finite difference')
        v=u+.02*d
        fdE=(energy(v+h*d,cfg,t)-energy(v-h*d,cfg,t))/(2*h)
        need(abs(fdE-gradient(v,cfg,t)@d)<1e-7,'energy derivative')
        # Implicit susceptibility wrt probe amplitude.
        e1=probe(u,b,1)[1]
        du=-np.linalg.solve(H,t*P.T@(e1*e1))
        up,_=solve(cfg,t+h);um,_=solve(cfg,t-h)
        err=np.linalg.norm((up-um)/(2*h)-du)/np.linalg.norm(du)
        need(err<1e-6,'susceptibility finite difference')
        print(f'q={q} t={t:.3f} iter={it} minH={eig:.9f} max_deform={np.max(np.abs(u-u0)):.9f} R/R0={R/R0:.9f} susceptibility_err={err:.3g}')
    # Uncoupled probe returns the original geometry.
    need(np.max(np.abs(K@u0-s))<1e-10,'zero probe control')


if __name__=='__main__':
    for q in (9,27,81): audit(q)
    print('JOINT RESPONSE PASS 6 coupled equilibria; 3 zero-probe controls')
