# Independent min-cut optimum for the 16 CB-236 instances (instances dumped from the replay run).
import json, sys
from collections import deque
d=json.load(open(sys.argv[1]))
def mincut(n,es,h):
    S,T=n,n+1; cap=[dict() for _ in range(n+2)]
    def add(u,v,c):
        cap[u][v]=cap[u].get(v,0)+c; cap[v].setdefault(u,0)
    for i in range(n):
        c0=max(0,h[i]); c1=max(0,-h[i])   # label 1 = source side: cut S->i costs C(0)? choose convention below
        if c0: add(S,i,c0)   # i on sink side (label 0) cuts S->i, paying unary(0)
        if c1: add(i,T,c1)   # i on source side (label 1) cuts i->T, paying unary(1)
    for a,b in es: add(a,b,3); add(b,a,3)
    flow=0
    while True:
        par={S:None}; q=deque([S])
        while q and T not in par:
            u=q.popleft()
            for v,c in cap[u].items():
                if c>0 and v not in par: par[v]=u; q.append(v)
        if T not in par: break
        f=10**9; v=T
        while par[v] is not None: f=min(f,cap[par[v]][v]); v=par[v]
        v=T
        while par[v] is not None: u=par[v]; cap[u][v]-=f; cap[v][u]+=f; v=u
        flow+=f
    side=[1 if i in par else 0 for i in range(n)]
    E=sum(max(0,h[i]) if side[i]==0 else max(0,-h[i]) for i in range(n))+3*sum(side[a]!=side[b] for a,b in es)
    return flow,E
out=[mincut(x['n'],x['es'],x['h']) for x in d]
print('maxflow/energy per instance',out)
names=['Penrose302','Square302','Penrose779','Square779']
for g in range(4): print(names[g],[o[1] for o in out[4*g:4*g+4]])
