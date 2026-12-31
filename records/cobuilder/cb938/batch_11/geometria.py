"""CB-938 batch 11: ΩGEOMETRIA Q1-Q5 checks with own seeds (the authors' generators are not reproducible)."""
import random
from math import log
# Q1 beta1 = m - n + c ; F2 incidence rank = n - c
def comps(n,E):
    p=list(range(n))
    def f(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for u,v in E: p[f(u)]=f(v)
    return len({f(x) for x in range(n)})
def f2rank(n,E):
    rows=[(1<<u)|(1<<v) for u,v in E]; basis={}
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in basis: r^=basis[h]
            else: basis[h]=r; break
    return len(basis)
rng=random.Random(42); ok=0; tot=0
for n in (16,64,256):
    for _ in range(100):
        E=[(u,v) for u in range(n) for v in range(u+1,n) if rng.random()<4/n]
        tot+=1; ok+= f2rank(n,E)==n-comps(n,E)
print('Q1 incidence rank = n-c', ok, 'of', tot)
# Q2 anisotropy and valuation
def v3(x):
    if x==0: return 99
    s=0
    while x%3==0: x//=3; s+=1
    return s
print('Q2 N nonzero mod 3 on 8 nonzero pairs', all((a*a+a*b-b*b)%3 for a in range(3) for b in range(3) if (a,b)!=(0,0)))
fail=0; cnt=0
for m in (3,9,27,81):
    k=v3(m)
    for a in range(m):
        for b in range(m):
            cnt+=1; N=(a*a+a*b-b*b)
            lhs=min(v3(N%m) if N%m else k, k); rhs=min(2*min(v3(a),v3(b)),k)
            fail+= lhs!=rhs
print('Q2 v3(N)=2min(v3 a,v3 b) truncated at depth', cnt, 'failures', fail)
# Q3 golden ring power vs linear vs fast doubling (exact integers)
def lin(n):
    a,b=0,1
    for _ in range(n): a,b=b,a+b
    return a
def ring(n):  # (x+y phi)^n in Z[phi], phi^2=phi+1 ; phi^n = F(n-1)+F(n) phi
    r=(1,0); b=(0,1)
    while n:
        if n&1: r=(r[0]*b[0]+r[1]*b[1], r[0]*b[1]+r[1]*b[0]+r[1]*b[1])
        b=(b[0]*b[0]+b[1]*b[1], 2*b[0]*b[1]+b[1]*b[1]); n>>=1
    return r[1]
def dbl(n):
    def f(n):
        if n==0: return (0,1)
        a,b=f(n>>1); c=a*(2*b-a); d=a*a+b*b
        return (d,c+d) if n&1 else (c,d)
    return f(n)[0]
rng=random.Random(42); agree=0
for base in (100,1000,10000):
    for _ in range(100):
        n=base+rng.randrange(20); agree+= lin(n)==ring(n)==dbl(n)
print('Q3 agreement', agree, 'of 300')
# Q5 Berlekamp-Massey over F_p recovers recurrences
p=1000000007
def bm(s):
    C=[1];B=[1];L=0;m=1;b=1
    for n in range(len(s)):
        d=s[n]
        for i in range(1,L+1): d=(d+C[i]*s[n-i])%p
        if d==0: m+=1; continue
        T=C[:]; coef=d*pow(b,p-2,p)%p
        C=C+[0]*(len(B)+m-len(C))
        for i in range(len(B)): C[i+m]=(C[i+m]-coef*B[i])%p
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return L,C
rng=random.Random(42); good=0; trials=0
laws={'fib':[1,1],'A2':[3,p-1],'alt':[1,2]}
for name,c in laws.items():
    for _ in range(100):
        s=[rng.randrange(p),rng.randrange(p)]
        while len(s)<120: s.append((c[0]*s[-1]+c[1]*s[-2])%p)
        L,C=bm(s[:40]); trials+=1
        good+= L==2 and all((s[n]+C[1]*s[n-1]+C[2]*s[n-2])%p==0 for n in range(2,120))
print('Q5 BM exact order-2 laws recovered and validated', good, 'of', trials)
