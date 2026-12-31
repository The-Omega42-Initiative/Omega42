# Independent checks for CB-423 (homochirality arithmetic), CB-424/425/428 (twin primes, native orbit), CB-427 (SNCA base).
import math
from collections import Counter
# CB-423
k0,k1,k3,k2,c=.1,1,.2,.2,1
print("CB423 exact coeff",k2*c/2-2*k0/c,"ordinary coeff",k1-k3)
# numeric derivative check of m' formula at a random point
L,D=0.7,0.4; c=L+D; q=L-D; m=q/c
Ld=k0+(k1-k3)*L-k2*L*D; Dd=k0+(k1-k3)*D-k2*L*D
mp=((Ld-Dd)*c-q*(Ld+Dd))/c**2
print("CB423 formula check",abs(mp-((k2*c/2-2*k0/c)*m-(k2*c/2)*m**3))<1e-12)
print("CB423 SNR",2e-21*math.sqrt(1e20),"threshold",1/(2e-21)**2,"Soai mean gain",(99.5/0.00005)**(1/3))
f=lambda m0:.5*math.log(.99**2*(1-m0**2)/(m0**2*(1-.99**2)))
print("CB423 rt",f(.01),f(2.018e-21))
# sieve
X=10**7
spf=bytearray(X+3)  # 1 = composite marker via simple sieve of primes
isp=bytearray([1])*(X+3); isp[0]=isp[1]=0
for i in range(2,int((X+2)**.5)+1):
    if isp[i]: isp[i*i::i]=bytearray(len(isp[i*i::i]))
def C2():
    p=[i for i in range(3,10**7) if isp[i]]
    return math.prod((1-1/(x-1)**2) for x in p)
c2=0.6601618605898382
x6=10**6
for x in (10**3,10**4,10**5,10**6):
    print("CB424 twins upper<=",x,sum(1 for n in range(2,x-1) if isp[n] and isp[n+2]))
def HL(x,steps=200000):
    # 2*C2*int_2^x dt/ln^2 t, Simpson in u=ln t
    a,b=math.log(2),math.log(x); h=(b-a)/steps; s=0
    for i in range(steps+1):
        u=a+i*h; w=1 if i in (0,steps) else (4 if i%2 else 2); s+=w*math.exp(u)/u**2
    return 2*c2*s*h/3
print("CB425 HL",[round(HL(x),5) for x in (100,10**3,10**4,10**5,10**6,10**7)])
tw=[n for n in range(5,x6-1) if isp[n] and isp[n+2]]
print("CB424 lower mod 9",dict(Counter(n%9 for n in tw)),"plus (3,5)")
# factorization helpers up to 1e6+2
N=x6+3; Om=[0]*N; lp=list(range(N))
for i in range(2,N):
    if lp[i]==i:
        for j in range(i,N,i):
            if lp[j]==j: lp[j]=i
def Omega(n):
    r=0
    while n>1: n//=lp[n]; r+=1
    return r
def lam(n): return -1 if Omega(n)%2 else 1
def rough(n,z):
    return lp[n]>z
for z in (5,101):
    sec=Counter(); 
    for n in range(z+1,x6-1):
        if rough(n,z) and rough(n+2,z): sec[(lam(n),lam(n+2))]+=1
    S=sum(sec.values()); Lsum=sum(v*a for (a,b),v in sec.items()); Rsum=sum(v*b for (a,b),v in sec.items()); Csum=sum(v*a*b for (a,b),v in sec.items())
    H=-sum(v/S*math.log2(v/S) for v in sec.values())
    print("CB424 z",z,"sectors(--,-+,+-,++)",[sec[(-1,-1)],sec[(-1,1)],sec[(1,-1)],sec[(1,1)]],"S",S,"L,R,C",Lsum,Rsum,Csum,"(S-L-R+C)/4",(S-Lsum-Rsum+Csum)//4,"H",H)
ch=[p for p in range(2,x6-1) if isp[p] and Omega(p+2)<=2]
t=sum(1 for p in ch if isp[p+2]); sp=len(ch)-t
print("CB424 Chen p+2<=1e6: twins",t,"semiprimes",sp,"total",len(ch),"signed",sp-t," (excluding p=2:",len([p for p in ch if p>2]),")")
print("CB424 CRT witness",11669%7,11671%11,11669//7,11671//11,(11669%81,11671%81),5432+6237)
print("CB424 mod18 examples",[(n,n%18,lam(n),lam(n+2)) for n in (5,23,77,185)])
# native orbit from seed (2,5) mod 9 (CB-425/428/433/434/435)
s=(2,5); orb=[]
for i in range(24): orb.append(s); s=(s[1],(s[0]+s[1])%9)
def windows(f,l): return [tuple(f(orb[(i+j)%24]) for j in range(l)) for i in range(24)]
for name,f in [("coord",lambda s:s[0]),("sqcoord",lambda s:s[0]**2%9),("norm",lambda s:(s[0]**2+s[0]*s[1]-s[1]**2)%9)]:
    cl=[Counter(windows(f,l)) for l in (1,2,3,24)]
    print("CB425/428",name,"classes",[len(c) for c in cl],"maxfiber",[max(c.values()) for c in cl],"H(phase|obs)",[round(sum(v/24*math.log2(v) for v in c.values()),9) for c in cl])
print("CB428 weighted twin sum",sum(math.log(p)*math.log(p+2) for p in (3,5,11,17)))
print("CB428 log2 7",math.log2(7))
print("CB427 SNCA base .30*T1.5+.40*T2+.30*T3",.3*.625+.4*0+.3*.9)
