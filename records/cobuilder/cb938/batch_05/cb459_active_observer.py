# Independent check of CB-459: paired unit pulses on r and q (repeatable initial state) identify (l,h,e,f) and the state.
from itertools import product
def F(x,P,m):
    a,b,r,q=x; l,h,e,f=P; s=(r+a+l*q)%m; t=(q+b+h*s)%m
    return (b,(a+b+e*s+f*t)%m,s,t)
def two(x,P,m):
    y=F(x,P,m); z=F(y,P,m); return (y[2],y[3]),(z[2],z[3])
def decode(base,A,B,m):
    (s,t),(u,v)=base
    dA=[((A[i][0]-base[i][0])%m,(A[i][1]-base[i][1])%m) for i in range(2)]
    dB=[((B[i][0]-base[i][0])%m,(B[i][1]-base[i][1])%m) for i in range(2)]
    h=dA[0][1]; l=dB[0][0]
    env=lambda d:(d[1][1]-d[0][1]-h*d[1][0])%m
    a_=env(dA); b_=env(dB); f=(b_-l*a_)%m; e=(a_-h*f)%m
    b=(u-s-l*t)%m; a=(v-t-h*u-b-e*s-f*t)%m; q=(t-b-h*s)%m; r=(s-a-l*q)%m
    return (l,h,e,f),(a,b,r,q)
def run(m,states):
    n=err=0
    for P in product(range(m),repeat=4):
        for x in states:
            a,b,r,q=x
            got=decode(two(x,P,m),two((a,b,(r+1)%m,q),P,m),two((a,b,r,(q+1)%m),P,m),m)
            n+=1; err+= got!=(P,x)
    return n,err
tot=0
for m,states in [(3,list(product(range(3),repeat=4))),(9,[(0,0,0,0),(2,5,1,1),(8,0,8,8)]),(27,[(0,0,0,0),(2,5,1,1),(26,0,26,26)])]:
    n,e=run(m,states); tot+=n; print(f"CB459 m={m} trials={n} errors={e}")
print("CB459 total trials",tot)
# constant-register CB-458 example resolved
m=9; P=(4,4,1,3); x=(5,5,1,1); print("CB459 constant example decoded",decode(two(x,P,m),two((5,5,2,1),P,m),two((5,5,1,2),P,m),m)==(P,x))
