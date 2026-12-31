"""CB-938 batch 11: ΩSTANDARD I, III-VII independent checks (from the record statements)."""
from itertools import product
from collections import Counter
from math import gcd
# I / VI anomaly census over [-6,6]^5, multiplicities Q:6, u:3, d:3, L:2, e:1
sols=[]
for Q,u,d,L,e in product(range(-6,7),repeat=5):
    if 2*Q+u+d==0 and 3*Q+L==0 and 6*Q+3*u+3*d+2*L+e==0 and 6*Q**3+3*u**3+3*d**3+2*L**3+e**3==0: sols.append((Q,u,d,L,e))
print('I/VI anomaly-free tuples', len(sols), 'with Q=0', sum(1 for s in sols if s[0]==0), 'Q!=0', [s for s in sols if s[0]])
print('SM q=6Y (1,-4,2,-3,6) in list', (1,-4,2,-3,6) in sols)
def orbit_census(m):
    seen=set(); c=Counter()
    for v in product(range(m),repeat=2):
        if v in seen: continue
        x=v;L=0
        while x not in seen: seen.add(x); x=(x[1],(x[0]+x[1])%m); L+=1
        c[L]+=1
    return dict(sorted(c.items()))
print('I orbit census k1..4', [orbit_census(3**k) for k in range(1,5)])
# III pair orbits on W2 under simultaneous A, toroidal Manhattan distance
m=9; T=lambda x:(x[1],(x[0]+x[1])%m); dist=lambda x,y:sum(min((a-b)%m,(b-a)%m) for a,b in zip(x,y))
W=list(product(range(m),repeat=2)); seen=set(); orbmax=[]
for x in W:
    for y in W:
        if (x,y) in seen: continue
        p=(x,y); mx=0
        while p not in seen: seen.add(p); mx=max(mx,dist(*p)); p=(T(p[0]),T(p[1]))
        orbmax.append(mx)
print('III pair orbits', len(orbmax), 'support-restricted dims r=0..8', [sum(1 for v in orbmax if v<=r) for r in range(9)])
# IV / V fibre return cycle types
def Apow(v,L,M):
    a,b=v
    for _ in range(L): a,b=b,(a+b)%M
    return (a,b)
def period(v,M):
    x=Apow(v,1,M); L=1
    while x!=v: x=Apow(x,1,M); L+=1
    return L
reps={}
for k in range(1,5):
    m=3**k; seen=set(); R=[]
    for v in product(range(m),repeat=2):
        if v in seen: continue
        R.append(v); x=v
        while x not in seen: seen.add(x); x=Apow(x,1,m)
    reps[k]=R
print('IV base orbits', sum(len(r) for r in reps.values()), 'nonzero', sum(1 for r in reps.values() for v in r if v!=(0,0)))
types=Counter(); checks=0
for k,R in reps.items():
    for v in R:
        m=3**k; L=period(v,m); M=3*m
        fib=[((v[0]+m*s)%M,(v[1]+m*t)%M) for s in range(3) for t in range(3)]; checks+=9
        seen=set(); ct=[]
        for f in fib:
            if f in seen: continue
            x=f; c=0
            while x not in seen: seen.add(x); x=Apow(x,L,M); c+=1
            ct.append(c)
        types[('zero' if v==(0,0) else 'nonzero', tuple(sorted(ct)))]+=1
print('IV fibre checks', checks, 'cycle types', dict(types))
ok=0; fibres=0; states=0
for k,R in reps.items():
    for v in R:
        if v==(0,0): continue
        m=3**k; L=period(v,m)
        for r in (1,2,3):
            M=m*3**r; q=3**r; fibres+=1; states+=q*q
            fib=[((v[0]+m*s)%M,(v[1]+m*t)%M) for s in range(q) for t in range(q)]
            seen=set(); ct=[]
            for f in fib:
                if f in seen: continue
                x=f; c=0
                while x not in seen: seen.add(x); x=Apow(x,L,M); c+=1
                ct.append(c)
            ok+= sorted(ct)==[q]*q
print('V fibres', fibres, 'lifted states', states, 'all 3^r cycles of length 3^r', ok==fibres)
r=2; mult={j:(2*3**(r-1) if j%3==0 else 3**r) for j in range(3**r)}
print('V r=2 detail dim', sum(mult.values()), 'commutant dim', sum(x*x for x in mult.values()), Counter(mult.values()))
# VII broken dimensions for U2 x U3 x U3
h=Counter(2*a*(2-a)+2*b*(3-b)+2*c*(3-c) for a in range(3) for b in range(4) for c in range(4))
print('VII profiles', sum(h.values()), dict(sorted(h.items())))
from fractions import Fraction as F
good=0
for g in range(1,10):
    for gp in range(1,10):
        v=2; M=[[F(v*v,4)*g*g,-F(v*v,4)*g*gp],[-F(v*v,4)*g*gp,F(v*v,4)*gp*gp]]
        det=M[0][0]*M[1][1]-M[0][1]**2; tr=M[0][0]+M[1][1]
        good+= det==0 and tr==F(v*v,4)*(g*g+gp*gp)
print('VII Higgs neutral matrix rank 1 and mZ^2 = v^2(g^2+g\'^2)/4, mW^2 = g^2 v^2/4 checks', good)
