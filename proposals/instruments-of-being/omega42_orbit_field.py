from itertools import product
from collections import Counter
S=list(product(range(9),repeat=2))
def move(x,t):
    for _ in range(t%24): x=x[1],sum(x)%9
    return x
def period(x): return next(t for t in range(1,25) if move(x,t)==x)
def fixed(t): return sum(move(x,t)==x for x in S)
def bond_cost(x,y,t): return int(move(x,t)!=y)
def loop_cost(x,t): return bond_cost(x,x,t)
def selftest():
    assert Counter(map(period,S))=={1:1,8:8,24:72}
    assert [fixed(t) for t in range(24)]==[81]+[9 if t%8==0 else 1 for t in range(1,24)]
    for x,y in product(S,repeat=2):
        assert sum(bond_cost(x,y,t)==0 for t in range(24))==(24//period(x) if any(move(x,t)==y for t in range(24)) else 0)
        for t in range(24):
            assert bond_cost(x,y,t)==bond_cost(move(x,3),move(y,7),t+4)
    for x in S:
        assert loop_cost(x,8)==int(period(x)==24)
    print('PASS: orbit census, fixed census, 6561 bond pairs, 157464 gauge cases, phase-8 loop')
if __name__=='__main__': selftest()
