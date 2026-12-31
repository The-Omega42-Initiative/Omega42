"""Independent checks of native statements in CB543, CB544, CB547, CB548."""
import collections, math
def mat(M,N,m=None):
    R=[[M[0][0]*N[0][0]+M[0][1]*N[1][0],M[0][0]*N[0][1]+M[0][1]*N[1][1]],[M[1][0]*N[0][0]+M[1][1]*N[1][0],M[1][0]*N[0][1]+M[1][1]*N[1][1]]]
    return [[x%m for x in r] for r in R] if m else R
A=[[0,1],[1,1]]; I=[[1,0],[0,1]]
def pw(M,n,m=None):
    R=I
    for _ in range(n): R=mat(R,M,m)
    return R
A8=pw(A,8); print('A^8',A8,'(A^8-I)/3',[[(A8[i][j]-I[i][j])//3 for j in range(2)] for i in range(2)],'divisible',all((A8[i][j]-I[i][j])%3==0 for i in range(2) for j in range(2)))
A4=pw(A,4); print('(-A^4-I)/3',[[(-A4[i][j]-I[i][j])//3 for j in range(2)] for i in range(2)])
print('A^2 = A+I',pw(A,2)==[[A[i][j]+I[i][j] for j in range(2)] for i in range(2)],'det A',A[0][0]*A[1][1]-A[0][1]*A[1][0])
for k in range(1,6):
    m=3**k; n=1
    while pw(A,n,m)!=I: n+=1
    half=pw(A,n//2,m)
    print('k',k,'ord',n,'8*3^(k-1)',8*3**(k-1),'A^(ord/2) = -I',half==[[m-1,0],[0,m-1]])
print('mod 9: A^12=-I',pw(A,12,9)==[[8,0],[0,8]],'A^24=I',pw(A,24,9)==I)
# orbit census and primitive orbits; N(Tx)=-N(x)
for k in range(1,5):
    m=3**k; T=lambda x:(x[1],(x[0]+x[1])%m); seen=set(); c=collections.Counter(); prim=collections.Counter()
    for a in range(m):
        for b in range(m):
            if (a,b) in seen: continue
            y=(a,b); L=0
            while y not in seen: seen.add(y); y=T(y); L+=1
            c[L]+=1
            if a%3 or b%3: prim[L]+=1
    ok=all((((b)**2+b*(a+b)-(a+b)**2)+(a*a+a*b-b*b))%m==0 for a in range(m) for b in range(m))
    print('k',k,'census',dict(sorted(c.items())),'primitive orbits',dict(prim),'N(Tx)=-N(x)',ok)
# CB543: aperture j observing first coordinate mod 3^j over a full period: distinct histories and fiber size
for k in range(1,5):
    m=3**k; P=8*3**(k-1)
    for j in range(1,k+1):
        q=3**j; H=collections.Counter()
        for a in range(m):
            for b in range(m):
                x=(a,b); h=[]
                for t in range(P): h.append(x[0]%q); x=(x[1],(x[0]+x[1])%m)
                H[tuple(h)]+=1
        print('CB543 k',k,'j',j,'histories',len(H),'fiber sizes',set(H.values()))
# CB544: x_{t+2}=p x_t+q x_{t+1} given x0..x3 of the Fibonacci orbit from seed (a,b)
tot=0
for k in range(1,4):
    m=3**k; hist=collections.Counter(); tot+=m**4
    for a in range(m):
        for b in range(m):
            x2=(a+b)%m; x3=(b+x2)%m
            sols=sum(1 for p in range(m) for q in range(m) if (p*a+q*b-x2)%m==0 and (p*b+q*x2-x3)%m==0)
            v=min([t for t in range(k+1) if (a%3**(t+1) or b%3**(t+1)) or t==k])
            assert sols==9**v, (a,b,sols,v)
            hist[v]+=1
    print('CB544 k',k,'seeds by common valuation',dict(sorted(hist.items())),'solutions = 9^v for all seeds')
print('CB544 seed/coefficient combinations',tot,'= 81+6561+531441',81+6561+531441,'57! =',math.factorial(57))
