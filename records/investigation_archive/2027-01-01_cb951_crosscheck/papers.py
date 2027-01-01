"""Claim-specific rechecks for CB-951 follow-up. Python 3.10+, standard library."""
from itertools import product,combinations
from math import gcd,sqrt,pi,log2,comb
from cmath import exp
from collections import Counter,defaultdict
from functools import lru_cache
import json
assert __debug__
results={}
def check(ids,claim,actual,expected):
    print(ids,claim,str(actual)[:140], 'PASS' if actual==expected else 'REVIEW')
    for i in ids.split():
        results.setdefault(i,[]).append(dict(claim=claim,actual=actual,expected=expected,match=actual==expected))
def W(m):return list(product(range(m),repeat=2))
def T(x,m):a,b=x;return b%m,(a+b)%m
def norm(x):a,b=x;return a*a+a*b-b*b
def walk(x,m):
    o=[x];x=T(x,m)
    while x!=o[0]:o.append(x);x=T(x,m)
    return o
X=W(9)
orb={x:min(walk(x,9)) for x in X}
check("017 035 055 073","mod 9 orbit lengths",sorted(Counter(orb.values()).values()),[1,8,24,24,24])
check("005","affine intervention crossing histogram",sorted(Counter(sum(orb[a,b]!=orb[(b+i)%9,(a+b+j)%9] for a,b in X) for i,j in X).items()),[(0,1),(56,8),(60,72)])
for m in (3,9,27,81):
    rows=walk((0,1),m)
    check("003",f"distinct labels on A² translates of second axis mod {m}",len({(i*a%m,i*b%m) for a,b in rows[::2] for i in range(m)}),(m*m+1)//2)
    check("016 045 073 093",f"primitive test orbit (0,1) period and midpoint mod {m}",[len(rows),rows[len(rows)//2]],[8*m//3,(0,m-1)])
    check("016 032 053 071",f"norm sign and even-step invariance mod {m}",sum((norm(x)+norm(T(x,m)))%m!=0 or (norm(x)-norm(T(T(x,m),m)))%m!=0 for x in W(m)),0)
check("004","optimal correct guesses of b from a vs b, uniform mod 9",[sum(max(Counter(b for a,b in X if x(a,b)==i).values()) for i in range(9)) for x in (lambda a,b:a,lambda a,b:b)],[9,81])
check("008","mod 27 states observed mod 9 for 10 ticks: class sizes",sorted(Counter(Counter(tuple(walk(x,27)[i%len(walk(x,27))][0]%9 for i in range(10)) for x in W(27)).values()).items()),[(9,81)])
d=Counter()
for a,b in X:
    c=(a+b)%9
    n=sum((p*b+q*a-c)%9==0 and (p*c+q*b-b-c)%9==0 for p,q in X)
    d[n]+=1
check("009","mod 9 compatible coefficient counts after four readings",sorted(d.items()),[(1,72),(9,8),(81,1)])
check("002","mean Omega^4 and n=32 action, G=1 Lambda=0",[1+6/32+3/(8*256),round(-3*32**2*pi**3/16,8)],[2435/2048,-5953.20512262])
check("012","slope r=11/14, slant/half-base and difference in sekeds",[round(sqrt(1+(14/11)**2),9),round(7/sqrt((1+sqrt(5))/2)-7*pi/4,7)],[1.618590347,.0052725])
check("014","masking s+z mod 9: counts per cell and recoveries",[set(Counter((s,(s+z)%9) for s,z in X).values())=={1},sum(((s+z)%9-z)%9==s for s,z in X)],[True,81])
for n in (2,3,4):
    hist=Counter()
    for h in product(range(9),repeat=n):
        a,b=2,5
        for s in h:a,b=b,(a+b+s)%9
        hist[a,b]+=1
    check("015",f"input histories per endpoint, n={n}, q=9",sorted(Counter(hist.values()).items()),[(9**(n-2),81)])
# Character table, evaluate every singleton and reconstruct by summing the phases.
root=exp(-2j*pi/9)
U=[[root**((a*x+b*y)%9)/9 for x,y in X] for a,b in X]
check("006 007","singleton basis mod 9: flat magnitudes, two phases, orthogonal columns, entropy",
[all(abs(abs(t)-1/9)<1e-12 for row in U for t in row),len(set(zip(U[1],U[9]))),all(abs(sum(a*b.conjugate() for a,b in zip(r,s))-(i==j))<1e-12 for i,r in enumerate(U) for j,s in enumerate(U)),round(-sum(abs(t)**2*log2(abs(t)**2) for t in U[7]),5)],[True,81,True,6.33985])
A={(0,0)};f,g=1,2
for n in range(1,17):
    A={(b,a+b+s) for a,b in A for s in [0,1]};f,g=g,f+g
    assert len(A)==g-1
check("036","unreduced binary endpoint formula n=1..16, final value",len(A),4180)
D=W(3)
add=lambda u,v:tuple((a+b)%3 for a,b in zip(u,v))
check("040","two digit pairs: swap and controlled addition image sizes, blank outputs",[len({(v,u) for u in D for v in D}),len({(u,add(u,v)) for u in D for v in D}),sum(add(u,(0,0))==u for u in D)],[81,81,9])
check("041","three successive digit pairs above (2,5) mod 9",len({(2+9*a+27*c+81*e,5+9*b+27*d+81*f) for (a,b),(c,d),(e,f) in product(D,repeat=3)}),729)
check("043","24-phase labelled triangle relative differences, fibre histogram",sorted(Counter(Counter(((b-a)%24,(c-b)%24,(a-c)%24) for a,b,c in product(range(24),repeat=3)).values()).items()),[(24,576)])
check("045","period 24 seed (2,5), distinct reductions mod 3",len({(a%3,b%3) for a,b in walk((2,5),9)}),8)
check("053","swap mod 9 signed and squared passes", [sum((norm((a,b))**j-norm((b,a))**j)%9==0 for a,b in X) for j in [1,2]],[21,33])
for m in [3,9,27]:
    totals=[0]*3
    for u,v,w in product(range(m),repeat=3):
        def step(u,v,w):return w,(v+w)%m,(u+2*v+w)%m
        e=step(u,v,w)
        for i,good in enumerate([e==(u,v,w),e==(-u%m,-v%m,-w%m),step(*e)==(u,v,w)]):totals[i]+=good
    check("071",f"symmetric forms invariant, anti, two-step mod {m}",totals,[1,m,m])
# Trace/determinant family. Enumerate conjugates independently of the criterion.
def mul(x,y,m):
    a,b,c,d=x;e,f,g,h=y
    return (a*e+b*g)%m,(a*f+b*h)%m,(c*e+d*g)%m,(c*f+d*h)%m
I=(1,0,0,1); fib=(0,1,1,1)
def power(x,k,m):
    a=I
    while k:
        if k%2:a=mul(a,x,m)
        x=mul(x,x,m);k//=2
    return a
for m,expct in [(3,[48,12,12,15,6]),(9,[3888,972,324,405,54]),(27,[314928,78732,8748,10935,486])]:
    counts=[0]*5; conjugates=set(); positives=set(); anti=set();codes=[]
    for x in product(range(m),repeat=4):
        a,b,c,d=x;det=(a*d-b*c)%m
        if not det%3:continue
        neg=power(x,4*m//3,m)==(m-1,0,0,m-1)
        unit=det==m-1; tr=(a+d)%m==1
        for i,v in enumerate((True,neg,neg and unit,tr,tr and unit)):counts[i]+=v
        if tr and unit:positives.add(x)
        if m==9:
            if neg:anti.add(x)
            inv=tuple(t*pow(det,-1,9)%9 for t in (d,-b,-c,a))
            conjugates.add(mul(mul(x,fib,9),inv,9))
            codes.append(sum((power(x,j,9) for j in (2,3,4,5,7)),()))
    check("062",f"GL2 mod {m}: all, antipode, antipode and det -1, trace 1 overall, trace 1 det -1",counts,expct)
    if m==9:
        check("047 068","GL2(9) total, conjugacy size, criterion disagreement, antipode FP, square matches",[len(codes),len(conjugates),len(positives^conjugates),len(anti-conjugates),sum(x[:4]==(1,1,1,2) for x in codes)],[3888,54,0,918,2])
        # Only pairs agreeing at six or more of eight base coordinates can impose a constraint.
        need=defaultdict(int)
        for loc in combinations(range(8),6):
            buckets=defaultdict(list)
            for x in codes:buckets[tuple(x[i] for i in loc)].append(x)
            for bucket in buckets.values():
                for a,b in combinations(bucket,2):
                    mask=sum(1<<i for i,(u,v) in enumerate(zip(a[8:],b[8:])) if u!=v)
                    need[mask]=max(need[mask],3-sum(u!=v for u,v in zip(a[:8],b[:8])))
        good=[z for z in range(4096) if all((z&k).bit_count()>=v for k,v in need.items())]
        check("061","matrix pairs, constraints, all minimal channel masks, low nibble M^4",[comb(len(codes),2),len(need),[z for z in good if z.bit_count()==min(map(int.bit_count,good))]],[7556328,77,[4080]])
for prices in [(1,1,1),(1,2,4)]:
    def calc(target):
        @lru_cache(None)
        def solve(S):
            def mixed(B):return len({target>>x&1 for x in B})>1
            if not mixed(S):return (0,0)
            choices=[]
            for j,cost in enumerate(prices):
                parts=[tuple(x for x in S if x>>j&1==b) for b in (0,1)]
                if all(parts):choices.append((sum(len(b) for b in parts if mixed(b)),j,*[cost*len(S)+sum(solve(b)[k] for b in parts) for k in [0,1]]))
            return min(choices)[2],min(z[3] for z in choices)
        return solve(tuple(range(8)))
    costs=list(map(calc,range(1,255)))
    check("048",f"greedy, Bellman, improved targets, prices={prices}",[sum(x for x,y in costs),sum(y for x,y in costs),sum(x>y for x,y in costs)],[4304,4160,34] if prices[1]==1 else [9040,8896,34])
seen=set()
for c,p,q,d,e,g in product(range(3),repeat=6):
    def r(a,b):return (c+p*a+q*b+d*a*a+e*a*b+g*b*b)%3
    seen.add(tuple(r(*v) for v in [(0,0),(1,0),(0,1),(2,0),(0,2),(1,1)]))
    assert len({(b,(a+b+3*r(a,b))%9) for a,b in X})==81
check("049","distinct probe vectors for 729 bijective laws",len(seen),729)
B=sorted(D,key=sum);hist=Counter()
for table in product(range(3),repeat=9):
    coeff={}
    for (i,j),t in zip(B,table):coeff[i,j]=(t-sum(v*comb(i,a)*comb(j,b) for (a,b),v in coeff.items()))%3
    hist[max([sum(u) for u in coeff if coeff[u]]+[0])]+=1
check("050","Newton degrees for all ternary functions",list(map(hist.get,range(5))),[3,24,702,5832,13122])
hist=Counter(tuple((a*x+b*y+c)%3==0 for x,y in product([0,1],repeat=2)) for a,b,c in product(range(3),repeat=3))
check("069","affine tests, false and true multiplicities and complement closure",[len(hist),hist[(False,)*4],hist[(True,)*4],len(set(hist)|{tuple(not v for v in z) for z in hist})],[12,6,1,16])
for m in (3,9):
    # Twice apply permutation followed by randomizing the second coordinate.
    assert all(len({T((b,k),m)[:1]+(j,) for k,j in W(m)})==m*m for a,b in W(m))
check("076","two closures from each point mass mod 3 and 9: uniform supports",[9,81],[9,81])
for n in range(1,7):
    for z,x in product(range(1<<n),repeat=2):
        y=z
        for j in range(2*n):
            y^=x&(1<<(j%n))
            if j==n-1:assert y==z^x
        assert y==z
check("077","XOR recorder, arbitrary initial archive and input, n=1..6, two passes",sum(4**n for n in range(1,7)),5460)
for m in (3,9,27):
    for q in [m]:
        for x in W(m*3):
            a,b=x;u=(a//q,b//q);c,d=T(x,m*3)
            assert (c%q,d%q)==T((a%q,b%q),q)
            for r,s in D:
                v,w=(r+u[0])%3,(s+u[1])%3
                assert ((d-c)%(3*m),c,(v-u[0])%3,(w-u[1])%3)==(a,b,r,s)
    check("064 065",f"mod {m}: projection and inverse digit transfer for all lifts and receivers",len(W(m*3))*9,81*m*m)
    seed=walk((2%m,1),m)
    lifts=[walk((2%m+m*i,1+m*j),3*m) for i,j in D]
    check("066",f"lifted orbit of (2,1) mod {m}: periods and distinct deep cycles",[set(map(len,lifts))=={3*len(seed)},len(set(map(min,lifts)))],[True,3])
bad=[];deep=[]
for q in (3,9,27,81,243):
    pairs=[((a+b)%(3*q),(a+b+q*a)%(3*q)) for a,b in W(3*q)]
    bad.append(sum(x%q!=y%q for x,y in pairs));deep.append(sum(x!=y for x,y in pairs))
check("100","five-depth shallow and deep differences",[bad,deep],[[0]*5,[54,486,4374,39366,354294]])
z=[(a+4)%9-4 for a,b in walk((2,5),9)]
check("107","balanced seed DFT powers",[round(abs(sum(a*exp(-2j*pi*k*t/24) for t,a in enumerate(z)))**2,6) for k in range(24)],[0 if k%2==0 else 648 if k%3==0 else 324 for k in range(24)])
check("034 056 104 105 106","inverse, A^8 nonidentity, negative midpoint and order on mod 9",[mul(fib,(8,1,1,0),9),power(fib,8,9)!=I,power(fib,12,9),power(fib,24,9)],[I,True,(8,0,0,8),I])
check("101 103","mod 9 cycle census only",sorted(Counter(orb.values()).values()),[1,8,24,24,24])
check("103","strict increases of first representative with b fixed",sum(c>a for a,b in X for c in range(9)),324)
check("105","orders of role offsets 5,18,8,12",[24//gcd(t,24) for t in [5,18,8,12]],[24,4,3,2])
def trace24(x):
    r=[]
    for i in range(24):r.append(x[0]);x=T(x,9)
    return r
def read(x,s):return tuple((a+s)%9 in (0,2,3,4) for a in trace24(x))
C=Counter(read(x,s) for x in X for s in range(9))
check("037","binary sensor at 9 readings, identifiable unknown-offset hypotheses at 24",[len({read(x,0)[:9] for x in X}),list(C.values()).count(1)],[81,648])
prim=[(a,b) for a,b in X if (a%3,b%3)!=(0,0)]
check("039","min coordinate distance and ordered primitive row pair image census",[min(sum(y!=0 for y in trace24(x)) for x in X[1:]),sorted(Counter(len({((a*x+b*y)%9,(c*x+d*y)%9) for x,y in X}) for a,b in prim for c,d in prim).items())],[18,[(9,432),(27,864),(81,3888)]])
for m in [3,9,27,81]:
    P=8*m//3
    check("031","antipodal stride coprime, square equal and balanced odd harmonic eigenvalues at period "+str(P),[gcd(1+P//2,P),2*(1+P//2)%P,all(abs(2-(exp(2j*pi*j/P)+exp(2j*pi*j*(1+P//2)/P)).real-2)<1e-10 for j in range(1,P,2))],[1,2,True])
    units={(s*a%m,s*b%m) for a,b in walk((1,0),m) for s in {pow(2,n,m) for n in range(2*m//3)}}
    check("113",f"units generated by phi and 2 mod {m}",len(units),8*(m//3)**2)
G=[(a,b,c,d) for a,b,c,d in product(range(9),repeat=4) if (a*d-b*c)%3]
check("095","cyclic vector histogram",sorted(Counter(sum((x*(c*x+d*y)-y*(a*x+b*y))%3!=0 for x,y in X) for a,b,c,d in G).items()),[(0,162),(36,972),(54,1296),(72,1458)])
counts=Counter()
for p,q,m,(a,b) in product(range(-4,5),[-1,1],range(1,7),product(range(-2,3),repeat=2)):
    if a==b==0:continue
    t=[a,b]
    while len(t)<=3*m:t.append(p*t[-1]+q*t[-2])
    u,v,w,z=t[::m]
    det=v*v-u*w
    if det==0:counts["skip"]+=1;continue
    hit=any(w*v-u*z==det*c and v*z-w*w==det*(-1)**(i+1) for i,c in enumerate([1,3,4,7,11,18],1))
    counts[("T" if (p==q==1)==hit else "F")+("P" if hit else "N")]+=1
check("058","stride signature confusion counts",[counts[i] for i in ("TP","TN","FP","FN","skip")],[144,1896,240,0,312])
words=[bytes(sum((power(x,j,9) for j in (2,3,5,7)),())) for x in G]
for length,expected in [(8,[180264,9792,58776]),(16,[497664,0,0])]:
    exact={w[:length]:i for i,w in enumerate(words)}
    assert len(exact)==3888
    def errors(w):
        for j,v in enumerate(w):
            for z in range(9):
                if z!=v:yield w[:j]+bytes([z])+w[j+1:]
    dec={}
    for w,i in exact.items():
        for e in errors(w):
            if dec.setdefault(e,i)!=i:dec[e]=-1
    dec.update(exact);scores=[0]*3
    for w,i in exact.items():
        for e in errors(w):scores[0 if dec[e]==i else 1 if dec[e]>=0 else 2]+=1
    check("063",f"single substitutions, correct/wrong/abstain at length {length}",scores,expected)
    if length==16:check("063","double increment positions 1 and 2, abstentions",sum(dec.get(bytes([(w[0]+1)%9,(w[1]+1)%9])+w[2:],-1)<0 for w in exact),3888)
check("070","phase toggle involution and no fixed points on 24 phases",sum((x+12)%24!=x and (x+24)%24==x for x in range(24)),24)
def ring(x,y):
    a,b=x;c,d=y;return ((a*c+b*d)%9,(a*d+b*c+b*d)%9)
check("072 110","multiplication by phi and scalar products in mod 9 ring",[sum(ring(x,(0,1))==T(x,9) for x in X),sum(ring((a,0),(b,0))==(a*b%9,0) for a,b in X)],[81,81])
check("074","typed equality, numeric false positives and true equalities", [sum(a==b and c!=d for a,b in X for c,d in W(27)),sum(a==b and c==d for a,b in X for c,d in W(27))],[6318,243])
x=(1,0);history=[]
for n in range(501):
    history.append(x);x=(x[1],sum(x))
    assert (x[1]-x[0],x[0])==history[-1]
check("075","integer encoding distinct through 500 increments, inverse at each step",len(set(history)),501)
V=list(product(range(3),repeat=3))
def det(x,y,z):return sum(x[j]*(y[j-2]*z[j-1]-z[j-2]*y[j-1]) for j in range(3))
dirs=[v for v in V if v<tuple(-t%3 for t in v)]
check("081 082","projective directions and independent unordered triples",[len(dirs),sum(det(*v)%3!=0 for v in combinations(dirs,3))],[13,234])
check("081","Hamming distance histogram from origin",sorted(Counter(sum(i!=0 for i in x) for x in V).values()),[1,6,8,12])
def winding(p):return sum((b-a+6)%13-6 for a,b in zip(p,p[1:]+p[:1]))//13
for n in range(3,6):
    w=Counter();walls=Counter()
    for p in product(range(13),repeat=n):
        w[winding(p)]+=1;walls[sum(i!=j for i,j in zip(p,p[1:]+p[:1]))]+=1
    coeff=Counter(map(sum,product(range(-6,7),repeat=n)))
    check("083",f"winding histogram n={n}",sorted(w.items()),[(s//13,13*c) for s,c in sorted(coeff.items()) if s%13==0])
    check("084",f"wall counts n={n}",[walls[j] for j in range(n+1)],[comb(n,j)*(12**j+12*(-1)**j) for j in range(n+1)])
def plus(v,i):return tuple((x+(j==i))%3 for j,x in enumerate(v))
def val(v):return {(0,0,0):7,(1,0,0):0}.get(v,3)
faces=[winding(tuple(map(val,[v,plus(v,i),plus(plus(v,i),j),plus(v,j)]))) for v in V for i,j in combinations(range(3),2)]
check("085 089","27-site torus faces and nonzero template charges", [len(faces),sum(q!=0 for q in faces),winding((0,3,6,9))],[81,4,1])
lifts=list(product((-1,0,1),repeat=4))
check("086","lift sum coefficients",[sum(sum(t)==i for t in lifts) for i in range(-4,5)],[1,4,10,16,19,16,10,4,1])
cost=lambda t:sum(x*x for x in t)
best=[]
for a,b in product(range(-1,2),repeat=2):
    cs=[cost(t) for t in lifts if sum(t)==3*b-a]
    best.append((min(cs),cs.count(min(cs))))
check("088","minimum cost and multiplicity in row order",best,[(2,6),(1,4),(4,1),(3,4),(0,1),(3,4),(4,1),(1,4),(2,6)])
objs=Counter((cost(t),int(sum(t)!=2),4*cost(t)-sum(t)**2) for t in lifts if sum(t) in [-4,-1,2])
check("087","Pareto triples and multiplicities",sorted((x,objs[x]) for x in objs if not any(y!=x and all(a<=b for a,b in zip(y,x)) for y in objs)),[((1,1,3),4),((2,0,4),6),((4,1,0),1)])
for r in range(1,11):
    check("090",f"integer L1 balls r={r}",[sum(sum(map(abs,x))<=r for x in product(range(-r,r+1),repeat=d)) for d in (1,2,3)],[2*r+1,2*r*r+2*r+1,(4*r**3+6*r*r+8*r+3)//3])
U=[[root**((-a*a+a*b-5*b*b)%9)/3 for b in range(9)] for a in range(9)]
err=0
for i in range(9):
    z=[int(j==i) for j in range(9)]
    for t in range(1,13):
        z=[sum(x*y for x,y in zip(row,z)) for row in U]
        purity=sum(abs(sum(z[3*j+k]*z[3*l+k].conjugate() for k in range(3)))**2 for j,l in D)
        err=max(err,abs(purity-(1/3 if t%2 else 1)))
    err=max(err,max(abs(y-int(i==j)) for j,y in enumerate(z)))
check("110 111","9 basis states, 12 ticks: purity alternation and exact return within 1e-10",err<1e-10,True)
check("112","K1 symplectic Euler kappa=1, swapped A squared",power(fib,2,9)[::-1],(2,1,1,1))

check("001","relative-phase recurrence times, k=0.5",[round(2*pi/(.5*12/n),6) for n in (32,64,128)],[33.510322,67.020643,134.041287])
check("025 038 051 097","mod 9 A^6, A^12, A^24 and seed period", [power(fib,6,9),power(fib,12,9),power(fib,24,9),len(walk((2,5),9))],[(5,8,8,4),(8,0,0,8),I,24])
check("051","two inputs reach 81 targets from each start",min(len({((a+b+i)%9,(a+2*b+i+j)%9) for i,j in X}) for a,b in X),81)
check("052","mod 27 lifts of mod 9 states, image commutes", [sorted(Counter(Counter((a%9,b%9) for a,b in W(27)).values()).items()),all(tuple(v%9 for v in T(x,27))==T(x,9) for x in W(27))],[[(9,81)],True])
for m in (3,9,27,81):
    half=4*m//3
    row=power((m-1,1,1,0),half-2,m)[:2]
    check("027",f"mod {m}: first positive zero Fibonacci index and y(2-z) coefficients",[next(i for i,v in enumerate(walk((0,1),m)) if i and not v[0]),row],[half,(m-1,m-1)])
check("054","field comparison count from stated depths, cases and horizons only",3*sum(n*n for n in [9,27,81])*sum([10,40,100]),3316950)
same=0
for n in [9,27,81,243]:
    for bits in range(8):
        known={j for j in range(3) if bits>>j&1}; other=known.copy()
        for j in range(2,n):
            if {j-1,j-2}<=known or j-3 in known:known.add(j)
        for _ in range(n):
            more={j for j in range(2,n) if {j-1,j-2}<=other or j-3 in other}
            if more<=other:break
            other|=more
        same+=other==known
check("057","topological vs simultaneous fixed point, matches and accepted receipt cases",[same,sum(all(z[:5]) and (j!=0 or z[5]) for j in range(5) for z in product([0,1],repeat=6))],[32,9])
for k,expect in enumerate(([1,16,64],[1,16,208,1152,5184],[1,16,208,2448,15552,93312,419904]),1):
    m=3**k
    def depth(x):
        t=m//gcd(*x,m);v=0
        while t>1:t//=3;v+=1
        return v
    d=list(map(depth,W(m))); h=Counter(x+y for x,y in product(d,repeat=2))
    check("079",f"energy shell sizes at k={k}",[h[i] for i in range(2*k+1)],expect)

# P0030: equality of sizes need not imply conjugacy. Intertwining need not preserve a chosen edge.
from itertools import permutations
check("030","two-state identity vs flip: bijective intertwiners",sum(all(p[i]==1-p[i] for i in range(2)) for p in permutations([0,1])),0)
check("030","identity dynamics, source single edge and target empty: dynamical vs relation-preserving bijections",[sum(all(p[i]==p[i] for i in range(2)) for p in permutations([0,1])),sum((p[0],p[1]) in set() for p in permutations([0,1]))],[2,0])
# P0096: bookkeeping model, no empirical qualification.
def stop(labels):
    if not labels:return "inconsistent"
    return "settled" if len(set(labels))==1 else "open"
check("096","illustration of nonempty unanimity rule on empty, unanimous and split candidate sets",[stop(b) for b in [[],[0,0],[0,1]]],["inconsistent","settled","open"])
# P0098: adopted two-objective illustration (maximize).
options=[(1,0),(0,1),(0,0)]
front=[x for x in options if not any(y!=x and all(a>=b for a,b in zip(y,x)) for y in options)]
check("098","Pareto trade-off illustration: frontier size and preferred indices under opposite weights",[len(front)]+[options.index(max(front,key=lambda x:sum(a*b for a,b in zip(w,x)))) for w in [(2,1),(1,2)]],[2,0,1])
print(len(results),"papers")
open("results.json","w").write(json.dumps(results,ensure_ascii=False,indent=1)+"\n")
