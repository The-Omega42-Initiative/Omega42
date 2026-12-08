from itertools import product
from collections import Counter
def require(ok,label):
    if not ok: raise RuntimeError(label)
def readout(x,k):
    if x==(0,0): return (k,0,0,0)
    a,b=x; v=0
    while a%3==b%3==0: a//=3; b//=3; v+=1
    n=3**(k-v)
    return (v,a*a%n,a*b%n,b*b%n)
def run():
    for k in range(1,6):
        m=3**k; fibers=Counter(readout(x,k) for x in product(range(m),repeat=2))
        require(Counter(fibers.values())=={1:1,2:(m*m-1)//2},'fiber census')
        print(k,m,len(fibers))
    for signs in product((-1,1),repeat=4):
        edges=[signs[i]*signs[(i+1)%4] for i in range(4)]
        require(edges[0]*edges[1]*edges[2]*edges[3]==1,'pure gauge')
    require((-1)*1*1*1==-1,'independent edge negative control')
    print('PASS')
if __name__=='__main__': run()
