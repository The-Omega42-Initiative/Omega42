from itertools import product
from collections import Counter

def T(x,m): return x[1],sum(x)%m
def orbit(x,m):
    y=T(x,m); n=1
    while y!=x: y=T(y,m); n+=1
    return n
def run():
    for k in range(1,5):
        m=3**k; unseen=set(product(range(m),repeat=2)); counts=Counter()
        while unseen:
            x=min(unseen); n=orbit(x,m); counts[n]+=1
            for _ in range(n): unseen.remove(x); x=T(x,m)
        assert counts[1]==1
        assert all(counts[8*3**j]==3**j for j in range(k))
        print(k,dict(sorted(counts.items())),sum(counts.values()))
    m=9; x=(1,0); y=T(x,m); z=(0,0)
    assert orbit(x,m)==orbit(y,m)!=orbit(z,m)
    print('Negative control: swapping labels on y and z changes semantic association, not arithmetic.')
if __name__=='__main__': run()
