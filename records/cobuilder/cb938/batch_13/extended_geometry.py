# Independent: R_k=(Z/3^k)[g]/(g^3-g+1); orders, half power, order-two units; Z^3 and C_m^3 ball counts.
from collections import deque
def mul(x,y,m):
    c=[0]*5
    for i in range(3):
        for j in range(3): c[i+j]+=x[i]*y[j]
    # g^3=g-1, g^4=g^2-g
    for d in (4,3):
        v=c[d]; c[d]=0; c[d-2]+=v; c[d-3]-=v
    return tuple(v%m for v in c[:3])
def power(x,e,m):
    r=(1,0,0)
    while e:
        if e&1: r=mul(r,x,m)
        x=mul(x,x,m); e>>=1
    return r
print("g^26 mod 9 =",power((0,1,0),26,9))
for k in range(1,5):
    m=3**k; N=26*3**(k-1); g=(0,1,0)
    one=(1,0,0); minus=(m-1,0,0)
    ok=power(g,N,m)==one
    # minimal order: N's divisors
    divs=[d for d in range(1,N+1) if N%d==0 and d<N]
    minimal=all(power(g,d,m)!=one for d in divs)
    half=power(g,N//2,m)==minus
    print("k",k,"order 26*3^(k-1)=",N,ok and minimal,"half power -1:",half)
for k in (1,2,3):
    m=3**k; cnt=0
    for a in range(m):
        for b in range(m):
            for c in range(m):
                if mul((a,b,c),(a,b,c),m)==(1,0,0): cnt+=1
    print("k",k,"solutions of u^2=1:",cnt)
def zball(r):
    return sum(1 for x in range(-r,r+1) for y in range(-r,r+1) for z in range(-r,r+1) if abs(x)+abs(y)+abs(z)<=r)
for r in range(1,6): print("Z3 ball r",r,zball(r),"formula",(4*r**3+6*r**2+8*r+3)//3,(4*r**3+6*r**2+8*r+3)%3)
for m in (3,9,27):
    dist=lambda v: sum(min(t,m-t) for t in v)
    from collections import Counter
    C=Counter(dist((x,y,z)) for x in range(m) for y in range(m) for z in range(m))
    cum=0; res=[]
    for r in range(0,3*(m-1)//2+1):
        cum+=C[r]; res.append((r,cum,zball(r)))
    agree=[r for r,c,z in res if c==z]
    print("C_m^3 m",m,"diameter",max(C),"expected",3*(m-1)//2,"ball agrees with Z3 for r<=",max(r for r in agree if all(rr in agree for rr in range(r+1))),"(m-1)/2=",(m-1)//2)
