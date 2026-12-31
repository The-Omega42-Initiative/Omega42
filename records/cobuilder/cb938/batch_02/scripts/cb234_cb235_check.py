# Independent: CB-234 orbit parity and exact fixed-profile minima; CB-235 exact plane transfer values.
import itertools
from collections import Counter
for k in range(1,6):
    m=3**k; seen=bytearray(m*m); h=Counter()
    for s in range(m*m):
        if seen[s]: continue
        a,b=divmod(s,m); x=(a,b); L=0
        while True:
            seen[x[0]*m+x[1]]=1; x=(x[1],(x[0]+x[1])%m); L+=1
            if x==(a,b): break
        h[L]+=1
    C=sum(v for L,v in h.items() if L>1)
    print('k',k,'cycles',dict(sorted(h.items())),'C_k',C,'=(3^k-1)/2',(m-1)//2,'extra dims',0 if C%2==0 else 2)
P=[[-2,0,2],[-2,1,1],[-2,2,0],[-1,-1,2]]
lab=[[0,1,1],[3,2,2],[3,2,2]]
print('profile counts in 3x3x3',[9*0+3*sum(r.count(i) for r in lab) for i in range(4)])
def S(u,a):
    for _ in range(a%3): u=[u[2],u[0],u[1]]
    return u
def c(u,v,a): return sum((x-y)**2 for x,y in zip(v,S(u,a)))//2
U=lambda x,y:P[lab[y%3][x%3]]
hc=[[[c(U(x,y),U(x+1,y),a) for a in range(3)] for x in range(3)] for y in range(3)]
vc=[[[c(U(x,y),U(x,y+1),a) for a in range(3)] for x in range(3)] for y in range(3)]
pref=sum(min(t) for r in hc+vc for t in r)
gaps=min(sorted(t)[1]-sorted(t)[0] for r in hc+vc for t in r)
print('plane preferred edge energy',pref,'(x3 layers =',3*pref,') min gap',gaps)
trip=list(itertools.product(range(3),repeat=3))
def plane_min(K):
    T=[{} for _ in range(3)]
    for y in range(3):
        for H0 in trip:
            for H1 in trip:
                best=None
                for V in trip:
                    e=sum(vc[y][x][V[x]] for x in range(3))
                    e+=K*sum((H0[x]+V[(x+1)%3]-H1[x]-V[x])%3!=0 for x in range(3))
                    if best is None or e<best: best=e
                T[y][(H0,H1)]=best
    hcost=[{H:sum(hc[y][x][H[x]] for x in range(3)) for H in trip} for y in range(3)]
    return min(hcost[0][a]+hcost[1][b]+hcost[2][d]+T[0][(a,b)]+T[1][(b,d)]+T[2][(d,a)] for a in trip for b in trip for d in trip)
res={}
for K in (0,0.5,1,2,3,4,8):
    res[K]=3*plane_min(K)
print('3x exact plane minimum (= 3D optimum for z-repeated profiles)',res,'formula min(36+12K,72)',{K:min(36+12*K,72) for K in res})
# flat plane: closed cochains = d theta + holonomies; min edge cost
best=None; deg=0
for th in itertools.product(range(3),repeat=8):
    t=(0,)+th
    T=lambda x,y:t[(y%3)*3+(x%3)]
    for hx in range(3):
        for hy in range(3):
            e=0
            for y in range(3):
                for x in range(3):
                    ah=(T(x+1,y)-T(x,y)+(hx if x==2 else 0))%3
                    av=(T(x,y+1)-T(x,y)+(hy if y==2 else 0))%3
                    e+=hc[y][x][ah]+vc[y][x][av]
            if best is None or e<best: best,deg=e,1
            elif e==best: deg+=1
print('flat plane candidates',3**8*9,'min',best,'degeneracy',deg)
