"""Decode every state for every observer from the stored label grids (row a, column b). Written apart from the search."""
import os
H=os.path.dirname(os.path.abspath(__file__))
for m,K in ((15,19),(27,32)):
    g=[list(map(int,l.split())) for l in open(os.path.join(H,'code_%d_%d.txt'%(m,K)))]
    assert len(g)==m and all(len(r)==m for r in g) and len({x for r in g for x in r})==K
    n=0
    for see in (lambda a,b:a, lambda a,b:b, lambda a,b:(a+b)%m, lambda a,b:(a+2*b)%m):
        book={}
        for a in range(m):
            for b in range(m):
                key=(see(a,b),g[a][b]); assert key not in book, (m,a,b); book[key]=(a,b); n+=1
    bad=[row[:] for row in g]; bad[0][1]=bad[0][0]   # negative control: observer 0 reads a = 0 in both states
    assert len({(a,bad[a][b]) for a in range(m) for b in range(m)})<m*m
    print('modulus',m,'labels',K,'unique decodings',n,'largest class',max(sum(r.count(k) for r in g) for k in range(K)),'control fails as it must')
