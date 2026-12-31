# ΩINTERACTION X-XVIII
from fractions import Fraction as Fr
import itertools, math, random
from collections import Counter
# X
tot=bad=0;fc={}
for k in range(1,6):
    q=3**k;f2c=c2f=0
    for h in range(q):
        for z in range(q):
            tot+=1;h2=(h+z)%q;z2=(z+h2)%q
            bad+=((z2-h2)%q!=z) or ((h2-z)%q!=h) or (h2*h2+h2*z2-z2*z2-(h*h+h*z-z*z))%q
            f2c+= h==0 and h2!=0;c2f+= h!=0 and h2==0
    fc[q]=(f2c,c2f)
print("X pairs",tot,"failures",bad,"flat->curved, curved->flat",fc)
# XI two faces
C=[[2,-1],[-1,2]]
mv=lambda M,x,q:tuple(sum(M[i][j]*x[j] for j in range(len(x)))%q for i in range(len(M)))
def Qf(h,z,q): Cz=mv(C,z,q);return (sum(a*a for a in h)+sum(a*b for a,b in zip(h,Cz))-sum(a*b for a,b in zip(z,Cz)))%q
tot=bad=0
for q in (3,9,27):
    for h in itertools.product(range(q),repeat=2):
        for z in itertools.product(range(q),repeat=2):
            tot+=1;h2=tuple((a+b)%q for a,b in zip(h,mv(C,z,q)));z2=tuple((a+b)%q for a,b in zip(z,h2))
            zb=tuple((a-b)%q for a,b in zip(z2,h2));hb=tuple((a-b)%q for a,b in zip(h2,mv(C,zb,q)))
            bad+=(hb,zb)!=(h,z) or Qf(h2,z2,q)!=Qf(h,z,q)
print("XI evaluations",tot,"failures",bad)
h=(0,0);z=(1,0);h2=tuple(a+b for a,b in zip(h,mv(C,z,10**9)));h2=tuple(x if x<5e8 else x-10**9 for x in h2);z2=tuple(a+b for a,b in zip(z,h2));print("XI source witness h',z'",h2,z2)
def order(step,q,dim):
    import itertools
    best=1
    # order of linear map = lcm of orbit lengths of basis... compute on all states for q=3
    st=[s for s in itertools.product(range(q),repeat=dim)];o=1
    for s in st:
        x=step(s);n=1
        while x!=s: x=step(x);n+=1
        o=o*n//math.gcd(o,n)
    return o
stepXI=lambda s:(lambda h,z:(lambda h2:h2+tuple((a+b)%3 for a,b in zip(z,h2)))(tuple((a+b)%3 for a,b in zip(h,mv(C,z,3)))))(s[:2],s[2:])
print("XI full reduced order mod 3",order(stepXI,3,4),"; sum block A^2 mod 3 order",order(lambda s:((s[0]+s[1])%3,(s[0]+2*s[1])%3),3,2),"; difference block [[1,3],[1,4]] mod 3 order",order(lambda s:((s[0]+3*s[1])%3,(s[0]+4*s[1])%3),3,2))
# chain propagation, C=I+L on a path of 30 faces, unit source at 0
n=30;L=[[0]*n for _ in range(n)]
for i in range(n-1): L[i][i]+=1;L[i+1][i+1]+=1;L[i][i+1]-=1;L[i+1][i]-=1
Cc=[[L[i][j]+(i==j) for j in range(n)] for i in range(n)]
hh=[0]*n;zz=[0]*n;zz[0]=1;ok=True
for t in range(1,15):
    Cz=[sum(Cc[i][j]*zz[j] for j in range(n)) for i in range(n)];hh=[a+b for a,b in zip(hh,Cz)];zz=[a+b for a,b in zip(zz,hh)]
    ok&= hh[t]==(-1)**t and all(hh[d]==0 for d in range(t+1,n))
print("XI chain: leading h at distance t is (-1)^t, nothing beyond",ok)
# XII two faces alpha=1
def Ef(h,z,q,K): Kz=mv(K,z,q);return (sum(a*a for a in h)-sum(a*b for a,b in zip(h,Kz))+sum(a*b for a,b in zip(z,Kz)))%q
tot=bad=0;orders=[]
for q in (3,9,27):
    for h in itertools.product(range(q),repeat=2):
        for z in itertools.product(range(q),repeat=2):
            tot+=1;h2=tuple((a-b)%q for a,b in zip(h,mv(C,z,q)));z2=tuple((a+b)%q for a,b in zip(z,h2))
            zb=tuple((a-b)%q for a,b in zip(z2,h2));hb=tuple((a+b)%q for a,b in zip(h2,mv(C,zb,q)))
            bad+=(hb,zb)!=(h,z) or Ef(h2,z2,q,C)!=Ef(h,z,q,C)
    M=[[1,0,-2,1],[0,1,1,-2],[1,0,-1,1],[0,1,1,-1]]  # (h,z)->(h-Cz, z+h-Cz)
    P=[[int(i==j) for j in range(4)] for i in range(4)];o=0
    while True:
        P=[[sum(P[i][k]*M[k][j] for k in range(4))%q for j in range(4)] for i in range(4)];o+=1
        if P==[[int(i==j) for j in range(4)] for i in range(4)]: break
    orders.append(o)
print("XII evaluations",tot,"failures",bad,"full order mod 3,9,27",orders)
Mi=[[1,0,-2,1],[0,1,1,-2],[1,0,-1,1],[0,1,1,-1]];P=Mi;o=1
while P!=[[int(i==j) for j in range(4)] for i in range(4)]: P=[[sum(P[i][k]*Mi[k][j] for k in range(4)) for j in range(4)] for i in range(4)];o+=1
print("XII integer order",o)
for N in (12,30,60):
    print("XII periodic chain C=I+L max eigen N",N,max(1+2-2*math.cos(2*math.pi*j/N) for j in range(N)))
# local flux identity (random rationals) on periodic chain, K=alpha(I+L)
random.seed(5);ok=True
for _ in range(20):
    n=7;al=Fr(1,2);K=[[al*((i==j)*3-((j-i)%n in (1,n-1))) for j in range(n)] for i in range(n)]
    w=[Fr(random.randint(-5,5)) for _ in range(n)];x=[Fr(random.randint(-5,5)) for _ in range(n)]
    Kx=[sum(K[i][j]*x[j] for j in range(n)) for i in range(n)];y=[2*x[i]-w[i]-Kx[i] for i in range(n)]
    Kw=[sum(K[i][j]*w[j] for j in range(n)) for i in range(n)];Ky=[sum(K[i][j]*y[j] for j in range(n)) for i in range(n)]
    e_old=[(x[i]-w[i])**2+Fr(1,2)*(x[i]*Kw[i]+w[i]*Kx[i]) for i in range(n)]
    e_new=[(y[i]-x[i])**2+Fr(1,2)*(y[i]*Kx[i]+x[i]*Ky[i]) for i in range(n)]
    ok&= sum(e_new)==sum(e_old)
    diff=[e_new[i]-e_old[i] for i in range(n)];pred=[Fr(1,2)*(x[i]*(Ky[i]-Kw[i])-(y[i]-w[i])*Kx[i]) for i in range(n)]
    ok&= diff==pred
print("XII local density difference formula and global conservation (20 random cases)",ok)
# XIII orders and discriminants
def ordl(l,q):
    l=l.numerator*pow(l.denominator,-1,q)%q;M=[[1,(-l)%q],[1,(1-l)%q]];P=[r[:] for r in M];o=1
    while P!=[[1,0],[0,1]]: P=[[sum(P[i][k]*M[k][j] for k in range(2))%q for j in range(2)] for i in range(2)];o+=1
    return o
print("XIII orders l=1,2,3 mod 3,9,27",[[ordl(Fr(l),3**k) for k in (1,2,3)] for l in (1,2,3)])
print("XIII order l=1/2 mod 3^k k=1..5",[ordl(Fr(1,2),3**k) for k in range(1,6)])
def q3square(x):
    x=Fr(x)
    if x==0: return True
    v=0;n,d=x.numerator,x.denominator
    while n%3==0: n//=3;v+=1
    while d%3==0: d//=3;v-=1
    return v%2==0 and (n*d)%3==1
for l in [Fr(1),Fr(2),Fr(3),Fr(1,2),Fr(3,4),Fr(16,13),Fr(1,4),Fr(7,4),Fr(5,2),Fr(1,8),Fr(1,5),Fr(2,5),Fr(3,2),Fr(9,4),Fr(4,5),Fr(7,2),Fr(1,7),Fr(9,5),Fr(11,5)]:
    dsc=l*(l-4);print("XIII l",l,"disc",dsc,"Q3 square (isotropic)",q3square(dsc),"stable 0<l<4",0<l<4)
# XIV spectra and pullback
def Kn(n,w):
    V=list(itertools.product(range(3),repeat=n));idx={v:i for i,v in enumerate(V)};N=len(V)
    K=[[Fr(int(i==j)) for j in range(N)] for i in range(N)]
    for v in V:
        for j in range(n):
            for c in range(3):
                u=v[:j]+(c,)+v[j+1:]
                K[idx[v]][idx[u]]+= w(j+1)*((3 if c==v[j] else 0)-1)
    return V,K
def det(M):
    M=[r[:] for r in M];n=len(M);d=Fr(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i];d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i];M[r]=[M[r][k]-f*M[i][k] for k in range(n)]
    return d
for wname,w in (("2^-j",lambda j:Fr(1,2**j)),("2^-(j+1)",lambda j:Fr(1,2**(j+1)))):
    for n in (1,2,3):
        V,K=Kn(n,w);pred=Counter()
        for Sset in itertools.product((0,1),repeat=n):
            lam=1+3*sum(w(j+1) for j in range(n) if Sset[j]);pred[lam]+=2**sum(Sset)
        okd=all(det([[K[i][j]-(lam if i==j else 0) for j in range(len(V))] for i in range(len(V))])==0 for lam in pred)
        tr=sum(K[i][i] for i in range(len(V)))==sum(l*m for l,m in pred.items())
        print("XIV",wname,"n",n,"predicted eigenvalues singular",okd,"trace",tr,"max",max(pred),"formula",(4-Fr(3,2**n)) if wname=="2^-j" else (Fr(5,2)-Fr(3,2**(n+1))))
# pullback J and energy scaling, n=1->2, exact rational
w=lambda j:Fr(1,2**j)
V1,K1=Kn(1,w);V2,K2=Kn(2,w);idx1={v:i for i,v in enumerate(V1)}
J=[[Fr(int(v[:1]==u)) for u in V1] for v in V2]
KJ=[[sum(K2[i][k]*J[k][j] for k in range(9)) for j in range(3)] for i in range(9)];JK=[[sum(J[i][k]*K1[k][j] for k in range(3)) for j in range(3)] for i in range(9)]
hv=[Fr(2),Fr(-1),Fr(5)];zv=[Fr(1),Fr(3),Fr(-2)]
E=lambda K,h,z:sum(a*a for a in h)-sum(h[i]*sum(K[i][j]*z[j] for j in range(len(z))) for i in range(len(h)))+sum(z[i]*sum(K[i][j]*z[j] for j in range(len(z))) for i in range(len(z)))
Jh=[sum(J[i][j]*hv[j] for j in range(3)) for i in range(9)];Jz=[sum(J[i][j]*zv[j] for j in range(3)) for i in range(9)]
print("XIV K2 J = J K1",KJ==JK,"E2(Jh,Jz)=3E1",E(K2,Jh,Jz)==3*E(K1,hv,zv))
print("XIV weights (3/8)^j sum",sum(Fr(3,8)**j for j in range(1,200)).limit_denominator(100),"K max 1+3*3/5 =",1+Fr(9,5))
# XIV modular conservation tests: n=1..4, q=3..81, 64 configs
ev=bad=0
for n in (1,2,3,4):
    V,K=Kn(n,w);N=len(V)
    for q in (3,9,27,81):
        Kq=[[ (x.numerator*pow(x.denominator,-1,q))%q for x in r] for r in K];rng=random.Random(n*100+q)
        for _ in range(64):
            ev+=1;h=[rng.randrange(q) for _ in range(N)];z=[rng.randrange(q) for _ in range(N)]
            Kz=[sum(Kq[i][j]*z[j] for j in range(N))%q for i in range(N)];h2=[(a-b)%q for a,b in zip(h,Kz)];z2=[(a+b)%q for a,b in zip(z,h2)]
            zb=[(a-b)%q for a,b in zip(z2,h2)];hb=[(a+sum(Kq[i][j]*zb[j] for j in range(N)))%q for i,a in enumerate(h2)]
            Eq=lambda h,z:(sum(a*a for a in h)-sum(h[i]*sum(Kq[i][j]*z[j] for j in range(N)) for i in range(N))+sum(z[i]*sum(Kq[i][j]*z[j] for j in range(N)) for i in range(N)))%q
            bad+=(hb,zb)!=(h,z) or Eq(h2,z2)!=Eq(h,z)
print("XIV evaluations",ev,"failures",bad)
