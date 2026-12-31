"""Exact boundary compression for modular difference constraints."""
from itertools import product
from random import Random
def compress(n, edges, boundary, m):
    adj=[[] for _ in range(n)]
    for u,v,d in edges:
        adj[u].append((v,d));adj[v].append((u,-d))
    val={};root={};groups={}
    for s in range(n):
        if s in val:continue
        val[s]=0;root[s]=s;stack=[s]
        while stack:
            u=stack.pop()
            for v,d in adj[u]:
                q=(val[u]+d)%m
                if v in val:
                    if val[v]!=q:return None
                else:val[v]=q;root[v]=s;stack.append(v)
    for b in boundary:groups.setdefault(root[b],[]).append(b)
    return [(g[0],b,(val[b]-val[g[0]])%m) for g in groups.values() for b in g[1:]]
def test():
    rng=Random(42);cases=0;assignments=0
    for m in (2,3,9):
        for k in range(40):
            n=5 if m<9 else 4
            edges=[(rng.randrange(n),rng.randrange(n),rng.randrange(m)) for _ in range(k%7)]
            B=sorted(rng.sample(range(n),k%(n+1)))
            c=compress(n,edges,B,m)
            actual={tuple(x[b] for b in B) for x in product(range(m),repeat=n) if all((x[v]-x[u])%m==d for u,v,d in edges)}
            predicted=set() if c is None else {y for y in product(range(m),repeat=len(B)) if all((y[B.index(v)]-y[B.index(u)])%m==d for u,v,d in c)}
            if actual!=predicted:raise RuntimeError((m,k,edges,B))
            cases+=1;assignments+=m**n
    print(f'PASS {cases} exact projection cases; {assignments} full assignments enumerated')
    e=[(i,i+1,1) for i in range(10000)]
    c=compress(10001,e,[0,10000],9)
    if c!=[(0,10000,1)]:raise RuntimeError(c)
    print('PASS 10000 edges compressed to one boundary relation')
if __name__=='__main__':test()
