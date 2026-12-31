# Independent: CB-244 phase-pair fibre census; CB-245 fixed and adaptive minimax under one total symbol error.
import itertools
from collections import Counter, defaultdict
from functools import lru_cache
m=9; X=[(a,b) for a in range(m) for b in range(m)]
def Tt(x,t):
    for _ in range(t): x=(x[1],(x[0]+x[1])%m)
    return x
code={x:tuple(Tt(x,t)[0] for t in range(24)) for x in X}
hist=Counter(); fibres=0; amb=0; tv=Counter(); sep_ok=True
for i,j in itertools.combinations(range(24),2):
    F=defaultdict(list)
    for x in X: F[(code[x][i],code[x][j])].append(x)
    sizes={len(v) for v in F.values()}; assert len(sizes)==1; s=sizes.pop(); hist[s]+=1
    fibres+=len(F)
    for v in F.values():
        tv[len({x[1] for x in v})]+=1
        if len(v)>1:
            amb+=1
            if len({code[x][(i+1)%24] for x in v})!=len(v): sep_ok=False
print('CB-244 pairs',sum(hist.values()),'fibre sizes',dict(hist),'fibres',fibres,'ambiguous',amb,'target value-set sizes',dict(sorted(tv.items())),'next phase separates',sep_ok)
ex=[x for x in X if code[x][0]==2 and code[x][4]==1]
print('example c0=2,c4=1 states',ex,'phase5 values',[code[x][5] for x in ex])
one=[x for x in X if (code[x][0]!=2)+(code[x][4]!=1)<=1]
print('at most one error among phases 0,4: states',len(one),'b values',sorted({x[1] for x in one}))
# CB-245
def target(x,kind): return x[1] if kind=='b' else x
def fixed_min(cands,kind):
    for size in range(0,23):
        for P in itertools.combinations([t for t in range(1,24) if t!=4],size):
            ok=True
            for (x,ex),(y,ey) in itertools.combinations(cands,2):
                if target(x,kind)==target(y,kind): continue
                if sum(code[x][t]!=code[y][t] for t in P)<=ex+ey: ok=False; break
            if ok: return size
def adaptive_ok(cands,used,d,kind):
    if len({target(x,kind) for x,_ in cands})<=1: return True
    if d==0: return False
    for t in range(1,24):
        if t==4 or t in used: continue
        good=True
        for v in range(m):
            nxt=tuple((x,e-(code[x][t]!=v)) for x,e in cands if e-(code[x][t]!=v)>=0)
            if nxt and not adaptive_ok(nxt,used|{t},d-1,kind): good=False; break
        if good: return True
    return False
res=Counter()
for c0 in range(m):
    for c4 in range(m):
        cands=tuple((x,1-((code[x][0]!=c0)+(code[x][4]!=c1))) for x in X for c1 in [c4] if (code[x][0]!=c0)+(code[x][4]!=c4)<=1)
        consistent=any(e==1 for _,e in cands)
        for kind in ('b','state'):
            f=fixed_min(cands,kind)
            a=next(d for d in range(0,f+1) if adaptive_ok(cands,frozenset(),d,kind))
            res[(consistent,kind,len(cands),f,a)]+=1
for k,v in sorted(res.items(),key=str): print('CB-245 consistent=%s target=%s candidates=%d fixed=%d adaptive=%d : %d transcripts'%(k+(v,)))
