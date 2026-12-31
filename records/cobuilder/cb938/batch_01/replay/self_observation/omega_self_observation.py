from collections import Counter
from math import log2
def mi(pairs):
    n=len(pairs); a=Counter(x for x,y in pairs); b=Counter(y for x,y in pairs); c=Counter(pairs)
    return sum(v/n*log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
def test():
    for m in (3,9,27,81):
        states=[(a,b) for a in range(m) for b in range(m)]
        out=[(a,(b+a)%m) for a,b in states]
        if len(set(out))!=m*m: raise RuntimeError('reversibility')
        if abs(mi(out))>1e-10: raise RuntimeError('uniform correlation')
        if abs(mi([(a,a) for a in range(m)])-log2(m))>1e-10: raise RuntimeError('copy')
    print('8 information checks passed')
if __name__=='__main__': test()
