"""Proposed adaptive aperture certificate; standard library."""
from itertools import combinations

def census(k):
    s=3**(k-1)
    m=3*s
    channels=[lambda x:x%3]+[lambda x,r=r:x if x%3==r else m for r in range(3)]
    best=[0]*5
    for n in range(5):
        for ids in combinations(range(4),n):
            best[n]=max(best[n],len({tuple(channels[i](x) for i in ids) for x in range(m)}))
    fixed=max(best[i]*best[4-i] for i in range(5))
    adaptive=len({(x%3,channels[1+x%3](x)) for x in range(m)})**2
    return fixed,adaptive

def verify():
    for k in range(1,6):
        f,a=census(k)
        if (f,a)!=((2*3**(k-1)+1)**2,9**k):
            raise RuntimeError((k,f,a))
        if k>1 and f>=a:
            raise RuntimeError("strict advantage absent")
        print(k,f,a)
    if census(1)!=(9,9):
        raise RuntimeError("negative control failed")

if __name__=="__main__":
    verify()
