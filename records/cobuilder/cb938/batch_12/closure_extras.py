# ΩCLOSURE IX, XI, XII, XIII, XIV, XV: statements not covered by CB-935
from fractions import Fraction as Fr
import itertools, random, math
# IX: mod 9 signed-axis column matrices
S=[tuple((s if i==j else 0) for i in range(3)) for j in range(3) for s in (1,-1)]
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
q=9;cand=0;surv=0
for cols in itertools.product(S,repeat=3):
    M=[[cols[j][i] for j in range(3)] for i in range(3)]
    if det3(M)%3==0: continue
    cand+=1
    ok=all(tuple(sum(M[i][j]*e[j] for j in range(3))%q for i in range(3)) in {tuple(v%q for v in s) for s in S} for e in S)
    surv+=ok
print("IX mod 9 axis-column invertible candidates",cand,"edge-preserving",surv)
# Z[phi]/m arithmetic: (x,y)=x+y*phi
def mul(a,b,m): return ((a[0]*b[0]+a[1]*b[1])%m,(a[0]*b[1]+a[1]*b[0]+a[1]*b[1])%m)
def conj(a,m): return ((a[0]+a[1])%m,(-a[1])%m)
def Nm(a,m): return (a[0]*a[0]+a[0]*a[1]-a[1]*a[1])%m
def add(*v):
    m=v[-1];return (sum(x[0] for x in v[:-1])%m,sum(x[1] for x in v[:-1])%m)
for m in (3,9,27):
    inv2=pow(2,-1,m);els=[(x,y) for x in range(m) for y in range(m)]
    W=[w for w in els if Nm(w,m)==1];Cs=[c for c in els if (2*c[0]+c[1]-6*Nm(c,m))%m==0]
    fail=0
    for c in Cs:
        s=((1-4*c[0])%m,(-4*c[1])%m)
        for w in W:
            a=(((s[0]+w[0])*inv2)%m,((s[1]+w[1])*inv2)%m);b=(((s[0]-w[0])*inv2)%m,((s[1]-w[1])*inv2)%m)
            e1=(Nm(a,m)+Nm(b,m)+4*Nm(c,m)-1)%m
            ab=mul(a,conj(b,m),m);e2=(ab[0]*2+ab[1]+4*Nm(c,m))%m  # x+xbar has phi-free value 2x+y
            apb=add(a,b,m);t=mul(apb,conj(c,m),m);e3=(2*t[0]+t[1]+2*Nm(c,m))%m
            # check also phi components vanish: z+zbar=(2x+y)+0*phi
            fail+= e1!=0 or e2!=0 or e3!=0 or (a[0]+b[0]+4*c[0])%m!=1 or (a[1]+b[1]+4*c[1])%m!=0
    print("XI m",m,"reduced (c,w)",len(Cs)*len(W),"=",len(Cs),"x",len(W),"failures",fail,"formula 12*9^(k-1)",12*9**(round(math.log(m,3))-1))
# XI characteristic polynomial identity, rational coin
vel=[(i,s) for i in range(3) for s in (1,-1)]
def coin(a,b,c): return [[a if u==v else (b if u[0]==v[0] else c) for v in vel] for u in vel]
def det(M):
    M=[r[:] for r in M];n=len(M);d=Fr(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i];d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i];M[r]=[M[r][j]-f*M[i][j] for j in range(n)]
    return d
random.seed(42);ok=True
for _ in range(20):
    a,b,c,l=[Fr(random.randint(-9,9),random.randint(1,5)) for _ in range(4)]
    C=coin(a,b,c);u,v,w=a+b+4*c,a+b-2*c,a-b
    ok&=det([[ (l if i==j else 0)-C[i][j] for j in range(6)] for i in range(6)])==(l-u)*(l-v)**2*(l-w)**3
print("XI charpoly identity on 20 random rational cases",ok)
# XII example coins: check orthogonality C^T C = I and spectrum
for name,(a,b,c) in {"record (2/3,-1/3,1/3)":(Fr(2,3),Fr(-1,3),Fr(1,3)),"solved from u=1,v=-1,w=1":(Fr(1,3),Fr(-2,3),Fr(1,3))}.items():
    C=coin(a,b,c);CtC=[[sum(C[k][i]*C[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
    orth=all(CtC[i][j]==(1 if i==j else 0) for i in range(6) for j in range(6))
    print("XII",name,"orthogonal",orth,"u,v,w =",a+b+4*c,a+b-2*c,a-b,"row sum",sum(C[0]))
# XII projected first-order generator for v=-1,w=1: on span(uniform, odd triplet)
s3=math.sqrt(3)
for _ in range(3):
    p=[random.uniform(-1,1) for _ in range(3)];P=math.sqrt(sum(x*x for x in p))
    basis=[[1/math.sqrt(6)]*6]+[[(1/math.sqrt(2))*(s if i==j else 0) for (i,s) in vel] for j in range(3)]
    D=[p[i]*s for (i,s) in vel]
    G=[[sum(basis[x][k]*D[k]*basis[y][k] for k in range(6)) for y in range(4)] for x in range(4)]
    # eigenvalues of 4x4 symmetric block [[0,g^T],[g,0]]: +-|g|,0,0
    g=math.sqrt(sum(G[0][y]**2 for y in range(1,4)));blk=max(abs(G[x][y]) for x in range(1,4) for y in range(1,4))
    print("XII projected generator nonzero eigen |g| =",g,"|p|/sqrt3 =",P/s3,"vector-vector block max",blk)
# XIII / XIV / XV random field tests on periodic cubic lattice over Z/q (scalar subring, h=1)
def lattice(q):
    idx=lambda x,y,z:((x%q)*q+(y%q))*q+(z%q)
    sh=[[0]*(q**3) for _ in range(3)]
    for x in range(q):
        for y in range(q):
            for z in range(q):
                i=idx(x,y,z);sh[0][i]=idx(x+1,y,z);sh[1][i]=idx(x,y+1,z);sh[2][i]=idx(x,y,z+1)
    ish=[[0]*(q**3) for _ in range(3)]
    for d in range(3):
        for i,j in enumerate(sh[d]): ish[d][j]=i
    return sh,ish
def T(f,s): # (T f)(i)=f(s(i))
    return [f[s[i]] for i in range(len(f))]
def run(q,mode):
    sh,ish=lattice(q);n=q**3;inv2=pow(2,-1,q);rng=random.Random(42);fails=0;checks=0
    if mode=="centered": D=[lambda f,d=d:[(a-b)*inv2%q for a,b in zip(T(f,sh[d]),T(f,ish[d]))] for d in range(3)];Dadj=D
    else:
        D=[lambda f,d=d:[(a-b)%q for a,b in zip(T(f,sh[d]),f)] for d in range(3)]       # forward delta
        Dadj=[lambda f,d=d:[(a-b)%q for a,b in zip(f,T(f,ish[d]))] for d in range(3)]   # backward nabla
    def curl(V,Dl):
        return [[(a-b)%q for a,b in zip(Dl[(i+1)%3](V[(i+2)%3]),Dl[(i+2)%3](V[(i+1)%3]))] for i in range(3)]
    def div(V,Dl): return [sum(t)%q for t in zip(*[Dl[i](V[i]) for i in range(3)])]
    dot=lambda U,V:sum(a*b for i in range(3) for a,b in zip(U[i],V[i]))%q
    sub=lambda U,V:[[(a-b)%q for a,b in zip(U[i],V[i])] for i in range(3)]
    addv=lambda U,V:[[(a+b)%q for a,b in zip(U[i],V[i])] for i in range(3)]
    for _ in range(10):
        E=[[rng.randrange(q) for _ in range(n)] for _ in range(3)];B=[[rng.randrange(q) for _ in range(n)] for _ in range(3)]
        if mode=="centered":
            K=lambda V:curl(V,D);Ks=K
            B2=sub(B,K(E));E2=addv(E,Ks(B2))
            E0=sub(E2,Ks(B2));B0=addv(B2,K(E0))
            Q=lambda E,B:(dot(E,E)+dot(B,B)-dot(E,K(B)))%q
            res=[(E0,B0)==(E,B),div(E2,D)==div(E,D),div(B2,D)==div(B,D),Q(E2,B2)==Q(E,B)]
        else:
            C=lambda V:curl(V,D);Cs=lambda V:curl(V,Dadj)
            B2=sub(B,C(E));E2=addv(E,Cs(B2))
            E0=sub(E2,Cs(B2));B0=addv(B2,C(E0))
            Q=lambda E,B:(dot(E,E)+dot(B,B)-dot(C(E),B))%q
            res=[(E0,B0)==(E,B),div(E2,Dadj)==div(E,Dadj),div(B2,D)==div(B,D),Q(E2,B2)==Q(E,B)]
            if mode=="source":
                # source kick: E'=E-J, rho'=rho-DJ with D backward divergence; Gauss defect preserved; inconsistent zero-sum change detected
                J=[[rng.randrange(q) for _ in range(n)] for _ in range(3)];rho=div(E,Dadj)
                E3=sub(E,J);rho3=[(r-d)%q for r,d in zip(rho,div(J,Dadj))]
                ok=div(E3,Dadj)==rho3
                bad=rho3[:];bad[0]=(bad[0]+1)%q;bad[1]=(bad[1]-1)%q
                res=[ok, div(E3,Dadj)!=bad]
        checks+=len(res);fails+=res.count(False)
    return checks,fails
for mode in ("centered","staggered","source"):
    print(mode,[(q,)+run(q,mode) for q in (3,9,27)])
# stability thresholds of the real analogues
print("XIII h_max = 2/max s =",2/math.sqrt(3),"; XIV h_max = 2/max|z| =",2/math.sqrt(12),"= 1/sqrt3",1/math.sqrt(3))
