"""CB-938 batch 11: ΩENERGY XIV ring, 10x15 torus and +37 helical circulant controls, by exact Fourier
evolution (not RK4). H = w*adjacency, w = n/(2M). The Penrose patch is not recomputed."""
import cmath
from math import cos, pi
def evolve(shape, offsets, w, t):
    # Cayley graph of Z/shape with given offsets (each undirected edge listed once as +o, -o)
    import itertools
    n=1
    for s in shape: n*=s
    ks=list(itertools.product(*[range(s) for s in shape]))
    lam={k: w*sum(2*cos(2*pi*sum(ki*oi/si for ki,oi,si in zip(k,o,shape))) for o in offsets) for k in ks}
    psi={}
    for x in ks:
        psi[x]=sum(cmath.exp(-1j*t*lam[k])*cmath.exp(2j*pi*sum(ki*xi/si for ki,xi,si in zip(k,x,shape))) for k in ks)/n
    p={x:abs(v)**2 for x,v in psi.items()}; z=tuple(0 for _ in shape)
    return sum(v*v for v in p.values()), max(v for x,v in p.items() if x!=z), sum(p.values())
for name,shape,offs,M in [('ring',(150,),[(1,)],150),('periodic',(10,15),[(1,0),(0,1)],300),('helical',(150,),[(1,),(37,)],300)]:
    w=150/(2*M); r=[evolve(shape,offs,w,t) for t in (1,3,5)]
    print(name,'w',w,'ipr',[round(a,6) for a,b,c in r],'adaptive',[round(b,6) for a,b,c in r],'norm',[round(c,12) for a,b,c in r])
