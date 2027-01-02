"""Adaptive sampling and one substitution. Run beside observer.py."""
from observer import R,pattern,check
from itertools import combinations
from functools import lru_cache
rows=sorted(set(map(pattern,R.values())))
check(len(rows)==81)
@lru_cache(None)
def part(G,times):
    # all data on the branch agree up to the last selected reading
    d={}
    for i in G:
        row=rows[i]
        new=next((t for t in times[:-1] if row[t]==row[times[-1]]),-1)
        d.setdefault(new,[]).append(i)
    return tuple(sorted((tuple(g) for g in d.values()),key=len,reverse=True))
@lru_cache(None)
def cap(n,r):
    if not r:return 1
    return n*cap(n,r-1)+cap(n+1,r-1)
def solve(G,times,n,stop):
    if len(G)==1:return G[0]
    r=n-len(times)
    if not r:return None
    if len(G)>cap(len(set(rows[G[0]][t] for t in times)),r):return None
    for t in range(times[-1]+1,stop+1):
        H=part(G,times+(t,))
        children=[]
        for g in H:
            node=solve(g,times+(t,),n,stop)
            if node is None:break
            children.append(node)
        else:return t,children
def verify(node,G,times):
    if type(node)==int:
        check(G==(node,));return len(times)
    t,children=node
    check(times[-1]<t<=23)
    H=part(G,times+(t,))
    check(len(H)==len(children))
    return max(verify(child,g,times+(t,)) for g,child in zip(H,children))
G=tuple(range(81))
for n in range(5,9):
    ans=solve(G,(0,),n,23)
    print('adaptive',n, None if ans is None else verify(ans,G,(0,)),flush=True)
    if ans is not None:break
    part.cache_clear()
def collision(n):
    for i,j in combinations(range(n),2):
        seen={}
        for idx,row in enumerate(rows):
            key=pattern(row[t] for t in range(n) if t!=i and t!=j)
            if key in seen:return i,j,seen[key],idx
            seen[key]=idx
for n in range(10,25):
    w=collision(n)
    print('one substitution',n,w)
    if w is None:break
check(n==22)
for stop in range(6,24):
    a=solve(G,(0,),7,stop)
    if a is not None:break
check(stop==20 and verify(a,G,(0,))==7)
print('7 observations, earliest final tick',stop)
# Independent single-substitution replay, including a mark formerly unused.
for n in (21,22):
    d={}; bad=0
    for j,row in enumerate(rows):
        for t in range(n):
            for c in range(9):
                y=pattern(row[:t]+(c,)+row[t+1:n])
                if d.setdefault(y,j)!=j:bad+=1
    check((bad==0)==(n==22))
    print('length',n,'distinct received patterns',len(d),'cross-class conflicts',bad)
# Example policy with equality answers, indexed by time of first match.
def export(node,G,times):
    if type(node)==int:return {'pattern':rows[node]}
    t,kids=node
    return {'read_tick':t,'answers':{str(next((j for j in times if rows[g[0]][j]==rows[g[0]][t]),'new')):export(child,g,times+(t,)) for g,child in zip(part(G,times+(t,)),kids)}}
if __name__=='__main__':
    import json
    from pathlib import Path
    Path(__file__).with_name('policy.json').write_text(json.dumps({'first_tick':0,'then':export(a,G,(0,))},indent=1)+'\n')
