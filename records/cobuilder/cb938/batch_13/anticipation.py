# Independent recomputation of the anticipation record (2026-12-07): X_h=(A^h x)_1 given Y=a.
from math import gcd, log2
def step(a,b,m): return (b,(a+b)%m)
for k in range(1,5):
    m=3**k; L=8*3**(k-1)
    supp={}
    for h in range(L+1):
        # direct iteration for observed a in 0,1,2 and every hidden b
        sizes=set()
        for a in range(3):
            outs=set()
            for b in range(m):
                x=(a,b)
                for _ in range(h): x=step(*x,m)
                outs.add(x[0])
            sizes.add(len(outs))
        assert len(sizes)==1
        s=sizes.pop()
        # Fibonacci formula support m/gcd(F_h,m)
        F=[0,1]
        while len(F)<=h: F.append(F[-1]+F[-2])
        assert s==m//gcd(F[h],m)
        supp[h]=s
    exact=[h for h in range(1,L+1) if supp[h]==1]
    # antipode check A^(4*3^(k-1)) = -I mod m
    h0=4*3**(k-1); x1=(1,0); x2=(0,1)
    for _ in range(h0): x1=step(*x1,m); x2=step(*x2,m)
    print("k",k,"earliest positive exact horizon",exact[0],"expected",h0,"A^h0 = -I:",x1==(m-1,0) and x2==(0,m-1))
    if k==2:
        cls={}
        for h in range(25): cls.setdefault(supp[h],[]).append(h)
        print("k2 support classes", cls, "entropy bits", {s:round(log2(s),6) for s in cls})
print("horizons per period summed k1..4:", sum(8*3**(k-1) for k in range(1,5)))
