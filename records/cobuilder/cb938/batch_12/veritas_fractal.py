# ΩVERITAS smoke test (item 3) and fractal-holographic backlog items (item 4)
q=9
def T(x): return (x[1],(x[0]+x[1])%q)
def Tn(x,n):
    for _ in range(n): x=T(x)
    return x
def N(x): return (x[0]**2+x[0]*x[1]-x[1]**2)%q
def per(x):
    y=T(x);n=1
    while y!=x: y=T(y);n+=1
    return n
neg=lambda x:((-x[0])%q,(-x[1])%q)
prim=lambda x: x[0]%3 or x[1]%3
W=[(a,b) for a in range(q) for b in range(q)]
inv=lambda y:((y[1]-y[0])%q,y[0])
P=[lambda x:Tn(x,24)==x, lambda x:per(x)==24, lambda x:Tn(x,12)==neg(x), lambda x:Tn(x,12)==x,
   lambda x:N(T(x))==(-N(x))%q, lambda x:N(T(x))==N(x), lambda x:N(T(x))**2%q==N(x)**2%q,
   lambda x:(not prim(x)) or per(x)==24, lambda x:(x==(0,0) or prim(x)) or per(x)==8,
   lambda x:inv(T(x))==x, lambda x:x==(0,0) or prim(x), lambda x:T(x)==x]
counts=[];truth=[]
for p in P:
    c=0;ok=True
    for x in W:
        c+=1
        if not p(x): ok=False;break
    counts.append(c);truth.append(ok)
print("VERITAS truth",truth); print("VERITAS evaluations",counts,"sum",sum(counts),"reduction %.2f%%"%(100*(1-sum(counts)/972)))
from collections import Counter; print("VERITAS period census",Counter(per(x) for x in W))
# fractal VII: fixed count 3^nullity(I+L) over F3
def nullity3(M):
    M=[r[:] for r in M];n=len(M);r=0
    for c in range(n):
        p=next((i for i in range(r,n) if M[i][c]%3),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r];iv=1 if M[r][c]%3==1 else 2
        M[r]=[(v*iv)%3 for v in M[r]]
        for i in range(n):
            if i!=r and M[i][c]%3: f=M[i][c];M[i]=[(M[i][j]-f*M[r][j])%3 for j in range(n)]
        r+=1
    return n-r
graphs={"pair":(2,[(0,1)]),"path3":(3,[(0,1),(1,2)]),"triangle":(3,[(0,1),(1,2),(0,2)]),"path4":(4,[(0,1),(1,2),(2,3)]),"ring4":(4,[(0,1),(1,2),(2,3),(3,0)]),"K4":(4,[(i,j) for i in range(4) for j in range(i+1,4)])}
def IL(n,E):
    M=[[0]*n for _ in range(n)]
    for i in range(n): M[i][i]=1
    for a,b in E: M[a][a]+=1;M[b][b]+=1;M[a][b]-=1;M[b][a]-=1
    return M
print("FRACTAL VII 3^nullity",{g:3**nullity3(IL(*graphs[g])) for g in graphs})
# brute-force fixed points of the graph map at q=3 and 9 for small graphs: H_i=a_i+f_i=0, b_i=2a_i
for qq in (3,9):
    res={}
    for g,(n,E) in graphs.items():
        import itertools
        cnt=0
        for a in itertools.product(range(qq),repeat=n):
            f=[sum((a[i]-a[j])**3 for j in range(n) if (i,j) in E or (j,i) in E) for i in range(n)]
            b=[(2*a[i])%qq for i in range(n)]
            # fixed of F(a,b)=(b+f(a), a+b+f(a))
            if all((b[i]+f[i]-a[i])%qq==0 and (a[i]+b[i]+f[i]-b[i])%qq==0 for i in range(n)): cnt+=1
        res[g]=cnt
    print("FRACTAL VII brute fixed points q",qq,res)
# fractal V: reciprocal cubic interaction inverse, q=3,9,27
tot=bad=0
for qq in (3,9,27):
    for a in range(qq):
        for b in range(qq):
            for c in range(qq):
                for d in range(qq):
                    f=(a-c)**3;p=(b+f)%qq;r=(d-f)%qq
                    x1,x2,y1,y2=p,(a+p)%qq,r,(c+r)%qq
                    a2=(x2-x1)%qq;c2=(y2-y1)%qq;f2=(a2-c2)**3
                    tot+=1;bad+=(a2,(x1-f2)%qq,c2,(y1+f2)%qq)!=(a,b,c,d)
                    S=((a+c)%qq,(b+d)%qq);S2=((x1+y1)%qq,(x2+y2)%qq)
                    bad+=S2!=(S[1],(S[0]+S[1])%qq)
print("FRACTAL V inverse/sum checks",tot,"failures",bad)
# fractal VI: roots of u(1+2u^2) mod 3 and unique lifts
for qq in (3,9,27,81,243):
    print("FRACTAL VI q",qq,"fixed u",sorted(u for u in range(qq) if (u*(1+2*u*u))%qq==0))
# fractal VIII: complete bipartite moment formula (random integers)
import random;random.seed(1);ok=True
for _ in range(200):
    C=[random.randint(-9,9) for _ in range(random.randint(1,4))];D=[random.randint(-9,9) for _ in range(random.randint(1,4))]
    M=lambda X,k:sum(x**k for x in X)
    lhs=sum((x-y)**3 for x in C for y in D)
    rhs=len(D)*M(C,3)-len(C)*M(D,3)-3*M(C,2)*M(D,1)+3*M(C,1)*M(D,2)
    c=random.randint(-5,5);J=M(D,3)-3*c*M(D,2)+3*c*c*M(D,1)-len(D)*c**3
    ok&= lhs==rhs and J==sum((y-c)**3 for y in D)
print("FRACTAL VIII moment formulas hold on 200 random cases",ok)
# fractal IX: complete bipartite K_{2,3}, synchronized quotient vs full map
for qq in (3,9,27):
    bad=0;n=0
    for aC in range(qq):
        for bC in range(qq):
            for aD in range(qq):
                for bD in range(qq):
                    n+=1
                    a=[aC,aC,aD,aD,aD];b=[bC,bC,bD,bD,bD];E=[(i,j) for i in (0,1) for j in (2,3,4)]
                    f=[sum((a[i]-a[j])**3 for j in range(5) if (i,j) in E or (j,i) in E) for i in range(5)]
                    a2=[(b[i]+f[i])%qq for i in range(5)];b2=[(a[i]+b[i]+f[i])%qq for i in range(5)]
                    fC=3*(aC-aD)**3;fD=2*(aD-aC)**3
                    red=((bC+fC)%qq,(aC+bC+fC)%qq,(bD+fD)%qq,(aD+bD+fD)%qq)
                    bad+= (a2[0],b2[0],a2[2],b2[2])!=red or len(set(a2[:2]))>1 or len(set(a2[2:]))>1 or len(set(b2[:2]))>1 or len(set(b2[2:]))>1
    print("FRACTAL IX q",qq,"n",n,"bad",bad)
