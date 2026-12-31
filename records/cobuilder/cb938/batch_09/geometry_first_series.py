# Independent recompute for Geometry-first III (partition counts), V (interoperability), XXIII (graphs), XXVII (path locator).
import json,sys
from collections import deque
from itertools import combinations
out={}
# ---------- III: partition counts on the CB486 graphs (graphs dumped from the CB486 generator)
G=json.load(open(sys.argv[1]))
res={}
for name in ('penrose','square'):
    g=G[name]; n=g['n']; E=g['edges']; xy=g['xy']
    order=sorted(range(n),key=lambda i:(xy[i][0],xy[i][1]))  # Python sort is stable
    rank={v:r for r,v in enumerate(order)}
    rows=[]
    for k in (2,4,8,16):
        blk=[rank[v]*k//n for v in range(n)]
        par=list(range(n))
        def f(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        inte=[e for e in E if blk[e[0]]==blk[e[1]]]; cross=len(E)-len(inte)
        for a,b in inte: par[f(a)]=f(b)
        C=len({f(v) for v in range(n)})
        rows.append([k,cross,C,len(inte)-n+C,cross-C+1, (len(inte)-n+C)+(cross-C+1)==len(E)-n+1])
    res[name]=rows
out['III']=res
# ---------- V: interoperability on the canonical orbit
q=9; S=[(2,5)]
while True:
    a,b=S[-1]; nx=(b,(a+b)%q)
    if nx==S[0]: break
    S.append(nx)
U=[1,2,4,5,7,8]
ch={
 'native':lambda a,b:(a,b),
 'doubling':lambda a,b:(2*a%9,2*b%9),
 'projective':lambda a,b:min(((u*a)%9,(u*b)%9) for u in U),
 'antipodal':lambda a,b:min((a,b),((-a)%9,(-b)%9)),
 'norm':lambda a,b:(a*a+a*b-b*b)%9,
 'square':lambda a,b:((a*a+b*b)%9,(2*a*b+b*b)%9),
 'orientation':lambda a,b:(a%3) if a%3 else (b%3),
 'mod3':lambda a,b:(a%3,b%3),
 'shifted':lambda a,b:(((a+1)**2+b*b)%9,(2*(a+1)*b+b*b)%9)}
names=list(ch)
arm={}
for c in names:
    cnts=[len({ch[c](*S[(p+o)%24]) for o in (0,5,18,8,12)}) for p in range(24)]
    arm[c]={str(v):cnts.count(v) for v in sorted(set(cnts))}
out['V_arm_counts']=arm
out['V_image_sizes']=[len({ch[c](*x) for x in S}) for c in names]
tr=[]
for c1 in names:
    for c2 in names:
        m={}
        for x in S: m.setdefault(ch[c1](*x),set()).add(ch[c2](*x))
        if all(len(v)==1 for v in m.values()): tr.append((c1,c2))
out['V_transfers_total']=len(tr)
out['V_transfers_by_source']={c:[t for s,t in tr if s==c] for c in names}
out['V_orientation_plus_square_injective']=len({(ch['orientation'](*x),ch['square'](*x)) for x in S})
# ---------- XXIII: six 48-vertex graphs
def profile(n,adj):
    def ecc_all(dead):
        D=0
        alive=[v for v in range(n) if v not in dead]
        for s in alive:
            dist={s:0}; dq=deque([s])
            while dq:
                u=dq.popleft()
                for w in adj[u]:
                    if w not in dead and w not in dist: dist[w]=dist[u]+1; dq.append(w)
            if len(dist)<len(alive): return None
            D=max(D,max(dist.values()))
        return D
    intact=ecc_all(set()); worst=0; disc=0; cases=0
    for d in [ (v,) for v in range(n)]+list(combinations(range(n),2)):
        cases+=1; r=ecc_all(set(d))
        if r is None: disc+=1
        else: worst=max(worst,r)
    return intact,worst,disc,cases
def mk(n,edges):
    adj=[set() for _ in range(n)]
    for a,b in edges:
        assert a!=b; adj[a].add(b); adj[b].add(a)
    assert sum(len(x) for x in adj)==2*len(edges)
    return [sorted(x) for x in adj],len(edges),all(len(x)==3 for x in adj)
def gp(m,k): return [(i,(i+1)%m) for i in range(m)]+[(i,m+i) for i in range(m)]+[(m+i,m+(i+k)%m) for i in range(m)]
graphs={}
graphs['circular_H(3,48)']=(48,[(i,(i+1)%48) for i in range(48)]+[(i,i+24) for i in range(24)])
graphs['G(24,5)']=(48,gp(24,5)); graphs['G(24,4)']=(48,gp(24,4))
for (m,k) in ((6,2),(12,3),(12,2)): graphs[f'G({m},{k})']=(2*m,gp(m,k))
T=lambda i,j:3*(i%16)+j
te=[(T(i,0),T(i,1)) for i in range(16)]+[(T(i,1),T(i,2)) for i in range(16)]+[(T(i,0),T(i,2)) for i in range(16)]
te+=[(T(i,0),T(i+1,1)) for i in range(16)]+[(T(i,2),T(i+8,2)) for i in range(8)]
graphs['triangle_expansion']=(48,te)
# projective: P^1(F23) points 0..22 and 23=inf
p=23; INF=23
def mob(a,b,c,d,x):
    if x==INF: return INF if c==0 else a*pow(c,-1,p)%p
    den=(c*x+d)%p
    if den==0: return INF
    return (a*x+b)*pow(den,-1,p)%p
g=lambda x:mob(0,p-1,1,0,x)
# lexicographic search for h=(a,b,c,d=1)
hsel=None
for a in range(23):
    for b in range(23):
        for c in range(1,23):
            if (a*1-b*c)%p==0: continue
            if all(mob(a,b,c,1,x)!=x and mob(a,b,c,1,x)!=g(x) for x in range(24)):
                hsel=(a,b,c,1); break
        if hsel: break
    if hsel: break
out['XXIII_projective_first_h']=hsel
h=lambda x:mob(*hsel,x)
pe=[]
for x in range(24): pe+= [(x,24+x),(x,24+g(x)),(x,24+h(x))]
graphs['projective']=(48,pe)
prof={}
for nm,(n,e) in graphs.items():
    adj,ne,cub=mk(n,e); prof[nm]=dict(edges=ne,cubic=cub,profile=profile(n,adj))
out['XXIII']=prof
# ---------- XXVII: path locator
pr={}
for n in (9,27,81,243):
    edges=[('s1',i) for i in range(n-1)]+[('s2',i) for i in range(n-2)]
    R=n-2
    def sig(e):
        v=[0]*R; t,j=e
        if t=='s1':
            if j-1>=0: v[j-1]+=1
            if j<R: v[j]+=1
        else: v[j]-=1
        nz=[x for x in v if x]; s=1 if nz[0]>0 else -1
        return tuple(s*x for x in v)
    sg=[sig(e) for e in edges]
    pr[n]=[sum(1 for x in sg if sg.count(x)==1),len(edges)]
out['XXVII_path_unique_over_edges']=pr
print(json.dumps(out))
