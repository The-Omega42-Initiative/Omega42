# ΩINTERACTION I-IX
from collections import Counter
def D(b): return (b-(b%3))//3
def Nf(a,b,q): return (a*a+a*b-b*b)%q
# I
res={}
for q in (3,9,27):
    for e in (0,1,3,9):
        fb=0;bad=0
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    for d in range(q):
                        k=e*(b-d);o=(b,(a+b+k)%q,d,(c+d-k)%q);u,v,w,z=o
                        bad+=((v-u-e*(u-w))%q,u,(z-w+e*(u-w))%q,w)!=(a,b,c,d)
                        bad+=((u+w)%q,(v+z)%q)!=((b+d)%q,(a+b+c+d)%q)
                        bad+=(Nf((u+w)%q,(v+z)%q,q)**2-Nf((a+c)%q,(b+d)%q,q)**2)%q!=0
                        fb+=k%q!=0
        res[(q,e)]=(fb,bad)
print("I feedback counts,failures",res)
# II
tot=bad=0
for q in (3,9,27,81):
    for e in range(q):
        t=(1+2*e)%q
        for p in range(q):
            for r in range(q):
                tot+=1;Md=(r,(p+t*r)%q)
                bad+=((Md[0]**2+t*Md[0]*Md[1]-Md[1]**2)+(p*p+t*p*r-r*r))%q!=0
print("II evaluations",tot,"sign identity failures",bad)
pers=[]
for e in range(9):
    t=(1+2*e)%9;x=(1,0);n=0
    while True:
        x=(x[1],(x[0]+t*x[1])%9);n+=1
        if x==(1,0): break
    pers.append(n)
print("II q9 seed (1,0) periods e=0..8",pers)
# III and IV: conjugated maps on W_2k
def digits(X,q): return ((X[0]%q,X[1]%q),(X[0]//q,X[1]//q))
def run_conj(q,e,t):
    Q=q*q;dev=0;bad=0;fix=0;img=set();coarse_succ={}
    for X0 in range(Q):
        for X1 in range(Q):
            C,F=digits((X0,X1),q)
            Hi=(((C[0]-e*F[0])%q,(C[1]-e*F[1])%q),F)        # H^-1
            Y=(Hi[0][0]+q*Hi[1][0],Hi[0][1]+q*Hi[1][1])
            Y=(Y[1]%Q,(Y[0]+t*Y[1])%Q)                      # M_t
            C2,F2=digits(Y,q);C2=((C2[0]+e*F2[0])%q,(C2[1]+e*F2[1])%q)
            out=(C2[0]+q*F2[0],C2[1]+q*F2[1]);img.add(out);fix+=out==(X0,X1)
            r=Hi[0];c=(r[0]+t*r[1])//q
            MC=(C[1],(C[0]+t*C[1])%q);MF=(F[1],(F[0]+t*F[1])%q)
            bad+= C2!=(MC[0],(MC[1]+e*c)%q) or (F2[0],F2[1])!=(MF[0],(MF[1]+c)%q)
            dev+= C2!=MC;coarse_succ.setdefault(C,set()).add(C2)
    multi=sum(1 for s in coarse_succ.values() if len(s)>1)
    return dict(states=Q*Q,bijective=len(img)==Q*Q,formula_fail=bad,deviations=dev,fixed=fix,fibres_with_multiple=multi)
for q in (3,9,27): print("III e=1 q",q,run_conj(q,1,1))
for q in (3,9,27): print("IV e=1 t=3 q",q,run_conj(q,1,3))
# V
for q in (3,9,27,81):
    Q=3*q;pre=Counter();dev=0;bad=0
    for a in range(Q):
        for b in range(Q):
            o=(b%q,(a+b-D(b))%q);pre[o]+=1;dev+=(a+b-D(b))%q!=(a+b)%q
            bad+=((o[1]-o[0]+D(b))%q)!=a%q
    print("V q",q,"inputs",Q*Q,"preimages per output",sorted(set(pre.values())),"deviations",dev,"recovery failures",bad)
for q in (3,9,27,81,243):
    Q=3*q;print("V fixed a=b=D(b) mod",q,sorted(set(b%q for b in range(Q) if (b-D(b))%q==0)))
# VI coarse transition graph connectivity
vt=et=0
for q in (3,9,27,81,243):
    par=list(range(q*q))
    def fd(x):
        while par[x]!=x: par[x]=par[par[x]];x=par[x]
        return x
    for a in range(q):
        for b in range(q):
            for j in range(3):
                t=(b*q+(a+b-b//3-j*q//3)%q);et+=1
                ra,rb=fd(a*q+b),fd(t)
                if ra!=rb: par[ra]=rb
    vt+=q*q;print("VI q",q,"components",len(set(fd(x) for x in range(q*q))))
print("VI vertices",vt,"edges",et)
# realizability of edges: each edge realized by a lift (b+q*jj)
ok=all(any(((b+q*l)-(D(b+q*l)))%q==(b-b//3-j*q//3)%q for l in range(3)) for q in (9,27) for b in range(q) for j in range(3))
print("VI edges realized by lifts (q=9,27)",ok)
T=lambda a,b:(b,a+b-D(b));x=(0,3);y=T(*x);print("VI witness N(0,3), N(T(0,3))",x[0]**2+x[0]*x[1]-x[1]**2,y,y[0]**2+y[0]*y[1]-y[1]**2)
# VII
ev=bad=0
for q in (3,9,27):
    Q=3*q
    for a in range(q):
        for c in range(q):
            for b in range(Q):
                for d in range(Q):
                    ev+=1;h=D(b-d);u,v,w,z=b,(a+b-h)%q,d,(c+d+h)%q
                    bad+=((v-u+D(u-w))%q,(z-w-D(u-w))%q)!=(a,c)
                    bad+=((u+w)%q,(v+z)%q)!=((b+d)%q,(a+b+c+d)%q)
print("VII evaluations",ev,"failures",bad)
for q in (9,27,81): print("VII relative fixed r=2D(r) mod",q,sorted(set(r%q for r in range(3*q) if (r-2*D(r))%q==0)))
# VIII
def Apow(S,n,q):
    for _ in range(n%(10**9)): S=(S[1],(S[0]+S[1])%q)
    return S
def Ainvpow(S,n,q):
    for _ in range(n): S=((S[1]-S[0])%q,S[0])
    return S
ev=bad=0
for q in (3,9,27):
    Q=3*q
    for a in range(q):
        for b in range(q):
            for p in range(q):
                for r in range(Q):
                    ev+=1;j=r%3;S2=Apow((a,b),1+2*j,q);t=2+3*(S2[0]%3);R2=(r%q,(p+r-t*D(r))%q)
                    # inverse: r known at full precision (retained), j from r
                    bad+= Ainvpow(S2,1+2*j,q)!=(a,b) or (R2[1]-r+t*D(r))%q!=p
                    bad+= (Nf(*S2,q)+Nf(a,b,q))%q!=0
print("VIII evaluations",ev,"failures",bad)
S=(1,0);print("VIII R->S witness r=0 vs 1:",Apow(S,1,10**6),Apow(S,3,10**6)[:2] if False else Apow(S,1+2*1,10**6))
for Sv in ((0,0),(0,1)):
    S2=Apow(Sv,1,10**6);t=2+3*(S2[0]%3);print("VIII S->R witness S",Sv,"t",t,"second relative output",0+3-t*D(3))
# IX holonomy flatness
def mpow(e,q):
    R=[[1,0],[0,1]];M=[[0,1],[1,1]]
    while e:
        if e&1: R=[[sum(R[i][k]*M[k][j] for k in range(2))%q for j in range(2)] for i in range(2)]
        M=[[sum(M[i][k]*M[k][j] for k in range(2))%q for j in range(2)] for i in range(2)];e>>=1
    return R
import itertools
cases=0;table={}
for k in range(1,6):
    q=3**k
    for s in range(0,k+1):
        flat=0
        for d in itertools.product(range(3),repeat=4):
            cases+=1;h=d[0]+d[1]-d[2]-d[3];e=8*3**s*h
            Hm=mpow(e%(8*3**(k-1)),q)
            flat+=Hm==[[1,0],[0,1]]
        table[(k,s)]=flat
print("IX cases",cases,"flat counts",table)
