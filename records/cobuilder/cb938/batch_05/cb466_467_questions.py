# Independent check of CB-466/467: phase-addressed first-coordinate readings on uniform Z9^2.
import math
from itertools import combinations
from collections import Counter, defaultdict
m=9; S=[(a,b) for a in range(9) for b in range(9)]
def reading(s,i):
    x,y=s
    for _ in range(i): x,y=y,(x+y)%m
    return x
Q=[[reading(s,i) for s in S] for i in range(24)]
def Hcond(keys):  # H(X | keys) with X uniform over 81
    c=Counter(keys); return sum(v/81*math.log2(v) for v in c.values())
print("CB466 single H",set(round(math.log2(81)-Hcond(Q[i]),9) for i in range(24)))
gain=Counter(round(Hcond(Q[i])-Hcond(list(zip(Q[i],Q[j]))),6) for i,j in combinations(range(24),2))
print("CB466 pair conditional gains",dict(gain),"log2 9,3",round(math.log2(9),6),round(math.log2(3),6))
T=[a%3 for a,b in S]
def determines(keys,target):
    d={}
    for k,t in zip(keys,target):
        if d.setdefault(k,t)!=t: return False
    return True
def MI(keys,target):
    return math.log2(3)-(Hcond(list(zip(keys,target)))-Hcond(keys)) if False else None
det1=[i for i in range(24) if determines(Q[i],T)]
indep=[i for i in range(24) if all(Counter(t for k,t in zip(Q[i],T) if k==v)==Counter({0:3,1:3,2:3}) for v in range(9))]
pairs=list(combinations(indep,2)); jd=sum(1 for i,j in pairs if determines(list(zip(Q[i],Q[j])),T))
pind=sum(1 for i,j in pairs if all(Counter(t for k,t in zip(zip(Q[i],Q[j]),T) if k==v)[0]*3==sum(1 for k in zip(Q[i],Q[j]) if k==v) for v in set(zip(Q[i],Q[j]))))
print("CB466 T=a mod3: determining singles",len(det1),"independent singles",len(indep),"pairs",len(pairs),"jointly determine",jd,"remain independent",pind)
preds={}
for i in range(24):
    for c in range(9):
        mask=sum(1<<idx for idx,s in enumerate(S) if Q[i][idx]==c); preds[mask]=1
print("CB466 distinct predicates",len(preds),"yes-set sizes",set(bin(p).count('1') for p in preds))
P=sorted(preds)
def tree(states,depth,leaves):
    if len(states)==1: leaves[depth]+=1; return depth
    best=None
    for p in P:
        y=[s for s in states if p>>s&1]
        if 0<len(y)<len(states):
            key=(max(len(y),len(states)-len(y)),p)
            if best is None or key<best[0]: best=(key,p)
    p=best[1]; y=[s for s in states if p>>s&1]; n=[s for s in states if not p>>s&1]
    return max(tree(y,depth+1,leaves),tree(n,depth+1,leaves))
leaves=Counter(); worst=tree(list(range(81)),0,leaves)
print("CB466 greedy minimax (own tie rule: smallest bitmask, bit = 9a+b) worst",worst,"mean",sum(d*c for d,c in leaves.items()),"/81 hist",dict(sorted(leaves.items())))
print("CB466 lower bound: after 8 'no' answers >=",81-8*9,"remain, need >=",math.ceil(math.log2(9)),"more -> 12")
# CB-467 target coverage
for mod in (3,9):
    targets=[(al,be) for al in range(mod) for be in range(mod) if (al%3,be%3)!=(0,0)]
    res=Counter()
    for al,be in targets:
        tg=[(al*a+be*b)%mod for a,b in S]
        s1=sum(1 for i in range(24) if determines(Q[i],tg)); s2=sum(1 for i,j in combinations(range(24),2) if determines(list(zip(Q[i],Q[j])),tg))
        res[(s1,s2)]+=1
    print("CB467 primitive targets mod",mod,len(targets),"(singles,pairs) per target",dict(res))
from itertools import combinations as C
print("CB467 nontrivial splits of 9 values up to complement",(2**9-2)//2,"balanced 4/5",math.comb(9,4))
def depths(n):
    return [0] if n==1 else [d+1 for d in depths(n//2)]+[d+1 for d in depths(n-n//2)]
d9=depths(9); prod=Counter(x+y for x in d9 for y in d9); d81=Counter(depths(81))
print("CB467 coordinate worst",max(d9),"coordinatewise hist",dict(sorted(prod.items())),"mean",sum(k*v for k,v in prod.items()),"/81; arbitrary balanced hist",dict(sorted(d81.items())),"mean",sum(k*v for k,v in d81.items()),"/81")
