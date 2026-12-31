# Independent recomputation for ΩSTRING I-IV (batch 12, items 0-2)
import math
def N(a,b,q): return (a*a+a*b-b*b)%q
# IV: s(x,y)=a e - b c ; identities and one-step preservation counts
for q in (3,9,27):
    bad=0; pres=0; tot=0
    for a in range(q):
        for b in range(q):
            Ax=(b,(a+b)%q); AAx=((a+b)%q,(a+2*b)%q)
            for c in range(q):
                for e in range(q):
                    s=(a*e-b*c)%q; Ay=(e,(c+e)%q); AAy=((c+e)%q,(c+2*e)%q)
                    s1=(Ax[0]*Ay[1]-Ax[1]*Ay[0])%q; s2=(AAx[0]*AAy[1]-AAx[1]*AAy[0])%q
                    tot+=1; bad+= (s1!=(-s)%q) or (s2!=s)
                    pres+= (s1==s)
    print("IV q",q,"pairs",tot,"identity failures",bad,"one-step preservation",pres)
for d in (3,9,27,81):
    diag=[(n+1 if n<d-1 else 0)-n for n in range(d)]  # [a,a+]=aa+ - a+a, diagonal
    print("IV truncated oscillator d",d,"exact on",sum(1 for v in diag[:-1] if v==1),"top",diag[-1],"trace",sum(diag))
# I: orbit periods of seed (2,5), Laplacian gaps, swap statistics mod 9
tot=0
for k in range(1,6):
    q=3**k; x=(2%q,5%q); y=x; n=0
    while True:
        y=(y[1],(y[0]+y[1])%q); n+=1
        if y==x: break
    tot+=n; print("I k",k,"period",n,"gap 4sin^2(pi/N)",repr(4*math.sin(math.pi/n)**2))
print("I total sites",tot)
q=9; comm=sum(1 for a in range(q) for b in range(q) if ((a+b)%q,b)==(a,(a+b)%q)); nj=sum(1 for a in range(q) for b in range(q) if N(b,a,q)==N(a,b,q))
print("I swap commutes",comm,"/81; N(Jx)=N(x)",nj,"/81")
# II-III: product worldsheet sites and Fourier null modes p=+-q mod N
for Nn in (8,24,72,216,648):
    null=sum(1 for p in range(Nn) for r in range(Nn) if (p-r)%Nn==0 or (p+r)%Nn==0)
    # symbol 2cos(2pi r/N)-2cos(2pi p/N)=0 check
    num=sum(1 for p in range(Nn) for r in range(Nn) if abs(math.cos(2*math.pi*r/Nn)-math.cos(2*math.pi*p/Nn))<1e-12)
    print("II N",Nn,"sites",Nn*Nn,"null p=+-q",null,"numeric symbol zeros",num,"2N-2",2*Nn-2)
