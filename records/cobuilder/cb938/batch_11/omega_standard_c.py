"""CB-938 batch 11: ΩSTANDARD XVI-XXIV independent checks (from the record statements)."""
from itertools import product, combinations
from collections import Counter
from math import cos, sin, pi, acos, sqrt
import cmath
# F27 = F3[g]/(g^3-g+1): g*(a,b,c) = (-c, a+c, b)
mulg=lambda v:((-v[2])%3,(v[0]+v[2])%3,v[1])
V3=[v for v in product(range(3),repeat=3) if any(v)]
neg=lambda v:tuple((-x)%3 for x in v)
proj=sorted({min(v,neg(v)) for v in V3})
det=lambda a,b,c:(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%3
tr=list(combinations(proj,3)); frames=[t for t in tr if det(*t)]
print('XVI directions',len(proj),'triples',len(tr),'independent',len(frames),'dependent',len(tr)-len(frames))
pnorm=lambda v:min(v,neg(v))
def gframe(F): return tuple(sorted(pnorm(mulg(d)) for d in F))
seen=set(); orbs=[]; free=True
for F in frames:
    F=tuple(sorted(F))
    if F in seen: continue
    o=[F]; x=gframe(F)
    while x!=F: o.append(x); x=gframe(x)
    seen|=set(o); orbs.append(o); free&= len(o)==13
print('XVI Singer frame orbits',len(orbs),'free',free)
# C3^3 Laplacian with signed basis moves
ev=Counter(sum(3 for x in k if x) for k in product(range(3),repeat=3)); print('XVI C3^3 Laplacian eigenvalues',dict(sorted(ev.items())))
# XVII reach profiles
def profile(F,start=0):
    S=[]; cur=[d for d in F]+[neg(d) for d in F]
    for _ in range(start): cur=[mulg(d) for d in cur]
    R={(0,0,0)}; out=[]
    for t in range(3):
        R={tuple((a+b)%3 for a,b in zip(r,s)) for r in R for s in [(0,0,0)]+cur}; out.append(len(R)); cur=[mulg(d) for d in cur]
    return tuple(out)
prof=Counter(profile(F) for F in frames); print('XVII reach profiles', dict(prof))
orbprof=Counter(profile(o[0]) for o in orbs); print('XVII Singer orbits per profile', dict(orbprof), 'orbit-constant', all(len({profile(F) for F in o})==1 for o in orbs))
canon=((1,0,0),(0,1,0),(0,0,1)); print('XVII polynomial basis all 13 phases', {profile(canon,s) for s in range(13)})
# XVIII triangle frustration
D={0,1,2}; c=lambda d:3-len(D&{(x+d)%13 for x in D})
print('XVIII c(d)=min(3,cyclic dist)', all(c(d)==min(3,min(d,13-d)) for d in range(13)))
mins=[];cnts=[]
for h in range(13):
    E=[c(a)+c((b-a)%13)+c((h-b)%13) for a in range(13) for b in range(13)]; mn=min(E); mins.append(mn); cnts.append(E.count(mn))
print('XVIII minima',mins,'minimizer counts',cnts,'configurations',13*169)
# XIX/XX F23 costs mod 9
m=9
G=[M for M in product(range(m),repeat=4) if all(((lambda a,b:(a*a+a*b-b*b)%m)(*((M[0]*x+M[1]*y)%m,(M[2]*x+M[3]*y)%m)))==((x*x+x*y-y*y)%m) for x,y in ((1,0),(0,1),(1,1)))]
act=lambda M,v:((M[0]*v[0]+M[1]*v[1])%m,(M[2]*v[0]+M[3]*v[1])%m)
reps=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(2,1),(3,1),(0,3)]
W=list(product(range(m),repeat=2)); orb={}
for v in W:
    o=frozenset(act(M,v) for M in G); orb[v]=o
print('XIX group order',len(G),'orbits',len(set(orb.values())),'reps cover',len({orb[r] for r in reps})==len(set(orb.values())))
Nm=lambda v:(v[0]*v[0]+v[0]*v[1]-v[1]*v[1])%m
C=lambda x,y:0 if x==y else 9+Nm(((x[0]-y[0])%m,(x[1]-y[1])%m))
def cmin(x,y): return min(C(x,act(M,y)) for M in G)
gap=Counter()
for x,y,z in product(reps,repeat=3):
    free=cmin(x,y)+cmin(y,z)+cmin(z,x)
    flat=min(C(x,act(M1,y))+C(act(M1,y),act(M2,z))+C(act(M2,z),x) for M1 in G for M2 in G)
    gap[flat-free]+=1
print('XIX gap histogram',dict(sorted(gap.items())),'beta=.2 curved',sum(v for g,v in gap.items() if g/9>.2),'beta=.5',sum(v for g,v in gap.items() if g/9>.5))
Cs={(x,y):cmin(x,y) for x in reps for y in reps}
print('XX symmetric', all(Cs[(x,y)]==Cs[(y,x)] for x in reps for y in reps), 'distinct-orbit costs', sorted({v for (x,y),v in Cs.items() if x!=y}))
H=Counter(Cs[(x,y)]-Cs[(x,b)]-Cs[(b,y)] for b in reps for x in reps for y in reps if x!=b and y!=b)
print('XX cases',sum(H.values()),'histogram',dict(sorted(H.items())))
# XXI kernel closed form
bad=0; offs=0
for k in range(2,8):
    Nj=lambda j:8*3**(j-1)
    for r in range(Nj(k)):
        offs+=1
        g=sum((Nj(j)*(r%Nj(j)==0)-Nj(j-1)*(r%Nj(j-1)==0))/3**(j-2) for j in range(2,k+1))
        if r%8: want=0
        elif r==0: want=16*(k-1)
        else:
            s=0; q=r//8
            while q%3==0: q//=3; s+=1
            want=16*s-8
        bad+= abs(g-want)>1e-9
print('XXI offsets',offs,'closed-form errors',bad)
for Nn in (8,24):
    lam=[4*sin(pi*mm/Nn)**2 for mm in range(Nn)]
    Gr=[sum(cmath.exp(2j*pi*mm*r/Nn)/lam[mm] for mm in range(1,Nn)).real/Nn for r in range(Nn)]
    print('XXI cycle pseudoinverse N',Nn,'max err',max(abs(Gr[r]-((Nn*Nn-1)/(12*Nn)-r*(Nn-r)/(2*Nn))) for r in range(Nn)))
# XXII eigenvalues of alpha L + beta K by direct projection, k=2..5
def Pj(vec,N,Nj):
    s=[0]*Nj
    for x,v in enumerate(vec): s[x%Nj]+=v
    f=Nj/N; return [s[x%Nj]*f for x in range(N)]
maxd=0; modes=0; gaps=[]
for k in range(2,6):
    N=8*3**(k-1); levels=[8*3**(j-1) for j in range(1,k+1)]; ev=[]
    for mm in range(N):
        e=[cmath.exp(2j*pi*mm*x/N) for x in range(N)]
        P=[Pj(e,N,Nj) for Nj in levels]
        Ke=[sum(3**(j-2)*(P[j-1][x]-P[j-2][x]) for j in range(2,k+1)) for x in range(N)]
        lamK=(Ke[1]/e[1]).real if abs(e[1])>0 else 0
        jfirst=min(j for j in range(1,k+1) if mm%(3**(k-j))==0); w=0 if jfirst==1 else 3**(jfirst-2)
        maxd=max(maxd,max(abs(Ke[x]-w*e[x]) for x in range(N))); modes+=1
        ev.append(4*sin(pi*mm/N)**2+w)
    gaps.append(min(ev[1:]))
print('XXII modes',modes,'max eigen-formula deviation',maxd,'gaps',gaps)
# XXIII BP1 = P on N=24
N=24
def B(v): return [sum(v[(x+t)%N] for t in range(8))/8 for x in range(N)]
import random; rng=random.Random(1); v=[rng.random() for _ in range(N)]
print('XXIII B P1 v = mean', max(abs(a-sum(v)/N) for a in B(Pj(v,N,8))))
# XXIV dispersion curvature
h=1e-4; mx=0
for i in range(1,1201):
    th=i/1000; w=lambda p:acos(cos(th)*cos(p)); cur=(w(h)-2*w(0)+w(-h))/h**2
    if th>=.1: mx=max(mx,abs(cur/(1/__import__('math').tan(th))-1))
print('XXIV max relative curvature error theta>=.1',mx,'thresholds',[acos(1-e) for e in (.01,.001,1e-6)])
