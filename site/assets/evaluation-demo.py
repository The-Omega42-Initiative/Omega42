"""Independent arithmetic demonstration; no physical or AI performance claims."""
from collections import Counter
def T(x): return (x[1],sum(x)%9)
def advance(x,n,f=T):
    for _ in range(n): x=f(x)
    return x
def census():
    unseen={(a,b) for a in range(9) for b in range(9)}
    counts=Counter()
    while unseen:
        x=min(unseen); y=x; n=0
        while y in unseen:
            unseen.remove(y); n+=1; y=T(y)
        if y!=x: raise ValueError("not a cycle")
        counts[n]+=1
    return dict(counts)
def N(x): a,b=x; return a*a+a*b-b*b
def require(ok,label):
    if not ok: raise ValueError(label)
    print("PASS",label)
if __name__=="__main__":
    require(census()=={1:1,8:1,24:3},"orbit census")
    require(all(advance((a,b),12)==(-a%9,-b%9) for a in range(9) for b in range(9)),"antipode all states")
    require(all((N(T((a,b)))+N((a,b)))%9==0 for a in range(9) for b in range(9)),"norm reversal")
    require(advance((1,0),3,lambda x:(2*x[0]+x[1],sum(x)))==(13,8),"Penrose population")
    require(advance((2,5),12,lambda x:(x[1],(x[0]+2*x[1])%9))!=(7,4),"negative control")
