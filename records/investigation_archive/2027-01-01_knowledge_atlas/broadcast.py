"""Ω42 / P0119. Independent finite certificate. Python 3.9+, no solver.
States are numbered 9*a+b. A message may be reused only if each recipient
has distinct private readings on every state assigned this message.
"""
from itertools import combinations
from collections import Counter
import json

def require(t):
    if not t:
        raise ValueError('certificate failure')

states=range(81)
def trajectory(i):
    a,b=divmod(i,9)
    values=[]
    for _ in range(24):
        values.append(a)
        a,b=b,(a+b)%9
    require((a,b)==divmod(i,9))
    require(all((values[t]+values[t+12])%9==0 for t in range(12)))
    return values
rows=list(zip(*(trajectory(i) for i in states)))
require(len({tuple(i for i in states if r[i]==0) for r in rows[:12]})==12)

# Upper witnesses for five and eight receivers. Assign the first covering set.
five=[[6,16,65,35,36,58,21],[7,17,19,69,48,74,59],[8,43,49,23,28,78,54],[7,9,64,33,53,76,38],[0,10,68,29,39,61,24],[1,11,22,63,51,77,62],[2,37,52,26,31,72,57],[1,12,67,27,47,79,41],[3,13,71,32,42,55,18],[4,14,25,66,45,80,56],[5,40,46,20,34,75,60],[4,15,70,30,50,73,44]]
eight=[[0,68,35,20,46],[1,16,36,47,76],[2,13,71,72,23],[3,32,38,73,53],[4,10,25,56,45],[5,60,66,25,31],[6,17,52,58,37],[7,27,42,48,77],[8,28,43,54,74],[9,24,44,55,70],[12,64,33,18,62],[14,34,69,40,75],[18,39,29,50,79],[19,65,30,80,59],[26,28,49,38,78],[41,21,15,67,61],[51,11,57,22,63]]

def width(k):
    # Translation sends a nonempty message class to one containing 0.
    # Recurse on all increasing compatible lists. Bound by unused candidates.
    allowed=[x for x in states if all(r[x] for r in rows[:k])]
    future={x:{y for y in allowed if y>x and all(r[y]!=r[x] for r in rows[:k])} for x in allowed}
    def extend(cand,n,best):
        best=max(best,n)
        while cand and best<9 and n+len(cand)>best:
            x=min(cand)
            cand.remove(x)
            best=extend(cand & future[x],n+1,best)
        return best
    return extend(set(allowed),1,1)

def messages(k):
    if k<=3:return list(rows[3])
    if k<=8:
        cover=five if k<=5 else eight
        return [next(j for j,C in enumerate(cover) if i in C) for i in states]
    if k<12:
        # The missing twelfth reading is a-b. Move along its kernel (1,1).
        # Block b into triples while keeping a-b fixed.
        return [3*((i//9-i%9)%9)+(i%9)//3 for i in states]
    return list(states)

def verify(k,msg):
    require(len(msg)==81)
    for row in rows[:k]:
        require(len(set(zip(row,msg)))==81)

def shared(R):
    seen={0}
    while True:
        before=len(seen)
        for r in R:
            reached={r[i] for i in seen}
            seen.update(i for i in states if r[i] in reached)
        if len(seen)==before:break
    return 81//len(seen) # cosets of the sum of the kernels

if __name__=='__main__':
    for k in range(1,13):
        w=width(k)
        msg=messages(k)
        verify(k,msg)
        require(len(set(msg))==(80+w)//w)
        bad=msg.copy()
        bad[1]=bad[0] if msg[0]!=msg[1] else -1
        try:verify(k,bad)
        except ValueError:pass
        else:raise ValueError('mutation escaped')
        print(k, 'maximum class',w,'minimum alphabet',len(set(msg)))
    triples=Counter()
    for triple in combinations(range(12),3):
        R=[rows[t] for t in triple]
        J=len(set(zip(*R)))
        S=shared(R)
        full=next(r for r in rows[:4] if all(len(set(zip(r,s)))==81 for s in R))
        lab=full if J==81 else tuple(x%3 for x in full)
        # Code must be computable from pooled record and decodable by each.
        require(len(set(zip(*R,lab)))==J)
        for r in R:require(len(set(zip(r,lab)))==J)
        require(len(set(lab))*9==J)
        triples[J,S,len(set(lab))]+=1
    require(triples=={(27,3,3):4,(81,1,9):216})
    print('triples',triples)
    print('PASS 12 alphabets, 12 rejected mutations, 220 triples')
