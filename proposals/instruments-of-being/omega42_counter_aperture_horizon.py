from collections import Counter
def partitions(p=(0,),m=0):
    if len(p)==9:
        if m==6: yield p
        return
    for j in range(min(6,m+1)+1):
        yield from partitions(p+(j,),max(m,j))
def trace(a,b):
    r=[]
    for _ in range(24):
        r.append(a); a,b=b,(a+b)%9
    return r
S=[trace(a,b) for a in range(9) for b in range(9)]
h=Counter(); blind=Counter()
for p in partitions():
    T=[tuple(p[x] for x in s) for s in S]
    n=len(set(T))
    k=next(k for k in range(1,25) if len({t[:k] for t in T})==n)
    h[k]+=1
    if p[3]==p[6]:
        periods=Counter(next(d for d in (1,2,3,4,6,8,12,24) if t==t[:d]*(24//d)) for t in T)
        blind[tuple(sorted(periods.items()))]+=1
assert h=={3:1,5:332,6:120,7:6,8:3}
assert blind=={((1,1),(4,8),(24,72)):27,((1,9),(24,72)):1}
print(h,blind)
