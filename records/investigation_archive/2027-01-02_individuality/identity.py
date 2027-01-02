"""Joint identification of directed law and initial pair by one stationary binary sensor."""
from observer import R, U, S, check
from collections import Counter
def word(T,u,s):
    return tuple(int(x in T) for x in R[u,s])
def threshold(T,units):
    rows=sorted(word(T,u,s) for u in units for s in S if s!=(0,0))
    # Include only a single Still Point, since no trace can tell its laws apart.
    rows=sorted(rows+[(0,)*24])
    return max(next((i+1 for i,(a,b) in enumerate(zip(r,s)) if a!=b),25) for r,s in zip(rows,rows[1:]))
def solve():
    for units in [(1,),(1,8),U]:
        C=Counter()
        examples={}
        for i in range(256):
            T=tuple(j for j in range(1,9) if i>>(j-1)&1)
            n=threshold(T,units)
            C[n]+=1
            if n not in examples:examples[n]=T
        print('laws',units,sorted(C.items()),'best',examples[min(C)])
if __name__=='__main__':solve()
def distinguishable(units):
    histories={r for (u,s),r in R.items() if u in units}
    counts=Counter()
    best=[]
    for mask in range(256):
        T={j+1 for j in range(8) if mask>>j&1}
        codes=[tuple(x in T for x in r) for r in histories]
        n=next((n for n in range(1,25) if len({c[:n] for c in codes})==len(histories)),25)
        counts[n]+=1
        if n==min(counts):best.append((n,sorted(T)))
    print('distinct',len(histories),'first exact lengths',sorted(counts.items()),'optimal', [t for n,t in best if n==min(counts)][:6])
    return len(histories),min(counts),counts[min(counts)]
if __name__=='__main__':
    check(distinguishable((1,))==(81,9,24))
    check(distinguishable((1,8))==(161,11,18))
    check(distinguishable(U)==(449,12,6))
    T=(1,2,3,4)
    prefix=word(T,1,(2,5))[:12]
    print('seed',prefix,[(u,s) for u,s in R if word(T,u,s)[:12]==prefix])
    print('multiplicities',Counter(Counter(R.values()).values()))
