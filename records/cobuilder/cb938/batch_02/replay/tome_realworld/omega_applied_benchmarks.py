"""Public benchmark pilot: manual typed representation, not automatic TOME navigation."""
from decimal import Decimal, localcontext
import math
import numpy as np


def need(ok, msg):
    if not ok: raise RuntimeError(msg)


# MATPOWER 4.1 case14: Pd, generator at bus 2, branch x and off-nominal tap.
# https://matpower.org/docs/ref/matpower4.1/case14.html
LOAD=(0,21.7,94.2,47.8,7.6,11.2,0,0,29.5,9,3.5,6.1,13.5,14.9)
BRANCH=((1,2,.05917,1),(1,5,.22304,1),(2,3,.19797,1),(2,4,.17632,1),
        (2,5,.17388,1),(3,4,.17103,1),(4,5,.04211,1),(4,7,.20912,.978),
        (4,9,.55618,.969),(5,6,.25202,.932),(6,11,.1989,1),(6,12,.25581,1),
        (6,13,.13027,1),(7,8,.17615,1),(7,9,.11001,1),(9,10,.0845,1),
        (9,14,.27038,1),(10,11,.19207,1),(12,13,.19988,1),(13,14,.34802,1))


def grid():
    # Lossless DC approximation: active power, base 100 MVA, slack balances demand.
    p=-np.array(LOAD)/100;p[1]+=.4;p[0]=-p[1:].sum()
    B=np.zeros((14,len(BRANCH)));w=[]
    for k,(a,b,x,tap) in enumerate(BRANCH):
        B[a-1,k]=1;B[b-1,k]=-1;w.append(1/(x*tap))
    w=np.array(w);L=(B*w)@B.T
    # Direct nodal solution.
    theta=np.r_[0.,np.linalg.solve(L[1:,1:],p[1:])];f=w*(B.T@theta)
    # Independent edge-space method: minimize dissipation quadratic under balance.
    # SVD basis of cycle space and particular flow obtained without L.
    _,sv,Vh=np.linalg.svd(B,full_matrices=True);rank=int(np.sum(sv>1e-10))
    C=Vh[rank:].T;f0=np.linalg.lstsq(B,p,rcond=None)[0]
    fc=f0-C@np.linalg.solve(C.T@(C/w[:,None]),C.T@(f0/w))
    need(rank==13 and C.shape==(20,7),'cycle space')
    need(np.max(np.abs(B@f-p))<1e-12 and np.max(np.abs(B@fc-p))<1e-12,'balance')
    need(np.max(np.abs(f-fc))<1e-12,'dual flow')
    need(np.max(np.abs(C.T@(f/w)))<1e-12,'cycle consistency')
    # Missing balance is not a valid input for closed lossless graph.
    bad=p.copy();bad[0]+=.01
    need(abs(bad.sum())>1e-3,'unbalanced control')
    need(np.linalg.norm(B@np.linalg.lstsq(B,bad,rcond=None)[0]-bad)>1e-3,'infeasibility control')
    print(f'GRID PASS buses=14 edges=20 cycles={C.shape[1]} load_MW={sum(LOAD):.1f} slack_MW={100*p[0]:.1f} dual_error={np.max(np.abs(f-fc)):.3g} balance_error={np.max(np.abs(B@f-p)):.3g}')


def clock():
    # Zheng et al. 2023, DOI 10.1038/s41467-023-40629-8, gradient magnitude
    # measured 12.4 +/- 0.7(stat) +/- 2.5(sys) in 1e-19/cm; expected 10.9.
    c=299792458.;g=9.81;dh=.01;nu=429e12;duration=10.
    z=g*dh/c**2;phase=2*math.pi*nu*duration*z
    with localcontext() as ctx:
        ctx.prec=60
        x=Decimal('9.81')*Decimal('.01')/Decimal(299792458)**2
        # Static weak-field clock factor sqrt(1+2 DeltaPhi/c^2).
        exact=(1+2*x).sqrt()-1
        need(abs(exact-x)<Decimal('2e-36'),'weak-field agreement')
        need(float(exact)>0 and math.sqrt(1+2*z)-1==0,'cancellation control')
    # Five evenly spaced clocks, all pairwise differences from a potential.
    levels=np.arange(5)*z/4;diff=levels[None,:]-levels[:,None]
    closure=diff[:,:,None]+diff[None,:,:]-diff[:,None,:]
    need(np.max(np.abs(closure))<1e-32,'clock loop')
    diff[0,4]+=z/10;diff[4,0]-=z/10
    bad=diff[:,:,None]+diff[None,:,:]-diff[:,None,:]
    need(np.max(np.abs(bad))>z/20,'inconsistent clock loop')
    sigma=math.hypot(.7,2.5);deviation=(12.4-10.9)/sigma
    need(abs(z/1e-19-10.9)<.03,'published expected gradient')
    print(f'CLOCK GR-QM PASS z={z:.9g} phase_rad={phase:.9g} published_deviation_sigma={deviation:.6f} 125 loop triples; cancellation and inconsistency controls')


if __name__=='__main__':
    grid();clock();print('APPLIED BENCHMARK PASS 2 cases; numerical and negative controls')
