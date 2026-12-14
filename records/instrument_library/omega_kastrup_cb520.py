from collections import Counter
from math import log2

def census(d):
    T=lambda x:(x[1],sum(x)%d)
    W=[(a,b) for a in range(d) for b in range(d)]
    orbit={}; sizes=[]
    for x in W:
        if x in orbit: continue
        y=x; n=0
        while y not in orbit:
            orbit[y]=len(sizes); n+=1; y=T(y)
        sizes.append(n)
    return W,T,orbit,sizes

def run():
    for k in range(1,5):
        W,T,O,S=census(3**k)
        assert len(S)==(3**k+1)//2
        print('depth',k,'orbits',dict(Counter(S)))
    W,T,O,S=census(9)
    cross={u:sum(O[x]!=O[((T(x)[0]+u[0])%9,(T(x)[1]+u[1])%9)] for x in W) for u in W}
    assert Counter(cross.values())=={0:1,60:72,56:8}
    for u,n in cross.items():
        assert n==(0 if u==(0,0) else 56 if all(v%3==0 for v in u) else 60)
    print('crossing histogram',dict(Counter(cross.values())))
    E=lambda x:pow(x[0]**2+x[0]*x[1]-x[1]**2,2,9)
    counts=Counter(E(x) for x in W)
    assert counts=={0:9,1:24,4:24,7:24}
    assert all(E(x)==E(T(x)) for x in W)
    h=-sum(n/81*log2(n/81) for n in counts.values())
    print('appearance',dict(sorted(counts.items())),h,log2(81)-h)
    Y=set(); fibers=Counter()
    for x in W:
        c=x[0]%3; z=T(x); fibers[(c,z[0]%3)]+=1
        for y in W:
            a,b=T(y); Y.add((z,((a+c)%9,b)))
    assert len(Y)==6561 and len(fibers)==9 and set(fibers.values())=={9}
    print('coupled states',len(Y),'two-signal fibers',dict(Counter(fibers.values())))
    for u in W:
        p=((-u[1])%9,(-u[1]-u[0])%9)
        assert ((p[0]-p[1])%9,(-p[0])%9)==u
    print('all 81 affine fixed points verified')
if __name__=='__main__':run()
