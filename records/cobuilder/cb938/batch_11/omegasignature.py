"""CB-938 batch 11: ΩSIGNATURE I-VII checks (from the record statements). Constants by exact integer arithmetic."""
from math import isqrt, gcd
from fractions import Fraction as Fr
from itertools import product
from collections import Counter
import random
D=3100; P=10**(D+20)
def arctan_inv(n):
    s=0; t=P//n; k=1; sg=1; n2=n*n
    while t: s+=sg*(t//k); t//=n2; k+=2; sg=-sg
    return s
PI=4*(4*arctan_inv(5)-arctan_inv(239))
E=0; t=P; k=0
while t: E+=t; k+=1; t//=k
SQ5=isqrt(5*P*P); PHI=(P+SQ5)//2; SQ2=isqrt(2*P*P); SQ3=isqrt(3*P*P)
def S(xP,d,M=9): return (xP*10**d//P)%M   # floor(10^d x) mod M for x given as fixed point xP ~ x*P
def Srat(fr,d,M=9): return (fr.numerator*10**d//fr.denominator)%M
# I signatures
def first_hist(seed,m,L):
    h=[0]*9; a,b=seed
    for _ in range(L): h[a%9]+=1; a,b=b,(a+b)%m
    return tuple(h)
H=Counter(first_hist((a,b),9,24) for a in range(9) for b in range(9)); print('I mod-9 histograms over 24 steps:', {h:c for h,c in H.items()})
for k in range(1,6):
    m=3**k; seen=set(); sigs=Counter(); prim_ok=0; prim=0
    for v in product(range(m),repeat=2):
        if v in seen: continue
        x=v; L=0
        while x not in seen: seen.add(x); x=(x[1],(x[0]+x[1])%m); L+=1
        h=first_hist(v,m,L); sigs[(L,h)]+=1
        if k>=2 and (v[0]%3 or v[1]%3): prim+=1; prim_ok+= h[0]==h[3]==h[6]==L//12
    print('I k',k,'orbits',sum(sigs.values()),'distinct signatures',len(sigs),'max fibre',max(sigs.values()),'primitive h0=h3=h6=L/12',prim_ok,'of',prim)
# II 369 counts d=1..1000
consts={'phi':PHI,'pi':PI,'e':E,'sqrt2':SQ2,'sqrt3':SQ3}
cnt={n:sum(1 for d in range(1,1001) if S(v,d)%3==0) for n,v in consts.items()}
for n,f in (('1/7',Fr(1,7)),('1/27',Fr(1,27)),('1/42',Fr(1,42)),('42.21',Fr(4221,100))): cnt[n]=sum(1 for d in range(1,1001) if Srat(f,d)%3==0)
print('II counts of residues in {0,3,6}', cnt)
def minper(seq):
    n=len(seq)
    for p in range(1,n//2+1):
        if all(seq[i]==seq[i+p] for i in range(n-p)): return p
for k in range(1,8):
    f=Fr(1,3**k); n=4*3**k+30
    dig=[(10**d//3**k)%10 for d in range(1,n)]; res=[Srat(f,d) for d in range(1,n)]
    print('II/III 1/3^%d digit period'%k, minper(dig), 'residue period', minper(res), 'expected', 3**max(0,k-2), 3**k, 'hist uniform', len(set(Counter(res[:3**k]).values()))==1 if k>=2 else Counter(res[:3]))
ok=sum(1 for a in range(10000) if (10**(a%30)*a//10007)%81==((10**(a%30)*a)%(81*10007))//10007); print('III floor identity checks', ok, 'of 10000')
# IV nine perfect relations over d=1..3000
PHI_INV=PHI-P; PHI_SQ=PHI+P; ONE_M=P-PHI_INV
X={'phi':PHI,'phi_inv':PHI_INV,'phi_sq':PHI_SQ,'1-phi_inv':ONE_M,'pi':PI,'pi+1':PI+P,'10pi':10*PI}
rels=[('phi','phi_inv',0,1,8),('phi','phi_sq',0,1,1),('phi','1-phi_inv',0,8,1),('phi_inv','phi_sq',0,1,2),('phi_inv','1-phi_inv',0,8,0),('phi_sq','1-phi_inv',0,8,2),('pi','pi+1',0,1,1),('pi','10pi',-1,1,0),('pi+1','10pi',-1,1,8)]
res=[]
for x,y,lag,sl,c in rels:
    res.append(all(S(X[y],d)==(sl*S(X[x],d-lag)+c)%9 for d in range(1,3000)))
print('IV nine relations hold on d=1..2999', res)
tr=lambda s:[sum(int(ch) for ch in s[:i])%9 for i in range(1,len(s)+1)]
print('IV collision .10101 vs .19191 mod 9 identical', tr('10101')==tr('19191'), '| mod 27 distinct', [int('10101'[:i])%27 for i in range(1,6)]!=[int('19191'[:i])%27 for i in range(1,6)])
# V carry bound and VI quadratic bound on own random cases
rng=random.Random(7); okv=0; nv=0
for _ in range(200):
    x=Fr(rng.randrange(1,10**12),10**12); a=rng.randrange(1,9); b=rng.randrange(-4,5); y=a*x+b
    for d in range(1,40):
        nv+=1; Xd=x.numerator*10**d//x.denominator; Yd=y.numerator*10**d//y.denominator; okv+= 0<=Yd-a*Xd-b*10**d<=a-1
print('V carry residual in 0..a-1', okv, 'of', nv)
Q=10**10; okq=0; nq=0
for _ in range(500):
    c=[rng.randrange(-2,3) for _ in range(3)]
    if c[2]==0: continue
    x=Fr(rng.randrange(0,10001),10000); y=c[0]+c[1]*x+c[2]*x*x
    Xs=(x*Q).__floor__(); Ys=(y*Q).__floor__(); nq+=1
    okq+= abs(Ys*Q-c[0]*Q*Q-c[1]*Xs*Q-c[2]*Xs*Xs)<7*Q
print('VI quadratic residual bound', okq, 'of', nq)
# VII rational law recovery y=a+bx+c/x
xs=[Fr(1,2),Fr(2,3),Fr(3,4),Fr(4,5)]
def recover(ys):
    sols=[t for t in product(range(-2,3),repeat=3) if all(t[0]+t[1]*x+t[2]/x==y for x,y in zip(xs[:3],ys[:3]))]
    return [t for t in sols if t[0]+t[1]*xs[3]+t[2]/xs[3]==ys[3]]
uniq=0; rej=0; n=0
for t in product(range(-2,3),repeat=3):
    if not any(t): continue
    n+=1; ys=[t[0]+t[1]*x+t[2]/x for x in xs]; uniq+= recover(ys)==[t]; ys[3]+=Fr(1,10**12); rej+= recover(ys)==[]
print('VII triples',n,'unique',uniq,'perturbed rejected',rej)
pairs=[(d,e) for d in range(10) for e in range(10) if d!=e]
print('VII single substitution detected mod 3,9,27', [sum(1 for d,e in pairs if (e-d)%M) for M in (3,9,27)], 'of', len(pairs))
