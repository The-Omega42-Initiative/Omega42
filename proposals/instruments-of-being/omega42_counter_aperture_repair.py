from itertools import product
def partitions(p=(0,),m=0):
    if len(p)==9:
        if m==6: yield p
        return
    for j in range(min(6,m+1)+1):
        yield from partitions(p+(j,),max(m,j))
def trace(a,b):
    out=[]
    for _ in range(24):
        out.append(a); a,b=b,(a+b)%9
    return out
S=[trace(a,b) for a,b in product(range(9),repeat=2)]
Q=(0,0,1,1,2,3,4,5,6)
for p in partitions():
    if p[3]!=p[6]: continue
    groups={}
    for s in S: groups.setdefault(tuple(p[x] for x in s),[]).append(s)
    assert all(len({(Q[s[0]],Q[s[1]]) for s in g})==len(g) for g in groups.values())
    for g in groups.values():
        if len(g)==2:
            assert any(len({Q[s[t]] for s in g})==2 for t in range(24))
        if len(g)==9:
            assert all(len({Q[s[t]] for s in g})==3 for t in range(24))
print("PASS")
