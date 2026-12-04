from itertools import product
N=9; M=24
S=list(product(range(N),repeat=2))
def shift(x,i):
    y=list(x); y[i]=(y[i]+1)%N; return tuple(y)
def flat(): return {(x,i):0 for x in S for i in range(2)}
def flux(u,x):
    return (u[x,0]+u[shift(x,0),1]-u[shift(x,1),0]-u[x,1])%M
def gauge(u,g):
    return {(x,i):(v+g[shift(x,i)]-g[x])%M for (x,i),v in u.items()}
def loop(u,x,i):
    s=0
    for _ in range(N): s+=u[x,i]; x=shift(x,i)
    return s%M
def selftest():
    u=flat(); g={x:(x[0]**2+7*x[1])%M for x in S}
    assert all(flux(gauge(u,g),x)==0 for x in S)
    u[(0,0),0]=1
    f={x:flux(u,x) for x in S}
    assert {x:v for x,v in f.items() if v}=={(0,0):1,(0,8):23}
    assert sum(f.values())%M==0
    assert all(flux(gauge(u,g),x)==f[x] for x in S)
    assert all(loop(gauge(u,g),x,i)==loop(u,x,i) for x in S for i in range(2))
    for x in S: u[x,0]=1; u[x,1]=0
    assert all(flux(u,x)==0 for x in S)
    assert loop(u,(0,0),0)==9
    print('PASS: pure gauge, local flux pair, flux conservation, gauge invariance, Wilson loops, flat nontrivial holonomy')
if __name__=='__main__': selftest()
