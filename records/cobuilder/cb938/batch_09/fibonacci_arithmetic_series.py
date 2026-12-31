# Independent recompute for the Fibonacci arithmetic series (bridge, norm shells, norm identity,
# multiprime identity, nonunit fibres). Written from the record statements; standard library only.
from math import isqrt, gcd
from fractions import Fraction
import json
out={}
def mm(X,Y,q=None):
    r=[[X[0][0]*Y[0][0]+X[0][1]*Y[1][0],X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],[X[1][0]*Y[0][0]+X[1][1]*Y[1][0],X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
    return [[v%q for v in row] for row in r] if q else r
def mp(X,n,q=None):
    R=[[1,0],[0,1]]
    while n:
        if n&1: R=mm(R,X,q)
        X=mm(X,X,q); n>>=1
    return R
A=[[0,1],[1,1]]; B=mm(A,A); I=[[1,0],[0,1]]
# --- bridge
B4=mp(B,4); C=[[(B4[i][j]-I[i][j])//3 for j in range(2)] for i in range(2)]
out['bridge_B4_minus_I_over_3']=C; out['bridge_detC']=C[0][0]*C[1][1]-C[0][1]*C[1][0]
def order(M,q):
    P=M; n=1
    while P!=[[1%q,0],[0,1%q]]: P=mm(P,M,q); n+=1
    return n
out['bridge_B_order_mod3k']=[order(B,3**k) for k in range(1,7)]
ok=True
for j in range(6):
    P=mp(B,4*3**j); D=[[P[i][l]-I[i][l] for l in range(2)] for i in range(2)]
    if any(D[i][l]%3**(j+1) for i in range(2) for l in range(2)): ok=False
    if [[(D[i][l]//3**(j+1))%3 for l in range(2)] for i in range(2)]!=[[c%3 for c in r] for r in C]: ok=False
out['bridge_(B^(4*3^j)-I)/3^(j+1)=C_mod3_j0..5']=ok
# exact valuation on primitive vectors mod 3^6 (all primitive vectors with entries in 0..242)
def v3(n):
    if n==0: return 99
    c=0
    while n%3==0: n//=3; c+=1
    return c
okv=True; cnt=0
for j in range(5):
    P=mp(B,4*3**j)
    for a in range(27):
        for b in range(27):
            if a%3==0 and b%3==0: continue
            w=(P[0][0]*a+P[0][1]*b-a, P[1][0]*a+P[1][1]*b-b)
            cnt+=1
            if min(v3(w[0]),v3(w[1]))!=j+1: okv=False
out['bridge_exact_valuation_primitive']=(okv,cnt)
# --- norm shells: count families by ideal theory: product(e_p+1) over split primes, inert exponents even
def factor(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def nfam(q):
    c=1
    for p,e in factor(q).items():
        if p==5: continue
        if p%5 in (1,4): c*=e+1
        elif e%2: return 0
    return c
F={q:nfam(q) for q in range(1,10001)}
allowed=sum(1 for v in F.values() if v); total=sum(F.values()); mx=max(F.values())
out['shells_ideal_count']=dict(allowed=allowed,total=total,max=mx,maxq=min(q for q in F if F[q]==mx))
# second method: exact reduced representatives sqrt(q)<=u<phi^2 sqrt(q), u=a+b*phi, v=a+b*phi', u,v>0
# compare x+y*sqrt5 >= 0 exactly
def sgn(x,y):  # sign of x + y*sqrt5, x,y Fractions
    if x>=0 and y>=0: return 0 if x==0 and y==0 else 1
    if x<=0 and y<=0: return -1
    s=x*x-5*y*y
    if x>0: return 1 if s>0 else (-1 if s<0 else 0)
    return -1 if s>0 else (1 if s<0 else 0)
reps={}
for a in range(-5,101):
    for b in range(-5,101):
        q=a*a+a*b-b*b
        if q<1 or q>10000: continue
        # u = a+b/2 + (b/2)sqrt5 ; v = a+b/2 - (b/2)sqrt5
        ux,uy=Fraction(2*a+b,2),Fraction(b,2)
        if sgn(ux,uy)<=0 or sgn(ux,-uy)<=0: continue
        # u^2 >= q and u^2 < phi^4 q ; u^2 = ux^2+5uy^2 + 2uxuy sqrt5 ; phi^4=(7+3sqrt5)/2
        u2x,u2y=ux*ux+5*uy*uy,2*ux*uy
        if sgn(u2x-q,u2y)<0: continue
        if sgn(u2x-Fraction(7*q,2),u2y-Fraction(3*q,2))>=0: continue
        reps.setdefault(q,[]).append([a,b])
out['shells_exact_reps']=dict(allowed=len(reps),total=sum(len(v) for v in reps.values()),agree_with_ideal_count=all(len(reps.get(q,[]))==F[q] for q in F))
out['shells_first']=[[q,sorted(reps[q])] for q in sorted(reps)[:25]]
# --- norm identity: fibre of norm q mod 3^k is one B orbit (k=1..6, 7 values of q)
fib_ok=0; fib_n=0; sizes={}
for k in range(1,7):
    m=3**k
    Nmod={}
    for a in range(m):
        for b in range(m):
            Nmod.setdefault((a*a+a*b-b*b)%m,[]).append((a,b))
    for q in (1,4,5,11,19,121,209):
        S=Nmod.get(q%m,[]); fib_n+=1
        x=S[0]; orb={x}; y=x
        while True:
            y=((B[0][0]*y[0]+B[0][1]*y[1])%m,(B[1][0]*y[0]+B[1][1]*y[1])%m)
            if y==x: break
            orb.add(y)
        sizes[(k,q)]=len(S)
        if orb==set(S) and len(S)==4*3**(k-1): fib_ok+=1
out['norm_identity_fibres_single_orbit']=f"{fib_ok}/{fib_n}"
# --- multiprime: compositions and mod 11
def mul(z,w): a,b=z; c,d=w; return (a*c+b*d, a*d+b*c+b*d)
out['mp_compositions']=[mul((3,1),(3,1)),mul((3,1),(3,2)),mul((3,2),(3,2))]
out['mp_roots_mod11']=[r for r in range(11) if (r*r-r-1)%11==0]
out['mp_residues']=[((3+1*r)%11) for r in (4,8)],[((3+2*r)%11) for r in (4,8)]
def hroot(p,k,r):
    m=p**k
    for _ in range(k+2): r=(r-(r*r-r-1)*pow(2*r-1,-1,m))%m
    return r
def vp(n,p,k):
    n%=p**k; c=0
    while c<k and n%p==0: n//=p; c+=1
    return c
coll=0; fams=0; tight_coll=0
for q,L in reps.items():
    f=factor(q); sp=[p for p in f if p!=5 and p%5 in (1,4)]
    fams+=len(L)
    sig=[]; sig_low=[]
    for a,b in L:
        s=[];s2=[]
        for p in sp:
            e=f[p]; k=-(-e//2)
            r0=[r for r in range(p) if (r*r-r-1)%p==0]
            rr=[hroot(p,k,r) for r in r0]
            s.append(tuple(vp(a+b*r,p,k) for r in rr))
            if k-1>=1 and e>2*(k-1):
                rr2=[hroot(p,k-1,r) for r in r0]; s2.append(tuple(vp(a+b*r,p,k-1) for r in rr2))
            else: s2.append(s[-1])
        sig.append(tuple(s)); sig_low.append(tuple(s2))
    if len(set(sig))<len(sig): coll+=1
    if len(set(sig_low))<len(sig_low): tight_coll+=1
out['mp_families']=fams; out['mp_q_with_collision_at_ceil(e/2)']=coll; out['mp_q_with_collision_one_depth_lower']=tight_coll
# --- nonunit fibres: depths 1..6
res=[]
for k in range(1,7):
    m=3**k; seen=set(); orbits=[]
    for a in range(m):
        for b in range(m):
            if (a,b) in seen: continue
            o=[]; y=(a,b)
            while y not in seen:
                seen.add(y); o.append(y); y=((B[0][0]*y[0]+B[0][1]*y[1])%m,(B[1][0]*y[0]+B[1][1]*y[1])%m)
            orbits.append(o)
    fib={}
    for o in orbits:
        a,b=o[0]; fib.setdefault((a*a+a*b-b*b)%m,[]).append(len(o))
    ok=True
    for q,L in fib.items():
        size=sum(L)
        if q==0:
            if size!=9**(k//2) or len(L)!=3**(k//2): ok=False
        else:
            s=v3(q)//2
            if v3(q)%2 or size!=4*3**(k-1) or len(L)!=3**s or any(l!=4*3**(k-s-1) for l in L): ok=False
    res.append(dict(k=k,orbits=len(orbits),fibres=len(fib),zero=[sum(fib[0]),len(fib[0])],formulas_ok=ok))
out['nonunit']=res
print(json.dumps(out,default=str))
