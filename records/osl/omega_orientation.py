from math import gcd
from itertools import product
def check(c,label):
    if not c: raise RuntimeError(label)
def census(m):
    A=lambda x:(x[1],(x[0]+x[1])%m)
    S=lambda x:(4*x[0]%m,4*x[1]%m)
    q=lambda x:min(x,tuple(-a%m for a in x))
    seen=set(); sizes=[]
    for x in product(range(m),repeat=2):
        if x in seen: continue
        orbit={x}; stack=[x]
        while stack:
            y=stack.pop()
            for z in (A(y),S(y)):
                if z not in orbit: orbit.add(z);stack.append(z)
        seen.update(orbit);sizes.append(len(orbit))
        check(len({q(y) for y in orbit})==(1 if x==(0,0) else len(orbit)//2),'quotient')
    return sorted(sizes)
def readout(x,m):
    a,b=x
    return (a*a%m,a*b%m,b*b%m)
def run():
    for k in range(1,6):
        m=3**k; sizes=census(m)
        check(sizes==[1]+[8*9**j for j in range(k)],'joint census')
        print(m,sizes)
    for k in range(1,5):
        m=3**k; fibers={}
        for x in product(range(m),repeat=2):
            if gcd(gcd(*x),m)==1:
                fibers.setdefault(readout(x,m),[]).append(x)
        check(all(len(v)==2 and v[1]==tuple(-a%m for a in v[0]) for v in fibers.values()),'primitive quadratic reconstruction')
        print('primitive quadratic classes',m,len(fibers))
    check(readout((0,0),9)==readout((3,0),9),'negative control')
    print('PASS; nonprimitive collision confirmed')
if __name__=='__main__':run()
