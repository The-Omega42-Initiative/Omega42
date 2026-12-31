"""CB-938 batch 11: ΩNECESSITY I-VII independent checks (from the record statements)."""
from itertools import product
from math import gcd, factorial
def v3(x):
    if x==0: return 10**9
    s=0
    while x%3==0: x//=3; s+=1
    return s
# I centralizer
for m in (3,9,27):
    C=[(a,b) for a in range(m) for b in range(m)]
    print('I m',m,'B=aI+bA',len(C),'invertible',sum(1 for a,b in C if (a*a+a*b-b*b)%3))
# brute-force commutant of A mod 9
print('I commutant mod 9 size', sum(1 for p,q,r,s in product(range(9),repeat=4) if tuple(x%9 for x in (q,p+q,s,r+s))==tuple(x%9 for x in (r,s,p+r,q+s))))
# IV multivariate
mons=[(i,j) for i in range(3) for j in range(3)]
cnt=0; dep1=0
for c in product((-1,0,1),repeat=9):
    if not any(c): continue
    cnt+=1; g=0
    for x in range(3):
        for y in range(3): g=gcd(g, sum(ci*x**i*y**j for ci,(i,j) in zip(c,mons)))
    dep1+= g%3!=0
print('IV nonzero vectors', cnt, 'fixed divisor prime to 3 (depth 1)', dep1)
ok=0
for a in range(1,7):
    for b in range(1,7):
        def h(x,y):
            r=1
            for i in range(a): r*=x-i
            for j in range(b): r*=y-j
            return r
        g=0
        for x in range(a+1):
            for y in range(b+1): g=gcd(g,h(x,y))
        ok+= v3(g)==v3(factorial(a))+v3(factorial(b))
print('IV falling-factorial depths 1+v3(a!)+v3(b!)', ok, 'of 36')
# V observation
for k in (1,2,3):
    m=3**k; bad=0
    for u in range(m):
        for v in range(m):
            img={((u*a+v*b)%m,(v*a+(u+v)*b)%m) for a in range(m) for b in range(m)}
            s=min(k,v3(u) if u else k,v3(v) if v else k); bad+= len(img)!=3**(2*(k-s))
    print('V k',k,'sensors',m*m,'image-size mismatches',bad)
print('V evaluations', 81+6561+531441, 'primitive sensors', [9**k-9**(k-1) for k in range(1,6)])
# VI two-error miscorrection, pair decoder
def dec(y,m):
    rows=[(1,0),(0,1),(1,1),(1,2)]; cand=set()
    for i in range(4):
        for j in range(i+1,4):
            (p,q),(r,s)=rows[i],rows[j]; d=(p*s-q*r)%m; di=pow(d,-1,m)
            a=((s*y[i]-q*y[j])*di)%m; b=((p*y[j]-r*y[i])*di)%m
            if sum(((x*a+z*b)%m)==y[t] for t,(x,z) in enumerate(rows))>=3: cand.add((a,b))
    return cand
print('VI received (0,0,1,2) mod 9 ->', dec((0,0,1,2),9))
tests=0;bad=0
for k in (1,2,3):
    m=3**k
    for a in range(m):
        for b in range(m):
            c=[a,b,(a+b)%m,(a+2*b)%m]
            for p in range(4):
                for e in range(1,m):
                    y=c[:]; y[p]=(y[p]+e)%m; tests+=1; bad+= dec(y,m)!={(a,b)}
print('VI single-error tests k1..3', tests, 'bad', bad)
# III progressive resolution
cnt=0; bad=0
for d in range(5):
    for c in product(range(-2,3),repeat=d+1):
        if not any(c): continue
        cnt+=1; h=lambda x: sum(ci*x**i for i,ci in enumerate(c))
        a=min(v3(h(i)) for i in range(d+1)); b=min(v3(h(i)) for i in range(0,250))
        bad+= a!=b
print('III vectors', cnt, 'min over 0..d vs 0..249 mismatches', bad, '| x^3-x fixed divisor', gcd(*[x**3-x for x in range(2,10)]), '| d=9 falling factorial depth', 1+v3(factorial(9)))
# self audit: x^r affine mod m
for m in (3,9,27):
    aff=[r for r in range(1,13) if any(all((x**r-(A*x+B))%m==0 for x in range(m)) for A in range(m) for B in range(m))]
    print('self-audit affine x^r mod',m,':',aff)
# VII trap
print('VII x^3-x as function: mod3 zero', all((x**3-x)%3==0 for x in range(3)), 'mod9 zero', all((x**3-x)%9==0 for x in range(9)), 'mod27 zero', all((x**3-x)%27==0 for x in range(27)))
