from itertools import product
from random import Random

def join(a,b):
    X,R=a; Y,S=b; Z=tuple(dict.fromkeys(X+Y)); K=tuple(x for x in X if x in Y)
    ix=[X.index(k) for k in K]; iy=[Y.index(k) for k in K]; extra=[Y.index(k) for k in Y if k not in X]
    index={}
    for s in S:index.setdefault(tuple(s[i] for i in iy),[]).append(s)
    return Z,{r+tuple(s[i] for i in extra) for r in R for s in index.get(tuple(r[i] for i in ix),())}

def solve(factors,keep,q,adaptive=True):
    F=list(factors); peak=0; order=[]
    while (V:=set().union(*(set(x) for x,r in F))-set(keep)):
        def cost(v):
            N=set().union(*(set(x) for x,r in F if v in x))-{v}
            return len(N),v
        v=min(V,key=cost) if adaptive else min(V);order.append(v)
        bucket=[f for f in F if v in f[0]];F=[f for f in F if v not in f[0]]
        a=bucket[0]
        for b in bucket[1:]:a=join(a,b)
        X,R=a;peak=max(peak,len(R));ix=[i for i,x in enumerate(X) if x!=v]
        F.append((tuple(X[i] for i in ix),{tuple(r[i] for i in ix) for r in R}))
    a=((),{()})
    for f in F:a=join(a,f)
    X,R=a;return {tuple(r[X.index(v)] for v in keep) for r in R},peak,order

def test():
    rng=Random(42)
    for k in range(120):
        q=2+k%2;n=5;F=[]
        for i,j in [(0,1),(1,2),(2,3),(3,4),(0,4)]:
            F.append(((i,j),{r for r in product(range(q),repeat=2) if rng.randrange(4)}))
        expected={(x[0],x[4]) for x in product(range(q),repeat=n) if all(tuple(x[i] for i in X) in R for X,R in F)}
        for adaptive in (True,False):
            if solve(F,(0,4),q,adaptive)[0]!=expected:raise RuntimeError(k)
    F=[((0,i),set(product(range(3),repeat=2))) for i in range(1,9)]
    a=solve(F,(),3,False);b=solve(F,(),3,True)
    if a[0]!=b[0] or a[1]!=3**9 or b[1]!=9:raise RuntimeError((a,b))
    print('PASS 240 solver comparisons; star peak rows',a[1],b[1], 'orders',a[2],b[2])
if __name__=='__main__':test()
