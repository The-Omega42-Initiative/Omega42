# External evaluation checkpoint matrix and fusion calibration joint-orbit visits
from fractions import Fraction as Fr
# elements a+b*phi as (a,b), phi^2=phi+1
mul=lambda x,y:(x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1])
sub=lambda x,y:(x[0]-y[0],x[1]-y[1])
h=(-1,1);two=(2,0);j=sub(mul(h,h),two)
M=[[two,h],[h,j]];det=sub(mul(two,j),mul(h,h));N=det[0]**2+det[0]*det[1]-det[1]**2
print("h^2-2 =",j,"(=-phi)","det =",det,"(-2-phi)","norm",N)
phi=(0,1);commute=all(mul(M[i][k],phi)==mul(phi,M[i][k]) for i in range(2) for k in range(2))
print("commutes with scalar phi (entries in commutative ring):",commute)
visits=0
for k in (1,2,3):
    q=3**k
    for a in range(q):
        for b in range(q):
            seen={(a,b)};Q=[(a,b)]
            for x,y in Q:
                for u in ((y,(x+y)%q),(2*x%q,2*y%q)):
                    if u not in seen: seen.add(u);Q.append(u)
            visits+=len(seen)
print("fusion seeds",9+81+729,"state visits",visits,"edges (two generators)",2*visits)
# commutation A D = D A for D=2I and A^2-A-I=0
A=[[0,1],[1,1]];A2=[[sum(A[i][k]*A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
print("A^2-A-I =",[[A2[i][j]-A[i][j]-(i==j) for j in range(2)] for i in range(2)])
