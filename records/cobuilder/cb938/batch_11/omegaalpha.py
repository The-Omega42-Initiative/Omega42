"""CB-938 batch 11: ΩALPHA I-VII independent checks (from the record statements)."""
from math import exp, cos, pi, log, gcd
from itertools import product
alpha=0.0072973525643
print('I 10^5/729', 10**5/729, 'rel err', (729/10**5)/alpha-1, 'required denominator', 729/alpha)
res=[]
for b in range(2,14):
    for d in range(1,7):
        for n in range(1,16): res.append((abs(b**(2*d)/10**n/alpha-1),b,d,n))
res.sort(); best={}
for e,b,d,n in res: best.setdefault(b,(e,d,n))
print('I expressions', len(res), 'best', res[0], 'base-ranked', sorted((v[0],b) for b,v in best.items())[:2])
def orbits(m):
    seen=set(); c=0
    for v in product(range(m),repeat=2):
        if v in seen: continue
        c+=1; x=v
        while x not in seen: seen.add(x); x=(x[1],(x[0]+x[1])%m)
    return c
print('II cycle counts', [orbits(3**k) for k in range(1,6)])
def ordA(m):
    a,b,c,d=0,1,1,1; t=1
    while (a%m,b%m,c%m,d%m)!=(1,0,0,1): a,b,c,d=b,(a+b),d,(c+d); a,b,c,d=a%m,b%m,c%m,d%m; t+=1
    return t
print('III frame orbit sizes', [ordA(3**k) for k in range(1,6)])
# III: symmetric forms with A^T M A = +-M ; integer search
inv=[(a,b,c) for a in range(-4,5) for b in range(-4,5) for c in range(-4,5) if (c,b+c,a+2*b+c)==(a,b,c)]
anti=[(a,b,c) for a in range(-4,5) for b in range(-4,5) for c in range(-4,5) if (c,b+c,a+2*b+c)==(-a,-b,-c)]
print('III invariant', inv, 'anti-invariant', anti)
# IV coarse weight, n=12, beta .1,1,4,10
def W(t,be): return sum(exp(be*cos((t+2*pi*r)/3)) for r in range(3))
for n in (12,):
    out=[]
    for be in (.1,1,4,10):
        bfit=(log(W(0,be))-log(W(pi,be)))/2
        mr=max(abs(log(W(2*pi*j/n,be)/W(0,be))-bfit*(cos(2*pi*j/n)-1)) for j in range(n))
        out.append((mr,bfit))
    print('IV n=12 (max residual, b)', out)
# V wrapped Gaussian pushforward
def K(s,th): return sum(exp(-(th+2*pi*l)**2/(2*s)) for l in range(-15,16))
mx=0
for n in (4,12,36,108):
    for s in (.01,.1,1):
        f=[K(s,2*pi*j/(3*n)) for j in range(3*n)]; Z=sum(f); c=[sum(f[j] for j in range(3*n) if j%n==r)/Z for r in range(n)]
        g=[K(9*s,2*pi*r/n) for r in range(n)]; Zg=sum(g); mx=max(mx,max(abs(a-b/Zg) for a,b in zip(c,g)))
print('V max residual', mx, 'majority derivative at 1/2', 6*.5-6*.25)
# VI example F(x)=N(x)^2 x commutes with A on 66429 states
ok=0;tot=0
for k in range(1,6):
    m=3**k
    for a in range(m):
        for b in range(m):
            N=(a*a+a*b-b*b); F=lambda x,y:((x*x+x*y-y*y)**2*x%m,(x*x+x*y-y*y)**2*y%m)
            fa=F(a,b); tot+=1; ok+= F(b,(a+b)%m)==(fa[1],(fa[0]+fa[1])%m)
print('VI N^2 x equivariant', ok, 'of', tot)
# VI exponent rule: first component monomial u^i v^j equivariant iff phi^i(-1/phi)^j = phi i.e. i-j=1, j even
degs=sorted({i+j for i in range(14) for j in range(14) if i+j<=13 and i-j==1 and j%2==0})
print('VI allowed degrees <=13', degs)
# VII
D=[];seen=set()
for x in range(9):
    if x in seen: continue
    c=[];y=x
    while y not in seen: seen.add(y); c.append(y); y=2*y%9
    D.append(tuple(c))
print('VII doubling mod 9 cycles', D, 'quartic invariant tuples', sum(1 for a,b,c,d in product(range(4),repeat=4) if (a+b-c-d)%4==0))
okc=0;n=0
for u1,v1,u2,v2 in product(range(-3,4),repeat=4):
    t=(u2*v1)**2; U1,V2=u1+t*u2,v2-t*v1; n+=1
    okc+= U1*v1+u2*V2==u1*v1+u2*v2 and (U1-((u2*v1)**2)*u2, V2+((u2*v1)**2)*v1)==(u1,v2)
print('VII shear conservation/inverse', okc, 'of', n)
