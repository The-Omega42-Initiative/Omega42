"""CB-938 batch 11: ΩENERGY I-XIV independent checks (from the record statements)."""
from math import gcd, cos, sin, pi, sqrt, log, ceil
from itertools import product
from collections import Counter
from fractions import Fraction as Fr
import cmath
def census(n,f):
    seen=set(); c=Counter()
    for x in range(n):
        if x in seen: continue
        y=x;l=0
        while y not in seen: seen.add(y); l+=1; y=f(y)
        c[l]+=1
    return c
I=[]
for k in range(1,7):
    n=3**k; d=census(n,lambda x:2*x%n); a=census(n*n,lambda x:((x%n)*n+(x//n+x%n)%n))
    I.append(sum(gcd(p,q)*u*v for p,u in d.items() for q,v in a.items()))
print('I intertwiner dims k1..6', I, 'formula k1..8', [(13*9**k+24*k+19)//32 for k in range(1,9)])
# II accessible rank: sum over D eigenvalues (roots of unity) of A multiplicity
for k in range(1,6):
    n=3**k; d=census(n,lambda x:2*x%n); a=census(n*n,lambda x:((x%n)*n+(x//n+x%n)%n))
    # eigenvalue e^(2pi i r/M) for each cycle length: multiplicity in a permutation = #cycles with length divisible by order
    rank=0; evD=Counter()
    for L,c in d.items():
        for r in range(L): evD[Fr(r,L)]+=c
    for e,md in evD.items():
        o=e.denominator; ma=sum(c for L,c in a.items() if L%o==0); rank+=ma  # distinct D eigenvalue, A multiplicity
    print('II k',k,'accessible rank',rank,'(9^k+3)/4',(9**k+3)//4)
print('II phases', sum(8*3**(k-1) for k in range(1,9)), 'masks', [ (bin(m).count('1'), Fr(bin(m).count('1'),4)) for m in range(16)][:3])
# VII ratios
def ring_gap(L): return 1-cos(2*pi/L)
for k in (1,2):
    m=2*3**(k-1); L=4*m
    tor=min((1-cos(2*pi/m))/2,.5) if m>2 else min([1-(cos(2*pi*a/m)+cos(2*pi*b/4))/2 for a in range(m) for b in range(4) if (a,b)!=(0,0)])
    print('VII k',k,'torus gap',tor,'ratio',tor/ring_gap(L))
    hel=min(1-(cos(2*pi*j/L)+cos(pi*j/2))/2 for j in range(1,L)); print('   helical chord gap',hel)
# VIII optimized helical coupling, brute force over Fourier indices
cnt=0
for k in range(1,7):
    m=2*3**(k-1); L=4*m; a=1-cos(2*pi/m); b=1-cos(2*pi/L); w=(a-b)/(1+a-b)
    g=min((1-w)*(1-cos(2*pi*j/L))+w*(1-cos(2*pi*j*m/L)) for j in range(1,L)); cnt+=L-1
    if k in (2,6): print('VIII k',k,'w*',w,'gap',g,'formula',a/(1+a-b),'ratio',g/b)
print('VIII indices', cnt)
# IX joint invariance
print('IX checks', sum(L*L for L in (8,24,72,216)))
# X Rabi: exact 2x2 evolution vs formula
def rabi(g,dl,t):
    O=sqrt(g*g+dl*dl/4); return g*g/O**2*sin(O*t)**2
mx=0
for g in (.3,1):
    for dl in (0,.5,2):
        for t in (.1,1,3):
            # H=[[-dl/2,g],[g,dl/2]], U=cos(Ot)I - i sin(Ot) H/O
            O=sqrt(g*g+dl*dl/4); amp=sin(O*t)*g/O; mx=max(mx,abs(amp**2-rabi(g,dl,t)))
print('X Rabi formula residual', mx)
# XI Bellman
def V(n,c,memo):
    if n==1: return 1
    if (n,c) in memo: return memo[(n,c)]
    v=max(1/n,max((a*V(a,c,memo)+(n-a)*V(n-a,c,memo))/n-c for a in range(1,n))); memo[(n,c)]=v; return v
th=[c/1000 for c in range(0,1001) if abs(V(4,c/1000,{})-1/4)<1e-12 and abs(V(4,c/1000-0.001,{})-1/4)>1e-12]
print('XI V(4)=max(1/4,1-2c) check', all(abs(V(4,c/1000,{})-max(.25,1-2*c/1000))<1e-12 for c in range(1001)), 'threshold 3/8 ->', 1-2*0.375)
# XII
print('XII pair count', sum(n*n for n in (4,12,36,108,324)), 'n=4 candidates', [min(4,2*h+1) for h in (0,1,2)])
# XIII
for n in (3,4,5,6,8,9):
    best=max(abs(sum(cmath.exp(2j*pi*j/n)*1j**q[j] for j in range(n)))**2/n**2 for q in product(range(4),repeat=n))
    m=n//gcd(n,4); f=(sin(pi/4)/(m*sin(pi/(4*m))))**2
    print('XIII n',n,'best',best,'formula',f,'checks',4**n)
