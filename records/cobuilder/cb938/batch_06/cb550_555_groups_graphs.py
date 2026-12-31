"""Independent checks for CB550 (group <A,P> mod 3^k, word-count fibers), CB552-CB555 (graph secrecy censuses)."""
import collections, itertools, math
def mul(X,Y,m): return ((X[0]*Y[0]+X[1]*Y[2])%m,(X[0]*Y[1]+X[1]*Y[3])%m,(X[2]*Y[0]+X[3]*Y[2])%m,(X[2]*Y[1]+X[3]*Y[3])%m)
A=(0,1,1,1); P=(2,1,1,1); I=(1,0,0,1)
for k in range(1,5):
    m=3**k; seen={I}; Q=[I]
    for X in Q:
        for G in (A,P):
            Y=mul(X,G,m)
            if Y not in seen: seen.add(Y); Q.append(Y)
    dets=collections.Counter((X[0]*X[3]-X[1]*X[2])%m for X in seen) if k==2 else None
    print('CB550 k',k,'|G|',len(seen),'16*27^(k-1)',16*27**(k-1),'dets mod 9' if dets else '',dict(dets) if dets else '')
print('AP != PA', mul(A,P,9)!=mul(P,A,9), 'P = J A^2 J with J=[[0,1],[1,0]]', mul(mul((0,1,1,0),mul(A,A,100),100),(0,1,1,0),100)==P)
d={I:1}; rows=[]
for t in range(1,25):
    e=collections.Counter()
    for X,c in d.items():
        e[mul(X,A,9)]+=c; e[mul(X,P,9)]+=c
    d=e; assert sum(d.values())==2**t
    if t in (1,2,4,8,12,16,20,24): rows.append((t,len(d),max(d.values())))
print('CB550 words',rows,'min-entropy t=24',24-math.log2(rows[-1][2]))
# sl2(F3) span of (U-I)/3,(V-I)/3,(W-I)/3
def mpow(X,n,m):
    R=I
    for _ in range(n): R=mul(R,X,m)
    return R
U=mpow(A,8,10**9); V=mpow(P,4,10**9)
# W = A V A^-1 over integers: A^-1 = [[-1,1],[1,0]]
Ainv=(-1,1,1,0)
def imul(X,Y): return (X[0]*Y[0]+X[1]*Y[2],X[0]*Y[1]+X[1]*Y[3],X[2]*Y[0]+X[3]*Y[2],X[2]*Y[1]+X[3]*Y[3])
W=imul(imul(A,V),Ainv)
gens=[tuple(((x-i)//3)%3 for x,i in zip(M,I)) for M in (U,V,W)]
span={tuple((a*g[0]+b*h[0]+c*l[0])%3 for g,h,l in [(gens[0][i:],gens[1][i:],gens[2][i:]) for i in range(4)]) for a in range(3) for b in range(3) for c in range(3)}
print('CB550 (U-I)/3,(V-I)/3,(W-I)/3 mod 3',gens,'span size',len(span),'all trace 0',all((s[0]+s[3])%3==0 for s in span))
# graph helpers
def comps(n,E):
    p=list(range(n))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in E: p[f(a)]=f(b)
    return len({f(x) for x in range(n)}), f
# CB552
E5=[(0,1),(1,2),(2,3),(3,0),(0,2)]; q=3
con=dis=dists=0; ok=True
for mask in range(32):
    S=[E5[i] for i in range(5) if mask>>i&1]
    for a,b in itertools.combinations(range(4),2):
        c,f=comps(4,S); conn=f(a)==f(b)
        con+=conn; dis+=not conn
        fib=collections.defaultdict(collections.Counter)
        for z in itertools.product(range(q),repeat=4):
            fib[tuple((z[v]-z[u])%q for u,v in S)][(z[b]-z[a])%q]+=1
        for cnt in fib.values():
            dists+=1
            if conn: ok&= len(cnt)==1
            else: ok&= len(cnt)==q and len(set(cnt.values()))==1
print('CB552 cases',con+dis,'connected',con,'disconnected',dis,'distributions',dists,'all pass',ok)
# CB553/554 on K4
K4=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def r(mask):
    return 4-comps(4,[K4[i] for i in range(6) if mask>>i&1])[0]
for q in (3,9):
    fibers=0; ok=True; cls=collections.Counter(); indiv=0; indiv_pos=0
    Z=list(itertools.product(range(q),repeat=4))
    for O in range(64):
        Oe=[K4[i] for i in range(6) if O>>i&1]
        cO=4-r(O)
        for T in range(1,64):
            Te=[K4[i] for i in range(6) if T>>i&1]
            cU=4-r(O|T)
            fib=collections.defaultdict(collections.Counter)
            for z in Z:
                fib[tuple((z[v]-z[u])%q for u,v in Oe)][tuple((z[v]-z[u])%q for u,v in Te)]+=1
            for cnt in fib.values():
                fibers+=1
                ok&= len(cnt)==q**(cO-cU) and set(cnt.values())=={q**cU}
            I_=r(T)+r(O)-r(O|T); Hc=cO-cU
            cls['zeroI' if I_==0 else ('posI_posH' if Hc>0 else 'posI_zeroH')]+=1
            if q==3:
                # every individual target edge concealed: each target edge joins distinct observed components
                if all(r(O|(1<<i))==r(O)+1 for i in range(6) if T>>i&1):
                    indiv+=1; indiv_pos+= I_>0
    print('CB553 q',q,'fibers',fibers,'all pass',ok,dict(cls), 'individually concealed' if q==3 else '', (indiv,indiv_pos) if q==3 else '')
# CB554 synergy
R=[r(x) for x in range(64)]
h=collections.Counter()
for A_ in range(64):
    for B_ in range(64):
        for T in range(1,64):
            f=lambda O:R[T]+R[O]-R[T|O]
            h[f(A_|B_)-f(A_)-f(B_)]+=1
sub=sum(1 for a in range(64) for b in range(64) if R[a]+R[b]<R[a|b]+R[a&b])
coal=collections.Counter()
for a,b,c in itertools.product(range(64),repeat=3):
    best=None
    for size,combos in ((1,[(a,),(b,),(c,)]),(2,[(a,b),(a,c),(b,c)]),(3,[(a,b,c)])):
        if any(R[ (sum(x)|0) and 0 or 0]==-1 for x in []): pass
        for cmb in combos:
            u=0
            for x in cmb: u|=x
            if R[u|1]==R[u]: best=size; break
        if best: break
    coal[best or 'inaccessible']+=1
print('CB554 synergy hist',dict(sorted(h.items())),'total',sum(h.values()),'submodularity failures',sub,'coalitions target 01',dict(coal))
