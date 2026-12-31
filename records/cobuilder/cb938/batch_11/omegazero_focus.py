"""CB-938 batch 11: ΩZERO III-VII independent checks (from the record statements)."""
import cmath
from math import pi, gcd
from itertools import product
# III nearest-grid score with M=L
def score(q,k):
    L=8*3**(k-1); j=round(L/q); s=sum(cmath.exp(2j*pi*t*(1/q-j/L)) for t in range(L))/L
    return j, abs(s)**2
for q in (5,8,12,24,27,72,81,125):
    print('III q',q,[(k,)+tuple(round(x,10) if isinstance(x,float) else x for x in score(q,k)) for k in range(1,6)])
# IV sign criterion
cases=0; bad=0
def v2(x):
    s=0
    while x%2==0: x//=2; s+=1
    return s
for k in range(1,6):
    L=8*3**(k-1)
    for q1 in range(1,65):
        for q2 in range(1,65):
            for s1,s2 in product((1,-1),repeat=2):
                cases+=1
                feas = L%q1==0 and L%q2==0 and all((-1)**(L//q)==s for q,s in ((q1,s1),(q2,s2)))
                pred = L%(q1*q2//gcd(q1,q2))==0 and all((s==-1)==(v2(q)==3) for q,s in ((q1,s1),(q2,s2)))
                bad+= feas!=pred
print('IV cases', cases, 'mismatches', bad)
# V,VI orbit addresses and first-coordinate ambiguity
def addr(a,b,m):
    N=(a*a+a*b-b*b)%m; u=N if N%3==1 else (-N)%m; return (u-1)//3
tot=0;buckets=0
for k in range(1,6):
    m=3**k; seen=set(); orbs=0; bad=0; A={}
    prim=[(a,b) for a in range(m) for b in range(m) if a%3 or b%3]
    for v in prim:
        if v in seen: continue
        orbs+=1; x=v; d=addr(*v,m)
        while x not in seen:
            seen.add(x); bad+= addr(*x,m)!=d; x=(x[1],(x[0]+x[1])%m)
    for a,b in prim: A.setdefault(a,set()).add(addr(a,b,m))
    tot+=len(prim); buckets+=len(A)
    print('V k',k,'states',len(prim),'orbits',orbs,'bad',bad,'addresses',sorted({addr(a,b,m) for a,b in prim})==list(range(3**(k-1))),
          '| VI every a has 3^(k-1) addresses', all(len(s)==3**(k-1) for s in A.values()), 'buckets', len(A))
print('VI primitive states k1..5', tot, 'buckets', buckets)
print('V seed (2,5): mod 9 d', addr(2,5,9), 'mod 27 d', addr(2,5,27))
# VII one-error syndrome decoder on (a,b,a+b,a+2b)
def decode(y,m):
    s=(y[2]-y[0]-y[1])%m; t=(y[3]-y[0]-2*y[1])%m; y=list(y)
    if s==0 and t==0: return tuple(y)
    if s==0: y[3]=(y[3]-t)%m
    elif t==0: y[2]=(y[2]-s)%m
    elif t==s: y[0]=(y[0]+s)%m
    elif t==2*s%m: y[1]=(y[1]+s)%m
    else: return None
    return tuple(y)
for k in range(1,5):
    m=3**k; tests=0; bad=0
    for a in range(m):
        for b in range(m):
            c=(a,b,(a+b)%m,(a+2*b)%m)
            for p in range(4):
                for e in range(1,m):
                    y=list(c); y[p]=(y[p]+e)%m; tests+=1; bad+= decode(y,m)!=c
    print('VII k',k,'tests',tests,'bad',bad)
print('VII two-error example', decode((2,8,1,3),9))
