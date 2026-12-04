from math import cos, pi
from itertools import product
N=9; M=24
S=list(product(range(N),repeat=2))
def shift(x,i):
    y=list(x); y[i]=(y[i]+1)%N; return tuple(y)
def flux(u,x):
    return (u[x,0]+u[shift(x,0),1]-u[shift(x,1),0]-u[x,1])%M
def action(u,source=None):
    source=source or {}
    return sum(1-cos(2*pi*(flux(u,x)-source.get(x,0))/M) for x in S)
def realize(f):
    if sum(f.values())%M: raise ValueError('nonneutral flux')
    u={(x,i):0 for x in S for i in range(2)}
    # First match each row except its last column using vertical links.
    for b in range(N):
        for a in range(N-1):
            u[(a+1,b),1]=(u[(a,b),1]+f.get((a,b),0))%M
    # Remaining residuals lie in last column; horizontal links correct them.
    for b in range(N-1):
        x=(N-1,b)
        u[(N-1,b+1),0]=(flux(u,x)-f.get(x,0))%M
    assert all(flux(u,x)==f.get(x,0)%M for x in S)
    return u
def selftest():
    import random
    rng=random.Random(42)
    for _ in range(100):
        f={x:rng.randrange(M) for x in S}; f[S[-1]]=(-sum(f[x] for x in S[:-1]))%M
        u=realize(f); assert action(u,f)==0
    f={(0,0):1,(0,8):23}; u=realize(f)
    assert abs(action(u)-2*(1-cos(pi/12)))<1e-12
    assert action(u,f)==0
    try: realize({(0,0):1})
    except ValueError: pass
    else: raise AssertionError('nonneutral source accepted')
    print('PASS: 100 neutral fields, paired source, exact minimum, nonneutral rejection')
if __name__=='__main__': selftest()
