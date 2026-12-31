# Independent check of CB-192 cycle controls and the 2^c lift-count statement.
import itertools, random
def mul(M,N,m): return tuple(sum(M[i][k]*N[k][j] for k in range(2))%m for i in range(2) for j in range(2))
def mpow(M,e,m):
    R=((1,0),(0,1)); P=M
    for _ in range(e):
        R=mul(R,P,m); R=(R[0:2],R[2:4])
    return R
A=((0,1),(1,1))
def ap(M,x,m): return ((M[0][0]*x[0]+M[0][1]*x[1])%m,(M[1][0]*x[0]+M[1][1]*x[1])%m)
def rep(x,m): return min(x,((-x[0])%m,(-x[1])%m))
m=9
print('A^12 mod 9',mpow(A,12,9),'A^24 mod 9',mpow(A,24,9))
X=list(itertools.product(range(m),repeat=2)); Q=sorted({rep(x,m) for x in X})
for L in (12,24):
    sols=[x for x in X if (lambda y:y)(x)==x]  # placeholder
    # a source solution on the L-cycle is s0 with A^L s0 = s0 (then s_i = A^i s0)
    total=0; roots=set()
    for s in X:
        y=s
        for _ in range(L): y=ap(A,y,m)
        if y==s: total+=1; roots.add(rep(s,m))
    print('cycle',L,'quotient roots',len(Q),'liftable',len(roots),'source solutions',total)
# 2^c statement: random graphs m=3, n=3, transports from {A, -I, J}, brute force fibres
rng=random.Random(7); mats=[A,((2,0),(0,2)),((0,1),(2,0))]
bad=0; tested=0
for g in range(60):
    n=3; E=[(rng.randrange(n),rng.randrange(n),rng.choice(mats)) for _ in range(rng.randrange(1,5))]
    m3=3; X3=list(itertools.product(range(m3),repeat=2))
    from collections import Counter
    cnt=Counter(tuple(rep(x,m3) for x in row) for row in itertools.product(X3,repeat=n) if all(ap(M,row[u],m3)==row[v] for u,v,M in E))
    for row,c in cnt.items():
        # components among nonzero vertices of the graph
        par=list(range(n))
        def f(a):
            while par[a]!=a: a=par[a]
            return a
        for u,v,M in E: par[f(u)]=f(v)
        comps={f(i) for i in range(n) if row[i]!=(0,0)}
        tested+=1
        if c!=2**len(comps): bad+=1
print('random fibres tested',tested,'nonzero fibres not equal to 2^c',bad)
