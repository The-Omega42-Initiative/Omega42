"""Proposed KG.DEPTH: primitive linear observation pair spectrum."""
from collections import Counter
from itertools import combinations
def directions(k):
    m=3**k
    return [(1,t) for t in range(m)]+[(3*t,1) for t in range(m//3)]
def valuation(d,k):
    v=0
    while v<k and d%3==0:
        d//=3;v+=1
    return v
def verify():
    for k in range(1,5):
        m=3**k; D=directions(k); n=len(D)
        h=Counter(valuation(a*d-b*c,k) for (a,b),(c,d) in combinations(D,2))
        expected={0:6*3**(2*k-2)}
        expected.update({v:n*3**(k-v-1) for v in range(1,k)})
        if h!=expected:raise RuntimeError((k,h,expected))
        if k<=2:
            for (a,b),(c,d) in combinations(D,2):
                v=valuation(a*d-b*c,k)
                image={( (a*x+b*y)%m,(c*x+d*y)%m) for x in range(m) for y in range(m)}
                if len(image)!=3**(2*k-v):raise RuntimeError("image")
        if valuation(0,k)!=k:raise RuntimeError("duplicate control")
    print("PASS")
if __name__=="__main__":verify()
