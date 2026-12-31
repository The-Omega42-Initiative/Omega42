"""CB585 independent check: inert primes p<60 for x^2-x-1, order of A=[[0,1],[1,1]] mod p, distinct antipode."""
def mul(X,Y,p): return [[(X[0][0]*Y[0][0]+X[0][1]*Y[1][0])%p,(X[0][0]*Y[0][1]+X[0][1]*Y[1][1])%p],[(X[1][0]*Y[0][0]+X[1][1]*Y[1][0])%p,(X[1][0]*Y[0][1]+X[1][1]*Y[1][1])%p]]
P=[p for p in range(2,60) if all(p%d for d in range(2,p))]
passing=[]
for p in P:
    inert=all((x*x-x-1)%p for x in range(p))
    I=[[1,0],[0,1]];A=[[0,1],[1,1]];X=A;r=1
    while X!=I: X=mul(X,A,p);r+=1
    Y=I
    for _ in range(r//2): Y=mul(Y,A,p)
    anti = r%2==0 and Y==[[p-1,0],[0,p-1]] and p!=2
    if inert and anti: passing.append(p)
    if p in (2,3,7): print("p",p,"inert",inert,"order",r,"antipode",anti)
print("primes",len(P),"passing",passing)
import math
phi=(1+5**.5)/2
print("det -1, tr 1: rho",(1+5**.5)/2,"; det +1, tr 3: rho",(3+5**.5)/2,"phi^2",phi**2)
