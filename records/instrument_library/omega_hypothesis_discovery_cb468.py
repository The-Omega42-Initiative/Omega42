from itertools import product
from collections import Counter

def run(k):
    m=3**k
    X=list(product(range(m),repeat=2))
    C=list(product(range(m),repeat=3))
    def T(x):
        a,b=x; return b,(a+b)%m
    def f(c,x):
        u,v,w=c;a,b=x;return (u*a*a+v*a*b+w*b*b)%m
    def good(c,x,s):return (f(c,T(x))-s*f(c,x))%m==0
    for s,points in [(1,[(0,1),(1,0),(1,1)]),(-1,[(0,1),(1,0)])]:
        S=C[:]; counts=[len(S)]
        for x in points:
            S=[c for c in S if good(c,x,s)];counts.append(len(S))
        expected={(0,0,0)} if s==1 else {(t,t,-t%m) for t in range(m)}
        assert set(S)==expected
        assert all(good(c,x,s) for c in S for x in X)
        poor=[c for c in C if all(good(c,(3*a%m,3*b%m),s) for a,b in [(0,1),(1,0),(1,1)])]
        assert len(poor)==(3**min(k,2))**(3 if s==1 else 2)*(1 if s==1 else m)
        print(k,s,counts,'nonprimitive survivors',len(poor))
    if k==2:
        seen=set()
        for x in X:
            if x in seen:continue
            o=[];y=x
            while y not in o:o.append(y);y=T(y)
            seen.update(o)
            h=[sum(all(good(c,y,s) for y in o) for c in C) for s in [1,-1]]
            assert h==([729,729] if all(a%3==0 for a in x) else [1,9])
            print('orbit',x,len(o),h)
if __name__=='__main__':
    for k in [1,2,3]:run(k)
