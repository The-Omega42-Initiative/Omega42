from itertools import product
from random import Random

def join(a,b):
    X,R=a;Y,S=b; Z=tuple(dict.fromkeys(X+Y)); shared=set(X)&set(Y)
    out=set()
    for r in R:
        d=dict(zip(X,r))
        for s in S:
            e=dict(zip(Y,s))
            if all(d[k]==e[k] for k in shared):out.add(tuple((d|e)[k] for k in Z))
    return Z,out

def project(a,B):
    X,R=a;return B,{tuple(r[X.index(k)] for k in B) for r in R}

def test():
    rng=Random(42);count=0
    for m in (2,3,9):
        for k in range(40):
            a=((0,1,2),{r for r in product(range(m),repeat=3) if rng.randrange(4)==0})
            b=((2,3,4),{r for r in product(range(m),repeat=3) if rng.randrange(4)==0})
            got=project(join(project(a,(0,2)),project(b,(2,4))),(0,4))[1]
            expected={(x[0],x[4]) for x in product(range(m),repeat=5) if x[:3] in a[1] and x[2:] in b[1]}
            if got!=expected:raise RuntimeError((m,k))
            count+=1
    print('PASS',count,'exact compositions')
    a=((0,1),{(0,0),(1,1)});b=((1,2),{(0,0),(1,1)});c=((0,2),{(0,1),(1,0)})
    if join(join(a,b),c)[1]:raise RuntimeError('cycle')
    print('PASS incompatible cycle control')
if __name__=='__main__':test()
