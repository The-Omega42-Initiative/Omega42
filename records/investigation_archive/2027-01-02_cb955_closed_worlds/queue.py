"""Second program for 22 papers that had no Co-Builder verification (Claude, CB-955). Each line: paper, claim, result.
Written from the papers' statements; the JavaScript printed in the papers was not used. Needs numpy."""
import math, random, itertools as I, numpy as np
from collections import Counter, defaultdict
from fractions import Fraction as Fr
res=[]
def claim(p,text,ok): res.append((p,text,bool(ok))); print('%-5s %s %s'%(p,'ok  ' if ok else 'FAIL',text),flush=True)
def orbit(s,m):
    o=[s]; x=(s[1],sum(s)%m)
    while x!=s: o.append(x); x=(x[1],sum(x)%m)
    return o
A=lambda s,m:(s[1],(s[0]+s[1])%m); B=lambda s,m:((s[1]-s[0])%m,s[0])
rng=random.Random(955); nr=np.random.default_rng(955)
# P0001
v=np.linspace(-12,12,20001); g=np.exp(-v*v/2)/math.sqrt(2*math.pi); dv=v[1]-v[0]
claim('P0001','rho_k(t) = exp(-k^2 t^2/2)',all(abs((g*np.cos(k*v*t)).sum()*dv-math.exp(-k*k*t*t/2))<1e-10 for k in (.5,1) for t in (0,1,3)))
H=[np.ones_like(v),v]
for j in range(1,12): H.append(v*H[-1]-j*H[-2])
mu=1.7; c=[abs((g*H[j]*np.exp(-1j*math.sqrt(mu)*v)).sum()*dv)**2/math.factorial(j) for j in range(12)]
claim('P0001','squared Hermite coefficients are Poisson with mean k^2 t^2',all(abs(c[j]-math.exp(-mu)*mu**j/math.factorial(j))<1e-9 for j in range(12)))
claim('P0001','recurrence times 33.510322, 67.020643, 134.041287',[round(2*math.pi/(.5*12/N),6) for N in (32,64,128)]==[33.510322,67.020643,134.041287])
# P0002
claim('P0002','mean of Omega^4 = 2435/2048',1+6*Fr(1,16)*Fr(1,2)+Fr(1,256)*Fr(3,8)==Fr(2435,2048))
x=np.arange(4096)*2*math.pi/4096; n=32; om=1+np.sin(n*x)/4; do=n*np.cos(n*x)/4; vol=(2*math.pi)**4
S=lambda L:-(6/(16*math.pi))*vol*(do**2).mean()+L/(8*math.pi)*vol*(om**4).mean()
claim('P0002','action pi^3(-3n^2/16+2435L/1024); -5953.2051226175645 at n=32',abs(S(0)+5953.2051226175645)<1e-8 and abs(S(.7)-math.pi**3*(-3*n*n/16+2435*.7/1024))<1e-8)
th=np.linspace(0,90,90001)*math.pi/180; f=np.minimum(-np.cos(2*th),-np.cos(4*th)); pos=th[f>1e-9]*180/math.pi
claim('P0002','both coefficients positive for 45 < angle < 67.5; maximin 1/2 at 60',abs(pos[0]-45)<.01 and abs(pos[-1]-67.5)<.01 and abs(f.max()-.5)<1e-8 and abs(th[f.argmax()]*180/math.pi-60)<.01)
claim('P0002','R^2 crossover 0.57582358245',abs(math.sqrt(3/(8*math.pi*36*.01))-.57582358245)<1e-10)
# P0006, P0007
m=9; W=[(a,b) for a in range(m) for b in range(m)]; w=np.exp(-2j*math.pi/m); F=np.array([[w**((p*a+q*b)%m) for a,b in W] for p,q in W])/m
claim('P0006','Fourier transform unitary; a single point spreads evenly',np.abs(F.conj().T@F-np.eye(81)).max()<1e-12 and np.allclose(abs(F),1/9))
U=np.zeros((81,81)); 
for i,s in enumerate(W): U[W.index(A(s,m)),i]=1
At=lambda s:(s[1],(s[0]+s[1])%m)
claim('P0006','F(U f)(xi) = F f(A^T xi)',np.abs(F@U-F[[W.index(At(s)) for s in W]]).max()<1e-12)
sig=lambda K:len({tuple(tuple(np.round([F[W.index(k)][i].real,F[W.index(k)][i].imag],6)) for k in K) for i in range(81)})
claim('P0006','signatures 1, 9, 81 for the zero, one and two fundamental frequencies',[sig([(0,0)]),sig([(1,0)]),sig([(1,0),(0,1)])]==[1,9,81])
ok=True; cum=None
for k in (1,2,3,4):
    q=3**k; seen=set(); s=(1,0); n=0; cc=[]
    line=lambda s:{(c*s[0]%q,c*s[1]%q) for c in range(q)}
    first=line(s)
    while True:
        seen|=line(s); cc.append(len(seen)); n+=1; s=A(s,q)
        if line(s)==first: break
    ok&=n==4*3**(k-1) and len(seen)==q*q
    if k==2: cum=cc
claim('P0006','4, 12, 36, 108 lines cover every frequency; ranks at depth 2',ok and cum==[9,17,25,33,39,45,51,57,63,69,75,81])
orb=[]; left=set(W)-{(0,0)}
while left: o=orbit(min(left),9); orb.append(o); left-=set(o)
claim('P0007','nonzero orbits 8+24+24+24; projection is nine to one and commutes with A',sorted(map(len,orb))==[8,24,24,24] and all(tuple(c%9 for c in A((a,b),27))==A((a%9,b%9),9) for a in range(27) for b in range(27)))
def lap(wt): 
    D=np.zeros((81,81))
    for d,z in wt.items():
        for i,s in enumerate(W): D[i,W.index(((s[0]+d[0])%9,(s[1]+d[1])%9))]+=z; D[i,i]-=z
    return D
rows=[]
for d in W[1:]: L=lap({d:1}); rows.append((L@U-U@L).ravel())
claim('P0007','commuting stencils form a space of dimension four',80-np.linalg.matrix_rank(np.array(rows))==4)
# P0036
Fb=[0,1]; 
while len(Fb)<90: Fb.append(Fb[-1]+Fb[-2])
pts=np.array([0],dtype=np.int64); K=1<<31; nk={}; cnt=True; p=(1,0)
for n in range(1,30):
    pts=np.unique(np.concatenate([pts,pts+p[0]*K+p[1]])); cnt&=len(pts)==Fb[n+3]-1; p=(p[1],p[0]+p[1])
    a,b=pts//K,pts%K
    for k in range(1,8):
        if k not in nk and len(np.unique((a%3**k)*3**k+b%3**k))<len(pts): nk[k]=n
claim('P0036','F(n+3)-1 endpoints for n = 1..29',cnt)
claim('P0036','first collisions 4, 7, 11, 17, 21, 25, 29 for depths 1 to 7',[nk.get(k) for k in range(1,8)]==[4,7,11,17,21,25,29])
wd=[int(z) for z in '-1,1,-1,1,0,1,0,1,-1,1,-1,1,0,1,-1,0,-1,1,-1,1,-1,0,-1,1,-1,1,-1,1,0,1,-1,1,0,1,-1,0,-1,1,1,1,1,1,1'.split(',')]
p=(1,0); d=[0,0]
for z in wd: d=[d[0]+z*p[0],d[1]+z*p[1]]; p=(p[1],p[0]+p[1])
claim('P0036','the depth-10 witness of length 43 equals 3^10 phi^21',len(wd)==43 and d==[3**10*Fb[20],3**10*Fb[21]])
# P0040, P0041
D=list(I.product(range(3),repeat=2)); ad=lambda u,v:tuple((x+y)%3 for x,y in zip(u,v)); Z=(0,0)
claim('P0040','transfer and copy are one-to-one, look alike to the receiver; erasure is nine to one',len({(v2,u2) for u2 in D for v2 in D})==81 and len({(u2,ad(v2,u2)) for u2 in D for v2 in D})==81 and all(d2==ad(Z,d2) for d2 in D) and Counter((Z,v2) for u2 in D for v2 in D)[(Z,Z)]==9)
claim('P0041','9^r lifts of a shallow state; histories of n symbols fit exactly when r >= n (r to 2)',all(sum((a%3**k,b%3**k)==(1,2%3**k) for a in range(3**(k+r)) for b in range(3**(k+r)))==9**r for k in (1,2) for r in (0,1,2)))
# P0058
c=Counter()
for p,q,st,a,b in I.product(range(-4,5),(1,-1),range(1,7),range(-2,3),range(-2,3)):
    if (a,b)==(0,0): continue
    s=[a,b]
    while len(s)<3*st+1: s.append(p*s[-1]+q*s[-2])
    y=s[0:3*st+1:st]; Dd=y[1]**2-y[0]*y[2]; true=p==q==1
    if Dd==0: c['abstain']+=1; c['abstain positive']+=true; continue
    C=Fr(y[2]*y[1]-y[0]*y[3],Dd); E=Fr(y[1]*y[3]-y[2]**2,Dd); Lm=[(Fb[j-1]+Fb[j+1],(-1)**(j+1)) for j in range(1,7)]
    c[('T' if ((C,E) in Lm)==true else 'F')+('P' if (C,E) in Lm else 'N')]+=1
claim('P0058','2592 cases: 144 TP, 1896 TN, 240 FP, 0 FN, 312 abstentions, all negative',(c['TP'],c['TN'],c['FP'],c['FN'],c['abstain'],c['abstain positive'])==(144,1896,240,0,312,0))
# P0061
G=np.array([M for M in I.product(range(9),repeat=4) if (M[0]*M[3]-M[1]*M[2])%3],dtype=np.int64).reshape(-1,2,2); P=[None,G]
for _ in range(6): P.append(P[-1]@G%9)
base=np.concatenate([P[2].reshape(-1,4),P[3].reshape(-1,4)],1); ext=np.concatenate([P[4].reshape(-1,4),P[5].reshape(-1,4),P[7].reshape(-1,4)],1); need=np.zeros(4096,int); pairs=0
for i in range(len(G)-1):
    d=(base[i+1:]!=base[i]).sum(1); pairs+=len(d); j=np.nonzero(d<3)[0]
    for a,b in zip(j,((ext[i+1:][j]!=ext[i])@(1<<np.arange(12)))): need[b]=max(need[b],3-d[a])
pc=np.array([bin(z).count('1') for z in range(4096)]); okS=[S2 for S2 in range(4096) if all(pc[S2&mk]>=need[mk] for mk in np.nonzero(need)[0]) ]; lo=min(pc[S2] for S2 in okS); opt=[S2 for S2 in okS if pc[S2]==lo]
claim('P0061','3888 matrices, 7556328 pairs; unique optimum of 8 extra entries: all of M^5 and M^7',len(G)==3888 and pairs==7556328 and lo==8 and opt==[0b111111110000])
# P0064, P0065
code=[(u2,v2,(u2+v2)%3,(u2+2*v2)%3) for u2,v2 in D]; dist=lambda a,b:sum(x!=y for x,y in zip(a,b))
claim('P0064','four-symbol code: every distance 3; one error corrected; three symbols cannot do it',{dist(a,b) for a in code for b in code if a!=b}=={3} and all(9*(1+2*n)>3**n for n in (1,2,3)))
ok=True
for k in (1,2):
    q=3**k; S2=[((a,b),r) for a in range(3*q) for b in range(3*q) for r in D]; ok&=len({(A(s,3*q),ad(r,(s[0]//q,s[1]//q))) for s,r in S2})==len(S2)
claim('P0065','the coupled step (A x, r + next digits) is one-to-one at depths 1 and 2',ok)
# P0066
out=[]; ok=True; Nm=lambda s,q:(s[0]*s[0]+s[0]*s[1]-s[1]*s[1])%q
for k in (1,2,3):
    q,Q=3**k,3**(k+1); P0=8*3**(k-1); gr=defaultdict(list); left={(a,b) for a in range(Q) for b in range(Q) if a%3 or b%3}
    while left:
        o=orbit(min(left),Q); left-=set(o); pr=[(a%q,b%q) for a,b in o]; z=min(pr); i=pr.index(z); gr[frozenset(pr)].append(o[i:]+o[:i])
    img=set(); tot=0
    for os in gr.values():
        ok&=len(os)==3
        for i in range(P0):
            outs=set()
            for l,o in enumerate(os):
                ok&=len(o)==3*P0 and (o[i][0]%q,o[i][1]%q)==(os[0][i][0]%q,os[0][i][1]%q)
                for h in range(3): y=o[h*P0+(i+2*(3*l+h))%P0]; img.add(y); tot+=1; outs.add((y[0]%q,y[1]%q)); ok&=Nm(y,Q)==Nm(o[h*P0+i],Q)
            out.append((k,len(outs)))
    ok&=len(img)==tot
claim('P0066','three deep orbits per phase orbit; G one-to-one and norm-preserving; 4, 9, 9 distinct outputs at depths 1 to 3',ok and set(out)=={(1,4),(2,9),(3,9)})
# P0069
T=Counter(tuple(int((a*x+b*y+z)%3==0) for x in (0,1) for y in (0,1)) for a,b,z in I.product(range(3),repeat=3)); miss=set(I.product((0,1),repeat=4))-set(T)
claim('P0069','12 truth tables with multiplicities 6, 1 and ten times 2; the four with three ones missing',len(T)==12 and T[(0,0,0,0)]==6 and T[(1,1,1,1)]==1 and sorted(T.values())==[1]+[2]*10+[6] and all(sum(t)==3 for t in miss) and len(miss)==4)
claim('P0069','AND, NOR and XOR by comparing orbit phases, depths 1 to 4',all(all((((x+y-r)%L==0)==f) for x in (0,1) for y in (0,1) for r,f in ((2,x*y==1),(0,x+y==0),(1,x!=y))) for L in [len(orbit((1,0),3**k)) for k in (1,2,3,4)]))
# P0075
o=orbit((2,5),9); ng=lambda s:(-s[0]%9,-s[1]%9); ok=len(o)==24
for r,t,x,y,z in I.product(range(24),range(24),(0,1),(0,1),(0,1)):
    c2=o[(r+x+y)%24]==o[(r+2)%24]; mm=ng(o[t]) if z else o[t]; ok&=(ng(mm) if c2 else mm)==(ng(o[t]) if z^(x&y) else o[t])
claim('P0075','controlled NOT with two controls on all 4608 cases',ok)
Ai=lambda s:(s[1],s[0]+s[1]); Bi=lambda s:(s[1]-s[0],s[0]); en=[(1,0)]
for _ in range(70): en.append(Ai(en[-1]))
ok=len(set(en))==71; steps=0
for x in range(31):
    for y in range(31):
        r0,r1=en[x],en[y]
        while r0!=(1,0): r0,r1=Bi(r0),Ai(r1); steps+=2
        steps+=1; ok&=r1==en[x+y]
claim('P0075','counter addition, 961 cases and 29791 instructions',ok and steps==29791)
# P0076
ok=True
for q in (3,9):
    for inv in (0,1):
        for _ in range(20):
            p=nr.random((q,q))**6; p/=p.sum()
            for _ in range(2):
                r=np.zeros((q,q))
                for a in range(q):
                    for b in range(q): r[(B if inv else A)((a,b),q)]=p[a,b]
                r2=r.sum(1,keepdims=True)/q*np.ones((1,q)); h=lambda z:-(z[z>0]*np.log2(z[z>0])).sum(); ok&=h(r2)>=h(r)-1e-9; p=r2
            ok&=abs(p-1/q**2).max()<1e-12
claim('P0076','closure never lowers entropy and gives the uniform distribution after two steps, forwards or backwards',ok)
# P0077
def fibm(n,q):
    def d2(n):
        if n==0: return 0,1
        a,b=d2(n//2); c2,e=a*(2*b-a)%q,(a*a+b*b)%q
        return (e,(c2+e)%q) if n&1 else (c2,e)
    return d2(n)
claim('P0077','A^(8*3^r) is the identity modulo 3^(r+1), r = 0..12',all(fibm(8*3**r,3**(r+1))==(0,1) for r in range(13)))
# P0083, P0084, P0089
dd=lambda a,b:(b-a+19)%13-6
def fields(n): return np.array(np.meshgrid(*[np.arange(13)]*n,indexing='ij')).reshape(n,-1)
wind={}; wall={}; mins={}; moves=0; bad=0
for n in (3,4,5):
    f=fields(n); nx=np.roll(f,-1,0); e=dd(f,nx); wn=e.sum(0)//13; wind[n]=dict(sorted(Counter(wn.tolist()).items()))
    wl=(f!=nx).sum(0); wall[n]=[int((wl==j).sum()) for j in range(n+1)]; st=((f==nx)|(f==np.roll(f,1,0))).all(0); mins[n]=(int(st.sum()),int((st&(wl>0)).sum()))
    for i in range(n):
        for s in (1,-1):
            adm=(abs(e[i-1]+s)<=6)&(abs(e[i]-s)<=6); g2=f[:,adm].copy(); g2[i]=(g2[i]+s)%13; moves+=int(adm.sum()); bad+=int((dd(g2,np.roll(g2,-1,0)).sum(0)//13!=wn[adm]).sum())
claim('P0083','winding counts for 3, 4 and 5 sites',wind=={3:{-1:273,0:1651,1:273},4:{-1:4732,0:19097,1:4732},5:{-2:910,-1:73255,0:222963,1:73255,2:910}})
claim('P0083','3369600 admissible moves, none changes the winding',moves==3369600 and bad==0)
claim('P0083','single-slip witness (0,6,9) to (0,7,9): 1 to 0',sum(dd(a,b) for a,b in ((0,6),(6,9),(9,0)))==13 and sum(dd(a,b) for a,b in ((0,7),(7,9),(9,0)))==0)
claim('P0084','wall counts and weak minima 13, 325, 793',wall=={3:[13,0,468,1716],4:[13,0,936,6864,20748],5:[13,0,1560,17160,103740,248820]} and mins=={3:(13,0),4:(325,312),5:(793,780)})
claim('P0084','formula C(n,w)(12^w+12(-1)^w)',all(wall[n][j]==(13 if j==0 else math.comb(n,j)*(12**j+12*(-1)**j)) for n in wall for j in range(n+1)))
def flux(p):
    f={}
    for a in range(3):
        for b in range(a+1,3): x=np.roll(p,-1,a); y=np.roll(p,-1,b); f[a,b]=(dd(p,x)+dd(x,np.roll(x,-1,b))-dd(y,np.roll(y,-1,a))-dd(p,y))//13
    return f
ok=True; seen=0
for _ in range(3000):
    p=nr.integers(0,13,(3,3,3)); f=flux(p); dv2=lambda z,a:np.roll(z,-1,a)-z; ok&=not (dv2(f[1,2],0)-dv2(f[0,2],1)+dv2(f[0,1],2)).any() and all(not f[a,b].sum(axis=(a,b)).any() for a,b in f); ok&=max(abs(z).max() for z in f.values())<=1
claim('P0089','flux in {-1,0,1}, closed on every cube, zero total on every plane (3000 random fields)',ok)
claim('P0089','four-site counts 4732, 19097, 4732',wind[4]=={-1:4732,0:19097,1:4732})
p=np.full((3,3,3),3); p[0,0,0]=6; p[1,0,0]=0; n0=sum(abs(z).sum() for z in flux(p).values()); p[0,0,0]=7; n1=sum(abs(z).sum() for z in flux(p).values())
claim('P0089','witness: 6 to 7 beside 0 creates a loop of four faces',(n0,n1)==(0,4))
# P0085
ok=True; c3=0
for u in I.product(range(3),repeat=3):
    for a in range(3):
        for s in (1,-1):
            vv=list(u); vv[a]=(vv[a]+s)%3; p=np.full((3,3,3),3); p[u]=7; p[tuple(vv)]=0; f=flux(p); ok&=sum(abs(z).sum() for z in f.values())==4
            g2=p.copy(); g2[u]=6; ok&=not any(z.any() for z in flux(g2).values())
            for j in range(3):
                for t in (1,-1): h=flux(np.roll(p,t,j)); ok&=all((h[z]==np.roll(f[z],t,j)).all() for z in f); c3+=1
claim('P0085','162 templates with four charged faces, 972 translations, 162 annihilations',ok and c3==972)
claim('P0085','gcd(8*3^(k-1), 13) = 1 at every depth, so no native step onto 13 phases',all(math.gcd(8*3**(k-1),13)==1 for k in range(1,40)))
# P0087, P0088
tab={}
for t in I.product((-1,0,1),repeat=4):
    for w0 in (-1,0,1):
        if (w0+sum(t))%3==0 and abs((w0+sum(t))//3)<=1: tab.setdefault((w0,(w0+sum(t))//3),[]).append(sum(z*z for z in t))
M=[[min(tab[a,b]) for b in (-1,0,1)] for a in (-1,0,1)]; Mu=[[tab[a,b].count(min(tab[a,b])) for b in (-1,0,1)] for a in (-1,0,1)]
claim('P0088','cost and multiplicity matrices; 81 valid cases',M==[[2,1,4],[3,0,3],[4,1,2]] and Mu==[[6,4,1],[4,1,4],[1,4,6]] and sum(map(len,tab.values()))==81)
def val(n,l,r): return 2*(1-r**n)/(1-r)+r**n*(1+l)
claim('P0088','staying or neutralising at once is optimal; threshold 2/(1-r)-1',all((min(val(0,l,r),2/(1-r))<=min(val(n,l,r) for n in range(1,60))+1e-12) and ((val(0,l,r)<=2/(1-r))==(l<=2/(1-r)-1+1e-12)) for r in (0,.3,.5,.9) for l in np.linspace(0,25,126)))
R=[]
for t in I.product((-1,0,1),repeat=4):
    if (1+sum(t))%3==0 and abs((1+sum(t))//3)<=1: R.append((sum(z*z for z in t),int((1+sum(t))//3!=1),4*sum(z*z for z in t)-sum(t)**2))
fr=[x for x in R if not any(all(a<=b for a,b in zip(y,x)) and y!=x for y in R)]
claim('P0087','27 admissible, front (1,1,3)x4, (2,0,4)x6, (4,1,0)x1',len(R)==27 and Counter(fr)==Counter({(1,1,3):4,(2,0,4):6,(4,1,0):1}))
ok=True
for l in np.arange(0,8,.25):
    for u2 in np.arange(0,4,.125):
        c2=dict(N=1+l+3*u2,P=2+4*u2,R=4+l); lo=min(c2.values()); ok&=(c2['N']==lo)==(l<=1+u2 and u2<=1) and (c2['P']==lo)==(l>=max(1+u2,4*u2-2)) and (c2['R']==lo)==(u2>=1 and l<=4*u2-2)
claim('P0087','the three optimality regions and their triple tie at (2,1)',ok)
print(len(res),'claims,',len({p for p,_,_ in res}),'papers, failures:',[(p,t) for p,t,o in res if not o])
