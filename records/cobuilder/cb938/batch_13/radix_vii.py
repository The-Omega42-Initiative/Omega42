# Independent: native dimensionless counts at depth 2 and cycle Laplacian gap table.
import math
m=9; states=[(a,b) for a in range(m) for b in range(m)]
prim=sum(1 for a,b in states if a%3 or b%3)
print("primitive fraction",prim,"/81 =",prim/81,"8/9=",8/9)
red=sum(1 for a in range(3) for b in range(3) if (a,b)!=(0,0)); print("reduced nonzero",red,"/81")
def A(x): return (x[1],(x[0]+x[1])%m)
still=sum(1 for x in states if A(x)==x); print("still",still,"/81")
def period(x,mod):
    y=A(x) if mod==9 else (x[1],(x[0]+x[1])%3); n=1
    while y!=x:
        y=(y[1],(y[0]+y[1])%mod); n+=1
    return n
print("period ratio (primitive mod9 / mod3):",period((0,1),9)/period((0,1),3))
# antipode fraction: fraction of the period at which -I appears
x=(0,1); n=0
while True:
    x=A(x); n+=1
    if x==(0,m-1): break
print("antipode at",n,"of",period((0,1),9),"=",n/period((0,1),9))
gap=lambda n: 4*math.sin(math.pi/n)**2
for k in range(1,6):
    n=8*3**(k-1); print(n,repr(gap(n)),repr(n*n*gap(n)),repr(gap(3*n)/gap(n)))
print("limit 4pi^2",4*math.pi**2)
