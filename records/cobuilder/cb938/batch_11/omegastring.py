"""CB-938 batch 11: ΩSTRING (living paper, V, VI-VII, VIII, X) and PenTOME method pilot checks (from the statements)."""
from math import sin, cos, pi, tan, gcd, comb
from fractions import Fraction as Fr
from itertools import product
import cmath, random
Ns=(8,24,72,216,648)
# VI-VII
for N in Ns:
    E=sum(sin(pi*m/N) for m in range(1,N)); cot=1/tan(pi/(2*N)); asym=2*N/pi-pi/(6*N)-pi**3/(360*N**3)
    print('VI N',N,'E_N',E,'cot',cot,'asym diff',E-asym,'c_N',6*N/pi*(2*N/pi-E))
# V duality
print('V pairs', sum(N*N for N in Ns))
ok=True
for N in (8,24):
    for n in range(N):
        for w in range(3*N):
            ok&= abs(cmath.exp(2j*pi*(3*n)*w/(3*N))-cmath.exp(2j*pi*n*(w%N)/N))<1e-9
lam=lambda j,N:4*sin(pi*j/N)**2
ok2=all(abs((lam(n,N)/4+4*lam(w,N))-(lam(w,N)/(1/4)+(1/4)*lam(n,N)))<1e-12 for N in (8,24) for n in range(N) for w in range(N))
print('V pairing preserved under n->3n, w->w mod N', ok, '| E_R(n,w)=E_(1/R)(w,n) at R=2', ok2)
# VIII cycle surgery
def joins(N):
    # two disjoint copies of C_N: vertices 0..2N-1, successor P
    P=[(i+1)%N for i in range(N)]+[N+(i+1)%N for i in range(N)]; okc=0; tot=0
    for u in range(N):
        for v in range(N,2*N):
            tot+=1; Q=P[:]; Q[u],Q[v]=P[v],P[u]
            x=u; L=0
            while True:
                x=Q[x]; L+=1
                if x==u: break
            R=Q[:]; R[u],R[v]=Q[v],Q[u]
            okc+= L==2*N and R==P
    return tot,okc
print('VIII joins', [joins(N) for N in (8,24,72)])
def three_sheet(N):
    succ={(s,j):(s,(j+1)%N) for s in range(3) for j in range(N)}
    b=0; tgt=[succ[(s,b)] for s in range(3)]
    for s in range(3): succ[(s,b)]=tgt[(s+1)%3]
    x=(0,0); L=0
    while True:
        x=succ[x]; L+=1
        if x==(0,0): break
    return L
print('VIII three-sheet cyclic splice cycle length', [three_sheet(N)==3*N for N in Ns])
rng=random.Random(3); okE=0
for _ in range(1000):
    xu,xv,xpu,xpv,k=[rng.uniform(-2,2) for _ in range(5)]
    old=k/2*((xu-xpu)**2+(xv-xpv)**2); new=k/2*((xu-xpv)**2+(xv-xpu)**2)
    okE+= abs((new-old)-k*(xu-xv)*(xpu-xpv))<1e-12
print('VIII edge energy change formula (energy kappa/2 sum of squares)', okE, 'of 1000; example u=0,v=1,Pu=0,Pv=1 ->', 1*(0-1)*(0-1))
# X TT projector
def mat(a): return [[Fr(x) for x in r] for r in a]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
tr=lambda A:sum(A[i][i] for i in range(3))
basis=[]
for i in range(3):
    for j in range(i,3):
        H=[[0]*3 for _ in range(3)]; H[i][j]=H[j][i]=1; basis.append(mat(H))
mom=[p for p in product(range(-4,5),repeat=3) if any(p)]; ok=0; idem=0; rk=0
for p in mom:
    s=sum(x*x for x in p); Pm=[[Fr(int(i==j))-Fr(p[i]*p[j],s) for j in range(3)] for i in range(3)]
    Q=lambda H:[[a-b for a,b in zip(r1,r2)] for r1,r2 in zip(mm(mm(Pm,H),Pm),[[x*tr(mm(Pm,H))/2 for x in r] for r in Pm])]
    good=True
    for H in basis:
        q=Q(H); good&= tr(q)==0 and all(sum(p[i]*q[i][j] for i in range(3))==0 for j in range(3)); idem+= Q(q)==q
    ok+=good
print('X momenta',len(mom),'tensor inputs',6*len(mom),'trace-free and transverse',ok,'idempotent on basis',idem)
p=(0,0,1); s=1; Pm=[[Fr(int(i==j))-Fr(p[i]*p[j],s) for j in range(3)] for i in range(3)]
imgs=set()
for H in basis:
    q=[[a-b for a,b in zip(r1,r2)] for r1,r2 in zip(mm(mm(Pm,H),Pm),[[x*tr(mm(Pm,H))/2 for x in r] for r in Pm])]
    imgs.add(tuple(x for r in q for x in r))
print('X image vectors along p=(0,0,1)', sorted(imgs))
# living paper: II-III kernel, IV form and truncated oscillator, IX gap multiplicity
for N in (8,24):
    print('III kernel dim N',N, sum(1 for pp in range(N) for q in range(N) if (q-pp)%N==0 or (q+pp)%N==0), '2N-2', 2*N-2)
bad=0; cnt=0
for m in (3,9,27):
    for x in product(range(m),repeat=2):
        for y in product(range(m),repeat=2):
            cnt+=1; d=(x[0]*y[1]-x[1]*y[0]); Ax=(x[1],(x[0]+x[1])); Ay=(y[1],(y[0]+y[1]))
            bad+= (Ax[0]*Ay[1]-Ax[1]*Ay[0]+d)%m!=0
print('IV det reverses under A: pairs', cnt, 'failures', bad)
for d in (3,9,27,81):
    a=[[cmath.sqrt(j) if i==j-1 else 0 for j in range(d)] for i in range(d)]
    ad=[[a[j][i].conjugate() for j in range(d)] for i in range(d)]
    C=[[sum(a[i][k]*ad[k][j]-ad[i][k]*a[k][j] for k in range(d)) for j in range(d)] for i in range(d)]
    want=[[ (1 if i==j else 0)-(d if i==j==d-1 else 0) for j in range(d)] for i in range(d)]
    print('IV truncated [a,a+] d',d,'max err',max(abs(C[i][j]-want[i][j]) for i in range(d) for j in range(d)))
for dd in (1,2,3):
    N=8; ev=sorted(sum(4*sin(pi*k/N)**2 for k in kk) for kk in product(range(N),repeat=dd))
    g=ev[1]; print('IX d',dd,'gap multiplicity', sum(1 for e in ev if abs(e-g)<1e-12), '2d', 2*dd, '| Euler char', sum((-1)**j*comb(dd,j) for j in range(dd+1)))
# PenTOME method pilot: ax=b mod 3^k, gcd theorem vs scan
rng=random.Random(42); agree=0; iters=0
for k in range(2,10):
    m=3**k
    for _ in range(40):
        a=rng.randrange(m); b=rng.randrange(m); g=gcd(a,m)
        thm= m if (a==0 and b==0) else (0 if b%g else g)
        sc=sum(1 for x in range(m) if (a*x-b)%m==0); iters+=m; agree+= thm==sc
print('pilot agreement', agree, 'of 320, scan iterations', iters)
