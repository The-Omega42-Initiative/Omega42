# Independent recompute for the OmegaSL prototypes (conditional execution, context resolution,
# semantic fidelity, controlled translation summary, historical recovery code experiment).
import json,sys
from itertools import product
out={}
# conditional execution: two atoms in {T,U,F}, connective AND/OR (Kleene), four gates; eligible iff expr T and all gates
T,U,F=1,0.5,0
ell=0;tot=0
for a,b,op,*g in product((T,U,F),(T,U,F),('and','or'),*[(0,1)]*4):
    tot+=1; v=min(a,b) if op=='and' else max(a,b)
    if v==T and all(g): ell+=1
out['conditional']=[tot,ell,tot-ell]
# context resolution: items A,B with flags open,scope,allowed,ready; reference None/A/B/C
cnt={}
for fl in product((0,1),repeat=8):
    items={'A':fl[0:4],'B':fl[4:8]}
    for ref in (None,'A','B','C'):
        cand=[k for k,f in items.items() if f[0] and f[1] and (ref is None or k==ref)]
        if not cand: r='UNRESOLVED'
        elif len(cand)>1: r='AMBIGUOUS'
        else:
            f=items[cand[0]]; r='AUTHORIZED' if f[2] and f[3] else 'BLOCKED'
        cnt[r]=cnt.get(r,0)+1
out['context']=cnt
# semantic fidelity: models over domain {0,1}, unary P,Q as 2-bit sets
models=[(P,Q) for P in range(4) for Q in range(4)]
D=(0,1); inP=lambda P,x:(P>>x)&1
pairs={
 'all vs some':(lambda P,Q:all(inP(P,x) for x in D), lambda P,Q:any(inP(P,x) for x in D)),
 'not all vs none':(lambda P,Q:not all(inP(P,x) for x in D), lambda P,Q:not any(inP(P,x) for x in D)),
 'direction':(lambda P,Q:all((not inP(P,x)) or inP(Q,x) for x in D), lambda P,Q:all((not inP(Q,x)) or inP(P,x) for x in D)),
 'shared witness':(lambda P,Q:any(inP(P,x) for x in D) and any(inP(Q,x) for x in D), lambda P,Q:any(inP(P,x) and inP(Q,x) for x in D)),
 'scope':(lambda P,Q:all(inP(P,x) or inP(Q,x) for x in D), lambda P,Q:all(inP(P,x) for x in D) or all(inP(Q,x) for x in D)),
 'polarity':(lambda P,Q:all(inP(P,x) for x in D), lambda P,Q:not all(inP(P,x) for x in D)),
 'eq quantifier dual':(lambda P,Q:not all(inP(P,x) for x in D), lambda P,Q:any(not inP(P,x) for x in D)),
 'eq existential dual':(lambda P,Q:not any(inP(P,x) for x in D), lambda P,Q:all(not inP(P,x) for x in D)),
 'eq implication':(lambda P,Q:all((not inP(P,x)) or inP(Q,x) for x in D), lambda P,Q:not any(inP(P,x) and not inP(Q,x) for x in D)),
 'eq commutativity':(lambda P,Q:any(inP(P,x) and inP(Q,x) for x in D), lambda P,Q:any(inP(Q,x) and inP(P,x) for x in D)),
 'eq universal conjunction':(lambda P,Q:all(inP(P,x) and inP(Q,x) for x in D), lambda P,Q:all(inP(P,x) for x in D) and all(inP(Q,x) for x in D)),
 'eq existential disjunction':(lambda P,Q:any(inP(P,x) or inP(Q,x) for x in D), lambda P,Q:any(inP(P,x) for x in D) or any(inP(Q,x) for x in D)),
}
out['semantic']={k:sum(f(*m)!=g(*m) for m in models) for k,(f,g) in pairs.items()}
out['semantic_shared_witness_example_P={0},Q={1}']=[pairs['shared witness'][0](1,2),pairs['shared witness'][1](1,2)]
# controlled translation: summarize the replay output against authored labels
rows=json.load(open(sys.argv[1]))
from collections import Counter
c=Counter(); 
for r in rows:
    c[(r['split'], 'abstain' if r['g']=='UNRESOLVED' else ('match' if r['w']==r['g'] else 'wrong'))]+=1
out['controlled']={f'{a}|{b}':v for (a,b),v in c.items()}
# historical recovery: six pair projections bijective; A^24=I mod 9; swapped trits 24 apart
rowsC=[(1,0),(0,1),(1,1),(1,2)]
bij=[]
for i in range(4):
    for j in range(i+1,4):
        img={(( rowsC[i][0]*a+rowsC[i][1]*b)%9,(rowsC[j][0]*a+rowsC[j][1]*b)%9) for a in range(9) for b in range(9)}
        bij.append(len(img))
out['hist_pairs_distinct']=bij
def mm(X,Y): return [[(X[0][0]*Y[0][0]+X[0][1]*Y[1][0])%9,(X[0][0]*Y[0][1]+X[0][1]*Y[1][1])%9],[(X[1][0]*Y[0][0]+X[1][1]*Y[1][0])%9,(X[1][0]*Y[0][1]+X[1][1]*Y[1][1])%9]]
P=[[1,0],[0,1]]; o=None
for n in range(1,25):
    P=mm(P,[[0,1],[1,1]])
    if P==[[1,0],[0,1]] and o is None: o=n
out['hist_order_A_mod9']=o
print(json.dumps(out))
