"""Second program for ChatGPT's 'The bit between us' (0abfc0d9), written from the text, and two further questions:
one reading missing or wrong, and talking directly instead of through a relay (CB-954). Needs numpy."""
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict
def histories(k,N):
    m=3**k; H=set()
    for u in range(m):
        if u%3:
            for a in range(m):
                for b in range(m):
                    x,y,w=a,b,[]
                    for _ in range(N): w.append(x); x,y=u*y%m,u*(x+y)%m
                    H.add(tuple(w))
    return sorted(H)
for k,N in ((1,24),(2,24),(3,16)):
    H=histories(k,N); L=defaultdict(set); R=defaultdict(set)
    for h in H: L[h[0::2]].add(h); R[h[1::2]].add(h)
    seen=set(); comp=Counter(); square=True
    for h in H:
        if h in seen: continue
        C={h}; go=[h]
        while go:
            x=go.pop()
            for y in L[x[0::2]]|R[x[1::2]]:
                if y not in C: C.add(y); go.append(y)
        seen|=C; comp[len(C)]+=1; l={x[0::2] for x in C}; r={x[1::2] for x in C}; square&=len(C)==len(l)*len(r)
    four=len({h[0:8:2] for h in H})==len(L) and len({h[1:8:2] for h in H})==len(R); three=len({h[0:6:2] for h in H})==len(L)
    apart=all(not any(h) or h[0]!=h[1] or h[2]!=h[3] for h in H)
    print('modulus',3**k,'histories',len(H),'reports per side',len(L),len(R),'parts by size',dict(comp),'each part is every pairing of its reports:',square,'| 4 private readings suffice:',four,'3:',three,'| aligned reports differ within two entries:',apart)
# one reading missing or wrong: how many of one's own readings keep every private report apart?
for k in (2,3):
    H=histories(k,40); res={}
    for side in (0,1):
        for n in range(4,20):
            W=sorted({h[side:2*n:2] for h in H}); 
            if len(W)!=len({h[side::2] for h in H}): continue
            # minimum distance: linear in the state for a fixed law, not across laws, so compare all (k=2) or through shared deletions
            def apart(e):
                for D in combinations(range(n),e):
                    if len({tuple(x for i,x in enumerate(w) if i not in D) for w in W})<len(W): return False
                return True
            def skip():
                S={}
                for w in W:
                    for i in range(n):
                        if S.setdefault(w[:i]+w[i+1:],w)!=w: return False
                return True
            if (side,'one missing, place known') not in res and apart(1): res[side,'one missing, place known']=n
            if (side,'one wrong, place unknown') not in res and apart(2): res[side,'one wrong, place unknown']=n
            if (side,'one skipped, place unknown') not in res and skip(): res[side,'one skipped, place unknown']=n
            if sum(s==side for s,_ in res)==3: break
    print('modulus',3**k,'own readings needed (0 even, 1 odd):',res)
# yes/no shutters
H=np.array(histories(2,24)); masks=np.arange(256); val=np.zeros((256,9),int)
for j in range(1,9): val[:,j]=masks>>(j-1)&1
for N in range(11,25):
    ids=[]
    for side in (0,1):
        T=np.arange(side,N,2); ids.append([np.unique(val[s][H[:,T]]@(1<<np.arange(len(T))),return_inverse=True)[1] for s in masks])
    deg=[[int(np.bincount(x).max()) for x in s] for s in ids]; good=0; best=(999,)
    for e in masks:
        for o in masks:
            j=ids[0][e]*500+ids[1][o]; j=np.sort(j)
            if (j[1:]!=j[:-1]).all():
                good+=1; best=min(best,(max(deg[0][e],deg[1][o]),e,o))
    name=lambda s:[j for j in range(1,9) if s>>(j-1)&1]
    print('ticks',N,'working pairs',good,'fewest messages',best[0] if good else None,(name(best[1]),name(best[2])) if good else '',flush=True)
