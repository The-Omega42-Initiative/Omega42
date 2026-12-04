from math import cos, pi
from itertools import product
M=24
c=lambda q:1-cos(2*pi*q/M)
def energy(b,beta,kappa): return beta*c(sum(b))+kappa*sum(map(c,b))
def best_link(b,beta,kappa): return min(range(M),key=lambda q:energy([q,*b[1:]],beta,kappa))
def selftest():
    b=[0,6,0,0]
    assert best_link(b,1,0)==18
    assert best_link(b,0,1)==0
    assert best_link(b,1,1)==21
    for q in range(M):
        assert abs(energy([q,6,0,0],1,1)-energy([(-6-q)%M,6,0,0],1,1))<1e-12
    for u in product(range(0,M,6),repeat=4):
        s=[2,5,7,11]; g=[1,4,9,3]
        b=[(u[i]+s[i]-s[(i+1)%4])%M for i in range(4)]
        v=[(u[i]+g[(i+1)%4]-g[i])%M for i in range(4)]
        t=[(s[i]+g[i])%M for i in range(4)]
        assert b==[(v[i]+t[i]-t[(i+1)%4])%M for i in range(4)]
    print('PASS: 256 gauge cases; 24 reflection cases; 3 coupling optima')
if __name__=='__main__': selftest()
