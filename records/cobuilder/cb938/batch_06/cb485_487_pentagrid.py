"""Independent pentagrid (de Bruijn) construction for CB485-CB487, written from the stated rule:
five grids e_i=(cos 72i, sin 72i), offsets g=(.12,.23,.34,.45,-1.14), line indices -N..N,
rhombus at every crossing of lines j<l, vertex K_i=ceil(x.e_i+g_i) (crossing lines replaced by k, k+1),
kept if all |K_i|<=N, vertex key K-K_4. Syndromes from face incidence (faces form a cycle basis)."""
import math, collections, json
g=[.12,.23,.34,.45,-1.14]
E=[(math.cos(2*math.pi*i/5), math.sin(2*math.pi*i/5)) for i in range(5)]
def patch(N):
    V={}; edges={}; faces=[]; kinds=[0,0]; margin=1
    def vid(K):
        key=tuple(k-K[4] for k in K)
        return V.setdefault(key,len(V))
    for j in range(5):
        for l in range(j+1,5):
            det=E[j][0]*E[l][1]-E[j][1]*E[l][0]
            for kj in range(-N,N+1):
                for kl in range(-N,N+1):
                    u=kj-g[j]; v=kl-g[l]
                    x=(u*E[l][1]-v*E[j][1])/det; y=(E[j][0]*v-E[l][0]*u)/det
                    raw=[x*e[0]+y*e[1]+g[i] for i,e in enumerate(E)]
                    K=[math.ceil(r) for r in raw]
                    for i in range(5):
                        if i not in (j,l): margin=min(margin,abs(raw[i]-round(raw[i])))
                    K[j]=kj; K[l]=kl
                    if any(abs(k)>N for k in K): continue
                    cyc=[]
                    for a,b in ((0,0),(1,0),(1,1),(0,1)):
                        Q=K[:]; Q[j]=kj+a; Q[l]=kl+b; cyc.append(vid(Q))
                    f=len(faces); inc=[]
                    for i in range(4):
                        a,b=cyc[i],cyc[(i+1)%4]
                        key=(min(a,b),max(a,b))
                        edges.setdefault(key,[]).append((f,1 if a<b else -1))
                    faces.append(cyc)
                    kinds[0 if (l-j) in (1,4) else 1]+=1
    return V,edges,faces,kinds,margin
def components(n,elist):
    p=list(range(n))
    def f(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for a,b in elist: p[f(a)]=f(b)
    return len({f(x) for x in range(n)})
res={}
for N in (2,3,4,5,8):
    V,edges,faces,kinds,margin=patch(N)
    nV,nE,nF=len(V),len(edges),len(faces)
    c=components(nV,list(edges))
    maxinc=max(len(x) for x in edges.values())
    # single-fault syndrome census mod 9: syndrome of (e,val) = val * signed face incidence
    syn=collections.Counter(); keys=[]
    for e,inc in edges.items():
        for val in range(1,9):
            s=tuple(sorted((f,(val*sg)%9) for f,sg in inc))
            syn[s]+=1; keys.append(s)
    unique=sum(1 for s in keys if s and syn[s]==1); amb=sum(1 for s in keys if s and syn[s]>1); inv=sum(1 for s in keys if not s)
    res[N]=dict(V=nV,E=nE,F=nF,thick_thin=kinds,components=c,euler=nV-nE+nF,cycle_rank=nE-nV+1,
                max_faces_per_edge=maxinc,edges_without_face=sum(1 for x in edges.values() if not x),
                margin=margin,faults=len(keys),unique=unique,ambiguous=amb,invisible=inv)
# square control: 302 vertices, width ceil(sqrt(302))=18, row-major
n=302;w=math.ceil(math.sqrt(n));sq=[]
for i in range(n):
    r,cc=divmod(i,w)
    if cc+1<w and i+1<n: sq.append((i,i+1))
    if i+w<n: sq.append((i,i+w))
sqfaces=[]
for i in range(n):
    r,cc=divmod(i,w)
    if cc+1<w and i+w+1<n: sqfaces.append((i,i+1,i+w+1,i+w))
inc=collections.defaultdict(list)
for fi,cyc in enumerate(sqfaces):
    for k in range(4):
        a,b=cyc[k],cyc[(k+1)%4]; inc[(min(a,b),max(a,b))].append((fi,1 if a<b else -1))
syn=collections.Counter(); keys=[]
for e in sq:
    for val in range(1,9):
        s=tuple(sorted((f,(val*sg)%9) for f,sg in inc[e])); syn[s]+=1; keys.append(s)
res['square']=dict(V=n,E=len(sq),F=len(sqfaces),cycle_rank=len(sq)-n+1,components=components(n,sq),faults=len(keys),
    unique=sum(1 for s in keys if s and syn[s]==1),ambiguous=sum(1 for s in keys if s and syn[s]>1),invisible=sum(1 for s in keys if not s))
print(json.dumps(res,indent=1))
