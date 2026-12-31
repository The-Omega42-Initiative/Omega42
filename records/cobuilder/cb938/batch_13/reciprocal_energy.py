# Independent: minima of Eeff=(1-g^2)|x|^2/2+sum x^4/4 on mean-zero x in R^27, over two-level critical configurations.
import math
def best(g,n=27):
    c=1-g*g; out=[]
    for kk in range(1,n):
        # kk sites at a>0, n-kk at b=-kk*a/(n-kk); minimize over a by golden search
        r=kk/(n-kk)
        f=lambda a: kk*(c*a*a/2+a**4/4)+(n-kk)*(c*(r*a)**2/2+(r*a)**4/4)
        lo,hi=0.0,5.0
        for _ in range(200):
            m1=lo+(hi-lo)*0.382; m2=lo+(hi-lo)*0.618
            if f(m1)<f(m2): hi=m2
            else: lo=m1
        a=(lo+hi)/2; E=f(a); norm=math.sqrt(kk*a*a+(n-kk)*(r*a)**2)
        out.append((E,kk,norm))
    return sorted(out)
# Also direct gradient descent from a seeded random start (stdlib), to see which minimum it reaches
import random
def gd(g,seed,n=27,steps=20000,lr=0.01):
    rnd=random.Random(seed); x=[rnd.gauss(0,0.1) for _ in range(n)]; mu=sum(x)/n; x=[v-mu for v in x]
    c=1-g*g
    for _ in range(steps):
        gr=[c*v+v**3 for v in x]; mg=sum(gr)/n
        x=[v-lr*(gv-mg) for v,gv in zip(x,gr)]
    E=sum(c*v*v/2+v**4/4 for v in x); return E, math.sqrt(sum(v*v for v in x))
for g in (0.5,1.2,1.5):
    b=best(g)
    print("g",g,"lowest two-level minima (E,k,norm):",[(round(E,8),k,round(nm,8)) for E,k,nm in b[:3]])
    print("   gradient descent seeds 1..3:",[tuple(round(v,8) for v in gd(g,s)) for s in (1,2,3)])
