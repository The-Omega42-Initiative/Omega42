"""TOME-assisted typed extension of CB-212 to three-dimensional product tori.
Chosen affine conductances; static balanced sources, not gravity.
"""
import numpy as np
from scipy.sparse.linalg import LinearOperator, cg


def need(ok,label):
    if not ok: raise RuntimeError(label)


def D(x): return np.stack([np.roll(x,-1,a)-x for a in range(3)])
def P(x): return np.stack([(np.roll(x,-1,a)+x)/2 for a in range(3)])
def DT(e): return sum(np.roll(e[a],1,a)-e[a] for a in range(3))
def PT(e): return sum((np.roll(e[a],1,a)+e[a])/2 for a in range(3))


def calibration():
    # Manual reconstruction of TOME STATE.ADVANCE / STATE.NORM2, not full Core.
    def step(x): return x[1],sum(x)%9
    x=(2,5);walk=[x]
    for _ in range(24): walk.append(step(walk[-1]))
    need(walk[1]==(5,7) and walk[12]==(7,4) and walk[24]==x,'canonical step')
    need(all((a*a+a*b-b*b)**2%9==4 for a,b in walk),'norm invariant')
    need(len(set(walk[:-1]))==24,'period')
    print('TOME manual kernel calibration PASS: step, antipode, closure, norm2')


def model(q):
    shape=(4*q,q,13*q);n=int(np.prod(shape));lam=np.zeros(shape)
    for a,m in enumerate(shape):
        r=[1]*3;r[a]=m;lam+= (4*np.sin(np.pi*np.arange(m)/m)**2).reshape(r)
    inv=np.zeros_like(lam);np.divide(1,lam,out=inv,where=lam>0);inv.flat[0]=1
    def pre(v): return np.fft.ifftn(np.fft.fftn(v.reshape(shape))*inv).real.ravel()
    M=LinearOperator((n,n),matvec=pre,dtype=float)
    def Kinv(x): return np.fft.ifftn(np.fft.fftn(x)/(1+.5*lam)).real
    def probe(u,b,t):
        c=1+P(u);need(c.min()>=.5,'positive conductance')
        def mv(v):
            x=v.reshape(shape);return (DT(c*D(x))+x.mean()).ravel()
        A=LinearOperator((n,n),matvec=mv,dtype=float)
        v,info=cg(A,(t*b).ravel(),M=M,rtol=1e-12,atol=1e-14,maxiter=150)
        need(info==0,'CG');phi=v.reshape(shape);e=D(phi)
        need(np.max(np.abs(DT(c*e)-t*b))<1e-10,'probe residual')
        return phi,e
    def solve(b,t):
        u=np.zeros(shape)
        for i in range(100):
            phi,e=probe(u,b,t);v=Kinv(-.5*PT(e*e))
            need(np.max(np.abs(v))<.5,'interior')
            if np.max(np.abs(v-u))<1e-12:
                phi,e=probe(v,b,t)
                need(np.max(np.abs(v+.5*DT(D(v))+.5*PT(e*e)))<1e-10,'geometry residual')
                return v,phi,i+1
            u=v
        raise RuntimeError('iteration cap')
    b=np.zeros(shape);b[0,0,0]=1;b[2,0,0]=-1
    # Recurrence action sends (i,j,l) to (i+1,-j,l).
    def push(x):return np.roll(x[:,(-np.arange(q))%q,:],1,axis=0)
    for t in (.1,.2):
        u,phi,it=solve(b,t);u2,phi2,_=solve(push(b),t)
        need(np.max(np.abs(u2-push(u)))<1e-10 and np.max(np.abs(phi2-push(phi)))<1e-10,'covariance')
        phi0,_=probe(np.zeros(shape),b,t)
        need(np.max(u)<1e-12,'deformation sign')
        R=float(np.sum(b*phi)/t);R0=float(np.sum(b*phi0)/t)
        need(R>R0,'feedback')
        near=float(-u[0,0,0]);far=float(-u[shape[0]//2,q//2,shape[2]//2])
        need(near>far>=-1e-12,'localized response')
        print(f'q={q} t={t} vertices={n} iter={it} near={near:.9g} far={far:.9g} R/R0={R/R0:.9f} bound={1-24*t*t:.3f}')
    u,phi,_=solve(b,0);need(np.max(np.abs(u))+np.max(np.abs(phi))==0,'zero control')


if __name__=='__main__':
    calibration()
    for q in (3,9):model(q)
    print('LOCALIZED RESPONSE PASS 4 equilibria; 4 covariance controls; 2 zero controls')
