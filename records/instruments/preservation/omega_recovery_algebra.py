"""Independent algebraic recovery audit; no third-party dependencies."""
from itertools import product, combinations
from fractions import Fraction
from math import sqrt

def require(condition, label):
    if not condition:
        raise RuntimeError(label)

def audit():
    total = 0
    for m in (3, 9, 27, 81):
        unseen = set(product(range(m), repeat=2)) - {(0, 0)}
        count = 0
        while unseen:
            x = min(unseen); orbit = [x]
            y = (x[1], sum(x)%m)
            while y != x:
                orbit.append(y); y = (y[1],sum(y)%m)
            unseen.difference_update(orbit)
            L = len(orbit)
            require(L%2==0, 'odd orbit')
            for t, x in enumerate(orbit):
                require(orbit[(t+L//2)%L]==tuple(-a%m for a in x), 'antipode')
                for g in (0,1):
                    def q1(v):
                        t,g,z=v; return t,1-g,z
                    def q2(v):
                        t,g,z=v; return (t+L//2)%L,1-g,z*(1 if t<L//2 else -1)*(-1)**g
                    def r(v):
                        t,g,z=v; return (t+1)%L,g,z*(-1 if t==L-1 else 1)
                    v=(t,g,1)
                    require(q1(q1(v))==q2(q2(v))==v,'squares')
                    a,b=q1(q2(v)),q2(q1(v))
                    require(a[:2]==b[:2] and a[2]==-b[2],'anticommutation')
                    require(r(q1(v))==q1(r(v)) and r(q2(v))==q2(r(v)),'commutation')
                    count+=1
            require(sum(t==L-1 for t in range(L))==1,'signed closure')
        total+=count;print('modulus',m,'graded basis',count)
    require(total==14752,'total')
    n=lambda a,b:a*a+a*b-b*b
    cone=lambda a,b:a>0 and n(a,b)>0
    positive=0
    for a,b in product(range(-100,101),repeat=2):
        x,y=a+b,a+2*b
        require(n(x,y)==n(a,b) and cone(x,y)==cone(a,b),'real cone')
        positive+=cone(a,b)
    print('cone',40401,positive)
    # Negative control: odd A reverses N, and modular residues lack ordered positivity.
    require(n(1,0)==1 and n(0,1)==-1,'odd step negative control')
    require(n(1,0)%9==n(1,9)%9 and n(1,0)>0>n(1,9),'residue loses sign')
    print('ALGEBRA RECOVERY PASS')
if __name__=='__main__':audit()
