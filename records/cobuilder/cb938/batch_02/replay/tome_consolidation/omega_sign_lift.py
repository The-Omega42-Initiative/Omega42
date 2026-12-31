"""Omega42: exact sign lifting for antipodal linear-permutation graphs."""
from itertools import product
from random import Random
from collections import Counter
from math import gcd


def require(ok, label):
    if not ok:
        raise ValueError(label)


def neg(x, m):
    return tuple(-a % m for a in x)


def rep(x, m):
    return min(x, neg(x, m))


def act(M, x, m):
    a,b,c,d = M
    u,v = x
    return ((a*u+b*v)%m, (c*u+d*v)%m)


def lift(m, states, edges):
    """Fixed quotient assignment; return exact number and one source witness."""
    require(type(m) is int and m >= 3 and m % 2 == 1, 'odd modulus required')
    n = len(states)
    for x in states:
        require(len(x)==2 and all(type(a) is int and 0<=a<m for a in x)
                and x==rep(x,m), 'invalid representative')
    adj = [[] for _ in states]
    compatible = True
    for u,v,M in edges:
        require(type(u) is int and type(v) is int and 0<=u<n and 0<=v<n,
                'invalid edge')
        require(len(M)==4 and all(type(a) is int for a in M), 'invalid matrix')
        a,b,c,d=M
        require(gcd(a*d-b*c,m)==1, 'noninvertible transport')
        y=act(M,states[u],m)
        if rep(y,m)!=states[v]:
            compatible=False
            continue
        if states[u]==(0,0):
            continue
        bit=int(y!=states[v])
        adj[u].append((v,bit)); adj[v].append((u,bit))
    if not compatible:
        return 0,None
    signs={}; components=0
    for u,x in enumerate(states):
        if x==(0,0) or u in signs:
            continue
        components+=1; signs[u]=0; stack=[u]
        while stack:
            i=stack.pop()
            for j,b in adj[i]:
                s=signs[i]^b
                if j in signs:
                    if signs[j]!=s:
                        return 0,None
                else:
                    signs[j]=s; stack.append(j)
    witness=tuple(neg(x,m) if signs.get(i,0) else x for i,x in enumerate(states))
    require(all(act(M,witness[u],m)==witness[v] for u,v,M in edges), 'bad witness')
    return 2**components,witness


def selftest():
    A=(0,1,1,1); J=(1,1,0,-1); S=(4,0,0,4); N=(-1,0,0,-1)
    # S is a unit at the tested powers of three.
    rng=Random(42); graphs=0; classes=0; rejected=0
    for m,n,reps in ((3,3,80),(9,2,80)):
        X=list(product(range(m),repeat=2)); Q=sorted({rep(x,m) for x in X})
        for k in range(reps):
            edges=[(rng.randrange(n),rng.randrange(n),rng.choice((A,J,S,N)))
                   for _ in range(k%7)]
            counts=Counter(tuple(rep(x,m) for x in row) for row in product(X,repeat=n)
                           if all(act(M,row[u],m)==row[v] for u,v,M in edges))
            for row in product(Q,repeat=n):
                count,w=lift(m,row,edges)
                require(count==counts[row], 'fiber count mismatch')
                require((w is None)==(count==0), 'witness status')
                classes+=1
                if count==0 and all(rep(act(M,row[u],m),m)==row[v] for u,v,M in edges):
                    rejected+=1
            graphs+=1
    for L,expected in ((12,1),(24,81)):
        total=0; valid=0; Q=sorted({rep(x,9) for x in product(range(9),repeat=2)})
        edges=[(i,(i+1)%L,A) for i in range(L)]
        for x in Q:
            row=[x]
            for i in range(L-1): row.append(rep(act(A,row[-1],9),9))
            count,_=lift(9,row,edges); total+=count; valid+=count>0
        require(total==expected,'cycle count')
        print('cycle',L,'quotient roots',len(Q),'liftable',valid,'source solutions',total)
    require(lift(9,[(0,1),(0,1)],[])[0]==4,'disconnected multiplicity')
    try: lift(9,[(0,1)],[(0,0,(3,0,0,3))])
    except ValueError: pass
    else: raise RuntimeError('invalid matrix admitted')
    print('SIGN LIFT PASS',graphs,'graphs',classes,'quotient assignments',rejected,'spurious assignments')


if __name__=='__main__': selftest()
