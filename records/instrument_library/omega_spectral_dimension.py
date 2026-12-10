"""CB-207 continuation: fixed domain fiber versus a growing tribonacci orbit.
Constructed product graphs, not a derivation of physical space.
"""
from math import pi
import numpy as np


def need(ok, label):
    if not ok: raise RuntimeError(label)


def step(x,m):
    a,b,c=x
    return b,c,(a+b+c)%m


def cycle(n,t):
    lam=4*np.sin(pi*np.arange(n)/n)**2
    w=np.exp(-t*lam)
    return float(w.mean()),float(2*t*np.dot(lam,w)/w.sum())


def complete(n,t):
    w=(n-1)*np.exp(-n*t)
    return (1+w)/n,2*t*n*w/(1+w)


def audit_orbit(k):
    m=3**k;q=m//3; x=(1,0,0); orbit=[];seen=set()
    for _ in range(13*q):
        need(x not in seen and any(a%3 for a in x),'primitive orbit')
        orbit.append(x);seen.add(x);x=step(x,m)
    need(x==orbit[0],'period')
    need(not any(tuple(-a%m for a in v) in seen for v in orbit),'antipodal disjoint')
    if k>1:
        low=m//3; counts={}
        for v in orbit:
            r=tuple(a%low for a in v);counts[r]=counts.get(r,0)+1
        need(len(counts)==13*q//3 and set(counts.values())=={3},'three to one')
        x=(1,0,0)
        for v in orbit[:13*q//3]:
            need(tuple(a%low for a in v)==x,'step reduction');x=step(x,low)
    return len(orbit)


def main():
    M=np.array([[0,1,0],[0,0,1],[1,1,1]],dtype=np.int64)
    need(np.array_equal(np.linalg.matrix_power(M,13)%9,4*np.eye(3,dtype=np.int64)),'lifting matrix')
    for k in range(1,9):
        print('orbit depth',k,'length',audit_orbit(k))
    # Compare finite 27-domain complete graph and fixed 13-cycle with growing cycle.
    for q in (3,9,27,81,243,729,2187):
        t=float(q)
        d2=cycle(4*q,t)[1]+cycle(q,t)[1]
        df=d2+complete(27,t)[1];dc=d2+cycle(13,t)[1]
        d3=d2+cycle(13*q,t)[1]
        need(abs(df-d2)<1e-10,'fixed complete decoupling')
        if q>=81: need(abs(d2-2)<.01 and abs(d3-3)<.02,'scaling window')
        print('q',q,'t',q,'d2 fixed27 fixed13 growing',*(f'{x:.8f}' for x in (d2,df,dc,d3)))
    # Independent explicit matrix eigenvalue control, small 4x3x5 torus.
    dims=(4,3,5);N=int(np.prod(dims));L=6*np.eye(N)
    for p in np.ndindex(dims):
        i=np.ravel_multi_index(p,dims)
        for a,n in enumerate(dims):
            for sign in (-1,1):
                r=list(p);r[a]=(r[a]+sign)%n;L[i,np.ravel_multi_index(tuple(r),dims)]-=1
    eig=np.linalg.eigvalsh(L)
    for t in (.1,1,3):
        w=np.exp(-t*eig);P=float(w.mean());d=float(2*t*np.dot(eig,w)/w.sum())
        parts=[cycle(n,t) for n in dims]
        need(abs(P-np.prod([p[0] for p in parts]))<1e-12 and abs(d-sum(p[1] for p in parts))<1e-12,'explicit spectral control')
    print('SPECTRAL DIMENSION PASS 8 orbit depths; 7 scaling windows; 3 matrix controls')


if __name__=='__main__':main()
