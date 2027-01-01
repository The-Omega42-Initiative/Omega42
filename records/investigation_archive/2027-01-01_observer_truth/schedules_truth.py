"""Exact schedule optimum. Each bit represents a cross-law pair to separate."""
from observer import R,U,pattern,combinations,gcd,check
def search(units,primitive):
    rows=sorted({(u,pattern(r)) for (u,s),r in R.items() if u in units and s!=(0,0) and (not primitive or gcd(*s,9)==1)})
    pairs=[(x,y) for (u,x),(v,y) in combinations(rows,2) if u!=v]
    total=(1<<len(pairs))-1
    masks={(a,b):sum(1<<i for i,(x,y) in enumerate(pairs) if (x[a]==x[b])!=(y[a]==y[b])) for a,b in combinations(range(24),2)}
    def test(ts):
        seen=0
        for p in combinations(ts,2): seen |= masks[p]
        return seen==total
    for size in range(2,11):
        for last in range(size-1,24):
            for mid in combinations(range(1,last),size-2):
                ts=(0,)+mid+(last,)
                if test(ts):
                    print(len(rows),len(pairs),ts)
                    check(all(pattern([x[i] for i in ts])!=pattern([y[i] for i in ts]) for x,y in pairs))
                    return ts
if __name__=='__main__':
    search((1,8),False)
    search(U,True)

def quotient(times):
    groups={}
    for k,r in R.items():
        groups.setdefault(pattern(r[i] for i in times),set()).add(k)
    return {frozenset(g) for g in groups.values()}
if __name__=='__main__':
    full=quotient(range(24))
    check(quotient(range(10))==full==quotient((0,2,3,5,6,8,9,11)))
    check(len(full)==81 and all(len(g)==6 for g in full))
    for g in full:
        u,s=next(iter(g))
        d=gcd(*s,9)
        check(g=={(v,tuple(c*x%9 for x in s)) for v in U if (u-v)%(9//d)==0 for c in U})
    print('PASS 81 identical classes, six candidate pairs each')
