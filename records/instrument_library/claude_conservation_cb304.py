# CB-304 (Claude). python3 claude_conservation_cb304.py   (50 runs x 5000 steps; about a minute)
# Conservation under reciprocal geometry: D_ij^2 is invariant exactly while i, j stay twins in every active geometry.
import random, itertools
E=[(a,b) for a in range(3) for b in range(3)]; code={e:i for i,e in enumerate(E)}
def mul(x,y): a,b=E[x];c,d=E[y]; return code[((a*c+b*d)%3,(a*d+b*c+b*d)%3)]
def add(x,y): a,b=E[x];c,d=E[y]; return code[((a+c)%3,(b+d)%3)]
def neg(x): a,b=E[x]; return code[((-a)%3,(-b)%3)]
ONE=code[(1,0)]
def bip(A): return [[int((i in A)!=(j in A)) for j in range(6)] for i in range(6)]
G=[bip({0,1,2}),bip({0,1,3})]
def step(p,x,g):
    y=[]
    for i in range(6):
        S=0
        for j in range(6):
            if G[g][i][j]: S=add(S,x[j])
        y.append(add(p[i],mul(x[i],add(ONE,S))))
    s=0
    for v in y: s=add(s,v)
    return x,y,(g^1 if s==0 else g)
def D(p,x,i,j): return add(mul(p[i],x[j]),neg(mul(p[j],x[i])))
sq=lambda v:mul(v,v)
random.seed(5); res={}
for trial in range(50):
    p=[random.randrange(9) for _ in range(6)]; x=[random.randrange(9) for _ in range(6)]; g=0; sw=0
    init={pr:sq(D(p,x,*pr)) for pr in itertools.combinations(range(6),2)}
    keep={pr:True for pr in init}
    for t in range(5000):
        p,x,g2=step(p,x,g); sw+=(g2!=g); g=g2
        for pr in init:
            if sq(D(p,x,*pr))!=init[pr]: keep[pr]=False
    for pr,k in keep.items(): res.setdefault(pr,[]).append(k)
both={(0,1),(0,2),(1,2),(3,4),(3,5),(4,5)}; tw0={(0,1),(0,2),(1,2),(3,4),(3,5),(4,5)}; tw1={(0,1),(0,3),(1,3),(2,4),(2,5),(4,5)}
for pr,v in sorted(res.items()):
    tag='twins in both' if pr in tw0 and pr in tw1 else 'twins in one' if pr in tw0|tw1 else 'never twins'
    print(pr, tag.ljust(14), 'conserved in', sum(v),'/ 50 runs of 5000 steps')
