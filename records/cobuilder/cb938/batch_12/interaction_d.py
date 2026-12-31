# ΩINTERACTION XX-XXVII
import itertools
from fractions import Fraction as Fr
def md(fr,q): return fr.numerator*pow(fr.denominator,-1,q)%q
c,s=Fr(-3,5),Fr(4,5)
# XX
st=bad=0;img=[]
for k in (1,2,3,4):
    q=3**k;cq,sq=md(c,q),md(s,q)
    for x in range(q):
        for b in range(q):
            st+=1;x2=(cq*x-sq*b)%q;b2=(sq*x+cq*b)%q
            bad+=((cq*x2+sq*b2)%q,(-sq*x2+cq*b2)%q)!=(x,b) or (x2*x2+b2*b2-x*x-b*b)%q
    img.append(len({cq*x%q for x in range(q)}))
print("XX states",st,"failures",bad,"one-step reduced image sizes",img)
def v3(n):
    v=0
    while n%3==0: n//=3;v+=1
    return v
x=Fr(7);vals=[]
for n in range(1,6): x=c*x;vals.append(v3(x.numerator)-v3(x.denominator))
print("XX valuations of x_n for x0=7",vals,"; E_sys+bath =",(c**20*49+sum((s*c**(j-1)*7)**2 for j in range(1,11)))==49, "; bath sum = (1-c^(2n))x0^2:", sum((s*c**(j-1)*7)**2 for j in range(1,11))==(1-c**20)*49)
# XXI
chk=bad=0;firsts=[]
for k in (1,2,3,4):
    q=3**k;cq,sq=md(c,q),md(s,q);fr=set()
    for d in range(q):
        chk+=1;x=d;rec=[]
        for j in range(k): rec.append((sq*x)%q);x=(cq*x)%q
        bad+= x!=0 or rec[0]!=(sq*d)%q
        fr.add(rec[0])
        # compression: y_j - c^(j-1) y_1 = 0
        bad+=any((rec[j]-pow(cq,j,q)*rec[0])%q for j in range(len(rec)))
    firsts.append(len(fr))
print("XXI prepared inputs",chk,"failures",bad,"distinct first records",firsts)
print("XXI real bound coefficient s/(1-|c|) =",s/(1-abs(c)))
# XXII two-collision cleanup over rationals and mod q
def U(n,v):
    v=list(v)
    for j in range(1,n+1):
        a,b=v[0],v[j];v[0],v[j]=c*a-s*b,s*a+c*b
    return v
def UT(n,v):
    v=list(v)
    for j in range(n,0,-1):
        a,b=v[0],v[j];v[0],v[j]=c*a+s*b,-s*a+c*b
    return v
ok=all((lambda w:[w[1],w[0]]+w[2:])(UT(2,U(2,[Fr(d),0,0])))==[0,d,0] for d in range(-5,6))
print("XXII C_2 = P U^T maps U(d,0,0) to (0,d,0) over Q",ok,"; U_2(d,0,0)/d =",U(2,[1,0,0]))
bad=n=0
for k in (1,2,3,4):
    q=3**k;cq,sq=md(c,q),md(s,q)
    for d in range(q):
        n+=1;v=[d,0,0]
        for j in (1,2): a,b=v[0],v[j];v[0],v[j]=(cq*a-sq*b)%q,(sq*a+cq*b)%q
        E=sum(t*t for t in v)%q
        for j in (2,1): a,b=v[0],v[j];v[0],v[j]=(cq*a+sq*b)%q,(-sq*a+cq*b)%q
        bad+=[v[1],v[0],v[2]]!=[0,d,0] or E!=d*d%q
nsq=s*s*(1+c*c);print("XXII mod q prepared inputs",n,"failures",bad,"; bath-only norm^2",nsq,"rational square?",all(int(round(t**.5))**2!=t for t in (nsq.numerator,)) is False,"num 544 square",int(544**.5)**2==544,"; mod 3",md(nsq,3))
# XXIII
tot=bad=0;clean=0;blind=[]
for q in (3,9,27):
    bl=0
    for r in range(q):
        for x in range(q):
            for b in range(q):
                tot+=1;o=(r,(r+b)%q,(x-r)%q);oo=(o[0],(o[0]+o[2])%q,(o[1]-o[0])%q)
                E=lambda t:(t[0]**2+(t[1]-t[0])**2+t[2]**2)%q
                bad+=oo!=(r,x,b) or E(o)!=E((r,x,b))
                if b==0: clean+=1;bad+=o[1]!=r
                d=(x-r)%q;bl+= d!=0 and d%3==0
    blind.append(bl)
print("XXIII states",tot,"failures",bad,"prepared clean",clean,"mod3-blind nonzero errors",blind)
# XXIV repetition code
def A(r,q): return (r[1],(r[0]+r[1])%q)
def Ai(r,q): return ((r[1]-r[0])%q,r[0])
tr=bad=0;cm=0
for q in (3,9,27,81):
    for r in itertools.product(range(q),repeat=2):
        cw=[r,A(r,q),A(A(r,q),q)]
        for pos in range(3):
            for e in ((1,0),(0,1),(q-1,q-1)):
                z=[list(t) for t in cw];z[pos]=[(z[pos][0]+e[0])%q,(z[pos][1]+e[1])%q];z=[tuple(t) for t in z]
                cands=[z[0],Ai(z[1],q),Ai(Ai(z[2],q),q)];dec=max(set(cands),key=cands.count)
                tr+=1;bad+=dec!=r or cands.count(dec)<2
        h=((r[0]+1)%q,r[1]);c2=[h,A(h,q),A(A(h,q),q)];cm+= c2[1]==A(c2[0],q) and c2[2]==A(c2[1],q)
print("XXIV trials",tr,"decode failures",bad,"common shift passes",cm)
# XXV
L=lambda a,b,q:(a%q,b%q,(a+b)%q,(a+2*b)%q)
def dec(z,q):
    for a,b in ((z[0],z[1]),((z[2]-z[1])%q,z[1]),((2*z[2]-z[3])%q,(z[3]-z[2])%q)):
        if sum(1 for u,v in zip(z,L(a,b,q)) if u!=v)<=1: return (a,b)
mind={};tr=bad=0
for q in (3,9,27,81):
    mind[q]=min(sum(1 for t in L(a,b,q) if t) for a in range(q) for b in range(q) if (a,b)!=(0,0))
    for a in range(q):
        for b in range(q):
            for pos in range(4):
                for e in (1,q-1):
                    z=list(L(a,b,q));z[pos]=(z[pos]+e)%q;tr+=1;bad+=dec(z,q)!=(a,b)
print("XXV minimum distance",mind,"trials",tr,"failures",bad)
# XXVI
tr=bad=0
for q in (3,9,27):
    for a in range(q):
        for b in range(q):
            for pos in range(4):
                for e in (1,q-1):
                    z=list(L(a,b,q));z[pos]=(z[pos]+e)%q
                    for t in range(q):
                        x=(t,(t+1)%q);bb=(0,0);Dz=dec(z,q)
                        out=(z,((Dz[0]+bb[0])%q,(Dz[1]+bb[1])%q),((x[0]-Dz[0])%q,(x[1]-Dz[1])%q))
                        Dz2=dec(out[0],q);back=(out[0],((Dz2[0]+out[2][0])%q,(Dz2[1]+out[2][1])%q),((out[1][0]-Dz2[0])%q,(out[1][1]-Dz2[1])%q))
                        E=lambda S:sum((S[1][i]-dec(S[0],q)[i])**2+S[2][i]**2 for i in range(2))%q
                        tr+=1;bad+= out[1]!=(a,b) or back!=(z,x,bb) or E(out)!=E((z,x,bb))
print("XXVI trials",tr,"failures",bad)
# XXVII acquisition pipeline
tr=bad=0
for q in (3,9,27,81):
    for a in range(q):
        for b in range(q):
            for pos in range(4):
                for e in (1,q-1):
                    eta=[0]*4;eta[pos]=e;r=(a,b);m=list(eta)
                    for i in range(4): m[i]=(m[i]+r[0])%q;r=A(r,q)
                    z=tuple(m);Dz=dec(z,q);x=((a+1)%q,(b+2)%q);bb=(0,0)
                    xn=Dz;bn=((x[0]-Dz[0])%q,(x[1]-Dz[1])%q)
                    # uncompute: inverse of the four steps
                    rr=r
                    for i in (3,2,1,0): rr=Ai(rr,q);m[i]=(m[i]-rr[0])%q
                    tr+=1;bad+= Dz!=(a,b) or rr!=(a,b) or m!=eta or bn!=(1,2) or xn!=(a,b)
print("XXVII trials",tr,"failures",bad)
r=(1,0);m=[0,0,0,0];m[0]+=r[0];r=A(r,10**9);print("XXVII first step ((1,0),0) ->",r,m,"norm^2",r[0]**2+r[1]**2+sum(t*t for t in m))
