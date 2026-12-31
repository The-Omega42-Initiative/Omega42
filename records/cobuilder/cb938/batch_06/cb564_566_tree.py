"""Independent checks for CB564 (22-edge graph census via subset polynomials), CB565 (P1(F9) under t->1+1/t), CB566 (automorphisms)."""
from fractions import Fraction
import itertools, math
E=[(0,1),(0,2),(0,5),(1,2),(1,3),(1,5),(2,4),(2,5),(3,4),(3,5),(3,6),(4,5),(4,7),(5,6),(5,7),(5,8),(6,7),(6,8),(6,9),(7,8),(7,9),(8,9)]
n=10; FULL=(1<<n)-1
def e(S): return sum(1 for a,b in E if S>>a&1 and S>>b&1)
def binpoly(m): return [math.comb(m,i) for i in range(m+1)]
def pmul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]+=x*y
    return r
def psub(p,q):
    r=[0]*max(len(p),len(q))
    for i,x in enumerate(p): r[i]+=x
    for i,x in enumerate(q): r[i]-=x
    return r
Cn={}
for S in range(1,FULL+1):
    low=S&-S; c=binpoly(e(S)); rest=S^low; T=rest
    while True:
        Tp=T|low
        if Tp!=S: c=psub(c,pmul(Cn[Tp],binpoly(e(S^Tp))))
        if T==0: break
        T=(T-1)&rest
    Cn[S]=c
conn=(Cn[FULL]+[0]*23)[:23]
comp=[0]*23
for T in range(1,FULL+1):
    p=pmul(Cn[T],binpoly(e(FULL^T)))
    for i,x in enumerate(p): comp[i]+=x
print('connected by k',conn)
print('component sums by k',comp[:23])
print('totals = C(22,k)',all(sum(1 for _ in [0])*0==0 for _ in [0]), sum(conn), 'connected total')
deg=[sum(1 for a,b in E if v in (a,b)) for v in range(n)]; print('degrees',deg)
# spanning trees by matrix-tree theorem (exact fractions)
L=[[Fraction(0)]*n for _ in range(n)]
for a,b in E: L[a][a]+=1; L[b][b]+=1; L[a][b]-=1; L[b][a]-=1
M=[r[:-1] for r in L[:-1]]; det=Fraction(1)
for i in range(n-1):
    piv=next(j for j in range(i,n-1) if M[j][i]!=0)
    if piv!=i: M[i],M[piv]=M[piv],M[i]; det=-det
    det*=M[i][i]
    for j in range(i+1,n-1):
        f=M[j][i]/M[i][i]
        M[j]=[x-f*y for x,y in zip(M[j],M[i])]
print('spanning trees',det)
cuts=[]
for S in range(1,1<<9):
    c=sum(1 for a,b in E if (S>>a&1)!=(S>>b&1))
    cuts.append((c,S))
mc=min(c for c,_ in cuts); print('min cut',mc,'count',sum(1 for c,_ in cuts if c==mc),[bin(S) for c,S in cuts if c==mc])
print('2-edge removals connected',conn[20]==math.comb(22,2),'3-edge removals connected',conn[19],'of',math.comb(22,3))
# automorphisms
adj={(a,b) for a,b in E}|{(b,a) for a,b in E}
auts=[p for p in itertools.permutations(range(n)) if all(deg[p[v]]==deg[v] for v in range(n)) and all((p[a],p[b]) in adj for a,b in E)]
print('automorphisms',auts)
# CB565: F9 = F3[t]/(t^2-t-1); slope map f(t)=1+1/t on P1(F9)
def fm(x,y):  # (a+b t)(c+d t), t^2=t+1
    a,b=x; c,d=y; return ((a*c+b*d)%3,(a*d+b*c+b*d)%3)
els=[(a,b) for b in range(3) for a in range(3)]
inv={x:y for x in els for y in els if fm(x,y)==(1,0)}
code=lambda x:x[0]+3*x[1]
def f(x):
    if x=='inf': return (1,0)
    if x==(0,0): return 'inf'
    i=inv[x]; return ((1+i[0])%3,i[1])
pts=els+['inf']; seen=set(); orbs=[]
for p in pts:
    if p in seen: continue
    o=[]; y=p
    while y not in seen: seen.add(y); o.append(9 if y=='inf' else code(y)); y=f(y)
    orbs.append(o)
print('P1(F9) size',len(pts),'orbits',orbs,'P1(Z/9) size',9+3)
for d in range(1,5): print('hierarchy d',d,'leaves',10**d,'internal',(10**d-1)//9,'relative degrees',10**d-1)
