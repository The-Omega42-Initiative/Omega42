from fractions import Fraction as Fr
import itertools, math, random
# II: Chebyshev-type P_n
def P(n,x,c=1):
    a,b=2,x
    if n==0: return a
    for _ in range(n-1): a,b=b,x*b-c*a
    return b
def coeffs(n,c=1):  # polynomial coefficients list low->high
    a=[2];b=[0,1]
    for _ in range(n-1):
        nb=[0]+b; nb=[ (nb[i] if i<len(nb) else 0) - c*(a[i] if i<len(a) else 0) for i in range(max(len(nb),len(a)))]
        a,b=b,nb
    return b
for c in (1,2,3): print("II c",c,"linear coefficient of P19",coeffs(19,c)[1])
cf=coeffs(19);print("II P19 odd, monic:",all(cf[i]==0 for i in range(0,20,2)),cf[19]==1)
hits=[x for x in range(-50,51) if P(19,x)==1876572071974094803391179];print("II x with P19(x)=1876572071974094803391179:",hits)
# Laurent identity check exactly with rational z
ok=all(P(n,Fr(z)+1/Fr(z))==Fr(z)**n+Fr(z)**-n for n in (3,5,7,9,11,19) for z in (2,3,Fr(5,7)))
print("II Laurent identity n=3..19",ok)
# factorization numeric check at random reals
random.seed(3);mx=0
for _ in range(20):
    x,y=random.uniform(-2,2),random.uniform(-2,2)
    lhs=P(19,x)-P(19,y);rhs=(x-y)
    for j in range(1,10):
        cj=2*math.cos(2*math.pi*j/19);rhs*=x*x+y*y-cj*x*y+cj*cj-4
    mx=max(mx,abs(lhs-rhs)/max(1,abs(lhs)))
print("II factorization max rel error",mx)
# III: K_{m,n} spanning trees with deletions, Kirchhoff (exact)
def trees(V,E):
    n=len(V);idx={v:i for i,v in enumerate(V)};L=[[Fr(0)]*n for _ in range(n)]
    for a,b in E: i,j=idx[a],idx[b];L[i][i]+=1;L[j][j]+=1;L[i][j]-=1;L[j][i]-=1
    M=[r[1:] for r in L[1:]];d=Fr(1);n-=1
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return 0
        if p!=i: M[i],M[p]=M[p],M[i];d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i];M[r]=[M[r][k]-f*M[i][k] for k in range(n)]
    return int(d)
def uf_count(V,E):
    k=len(V)-1;cnt=0;tot=0
    for sub in itertools.combinations(E,k):
        tot+=1;par={v:v for v in V}
        def fd(x):
            while par[x]!=x: par[x]=par[par[x]];x=par[x]
            return x
        okk=True
        for a,b in sub:
            ra,rb=fd(a),fd(b)
            if ra==rb: okk=False;break
            par[ra]=rb
        cnt+=okk
    return cnt,tot
mism=0;cases=0;subsets=0
for m in range(2,5):
    for n in range(2,5):
        V=[("L",i) for i in range(m)]+[("R",j) for j in range(n)];E=[(("L",i),("R",j)) for i in range(m) for j in range(n)]
        T=m**(n-1)*n**(m-1);D=m*n;r=m+n-1
        pats={"none":[],"single":[E[0]],"shared_left":[(("L",0),("R",0)),(("L",0),("R",1))],"shared_right":[(("L",0),("R",0)),(("L",1),("R",0))],"disjoint":[(("L",0),("R",0)),(("L",1),("R",1))]}
        form={"none":T,"single":Fr(T)*(1-Fr(r,D)),"shared_left":Fr(T)*((D-r)**2-(m-1)**2)/D**2,"shared_right":Fr(T)*((D-r)**2-(n-1)**2)/D**2,"disjoint":Fr(T)*((D-r)**2-1)/D**2}
        for k,dl in pats.items():
            E2=[e for e in E if e not in dl];c,t=uf_count(V,E2);subsets+=t;cases+=1
            mism+= c!=form[k] or c!=trees(V,E2)
            if (m,n)==(3,4): print("III K34",k,c)
print("III cases",cases,"candidate subsets",subsets,"mismatches",mism)
# IV: companion matrix
c0,c1,c2,c3=370639957,-427761277677,354973292077,198130309625
A=[[0,1,0,0],[0,0,1,0],[0,0,0,1],[c0,c1,c2,c3]];v=[0,1,2,3]
mv=lambda M,x:[sum(M[i][j]*x[j] for j in range(4)) for i in range(4)]
K=[v];
for _ in range(3): K.append(mv(A,K[-1]))
def idet(M):
    M=[[Fr(x) for x in r] for r in M];n=4;d=Fr(1)
    for i in range(n):
        p=next(r for r in range(i,n) if M[r][i]!=0)
        if p!=i: M[i],M[p]=M[p],M[i];d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i];M[r]=[M[r][k]-f*M[i][k] for k in range(n)]
    return d
print("IV Krylov determinant",idet([list(col) for col in zip(*K)]))
# charpoly x^4 - c3 x^3 - c2 x^2 - c1 x - c0 ; differences from (x-1)^4
diffs=[-c3+4,-c2-6,-c1+4,-c0-1];g=0
for d in diffs: g=math.gcd(g,d)
isprime=all(g%p for p in range(2,int(g**.5)+1))
print("IV gcd",g,"prime",isprime,"mod 7",g%7)
print("IV charpoly mod 11 (x^4..x^0)",[1,(-c3)%11,(-c2)%11,(-c1)%11,(-c0)%11])
def mpow_vec(e,mod):
    R=[[int(i==j) for j in range(4)] for i in range(4)];B=[[x%mod for x in r] for r in A]
    mm=lambda X,Y:[[sum(X[i][k]*Y[k][j] for k in range(4))%mod for j in range(4)] for i in range(4)]
    while e:
        if e&1: R=mm(R,B)
        B=mm(B,B);e>>=1
    return [(x-y)%mod for x,y in zip(mv(R,v),v)]
print("IV residuals mod 121 at 11^j",[mpow_vec(11**j,121) for j in range(1,5)])
p=9811;print("IV residuals mod 9811^2",[mpow_vec(p**j,p*p) for j in range(1,5)])
AmI=[[A[i][j]-(i==j) for j in range(4)] for i in range(4)];print("IV (A-I)^2 v mod 11",[x%11 for x in mv(AmI,mv(AmI,v))])
print("IV a_-1",Fr(3-c1*0-c2*1-c3*2,c0))
print("IV recurrence steps sum 11^k k=1..4",sum(11**k for k in range(1,5)))
