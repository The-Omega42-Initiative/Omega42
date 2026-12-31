# Independent: CB-207 Green kernel of (L+mu) on torus C_(4q) x C_q (stdlib Fourier sum);
# CB-208 tribonacci orbit lengths and T3^13 = 4I mod 9.
import math
def green(n1,n2,mu,x1,x2):
    s=0.0
    for a in range(n1):
        for b in range(n2):
            lam=2-2*math.cos(2*math.pi*a/n1)+2-2*math.cos(2*math.pi*b/n2)
            s+=math.cos(2*math.pi*(a*x1/n1+b*x2/n2))/(mu+lam)
    return s/(n1*n2)
def cyc(n,mu,x):
    return sum(math.cos(2*math.pi*a*x/n)/(mu+2-2*math.cos(2*math.pi*a/n)) for a in range(n))/n
for q in (3,9):
    for mu in (0.25,1.0,4.0):
        print('q',q,'mu',mu,'G0',round(green(4*q,q,mu,0,0),10),'G along 4q-axis d=1,2,4',[round(green(4*q,q,mu,d,0),10) for d in (1,2,4)],
              'G along q-axis d=1',round(green(4*q,q,mu,0,1),10),'cycle G0 G1',round(cyc(q,mu,0),10),round(cyc(q,mu,1),10),'rowsum*mu', round(mu*sum(green(4*q,q,mu,a,b) for a in range(4*q) for b in range(q)),12))
# tribonacci companion
def mat(M,N,m): return [[sum(M[i][k]*N[k][j] for k in range(3))%m for j in range(3)] for i in range(3)]
T=[[0,1,0],[0,0,1],[1,1,1]]
P=[[1,0,0],[0,1,0],[0,0,1]]
for _ in range(13): P=mat(P,T,9)
print('T3^13 mod 9',P)
for k in range(1,9):
    m=3**k; x=(0,0,1); y=x; L=0
    while True:
        y=(y[1],y[2],(y[0]+y[1]+y[2])%m); L+=1
        if y==x: break
    print('orbit depth',k,'length',L)
for q in (3,9,27):
    print('q',q,'vertices',4*q*q*13*q,'=52q^3',52*q**3,'diameter',2*q+q//2+(13*q)//2,'=9q-1',9*q-1)
