"""Native finite contrast oracle. Not a model or QSD execution."""
from itertools import product
from collections import Counter
import json
W=list(product(range(9), repeat=2))
def T(x): return x[1],(x[0]+x[1])%9
def add(x,d): return tuple((a+b)%9 for a,b in zip(x,d))
def orbit(x):
    a=[x]
    for _ in range(24): a.append(T(a[-1]))
    assert a[-1]==x
    return a
O={x:orbit(x) for x in W}
C=Counter()
for k in range(24):
    fibers=Counter(O[x][k][0] for x in W)
    assert set(fibers.values())=={9}
    holds=flips=0
    for x in W:
        for d in W[1:]:
            z=add(x,d)
            actual=O[z][k][0]==O[x][k][0]
            predicted=O[d][k][0]==0
            assert actual==predicted
            assert O[z][k]==add(O[x][k],O[d][k])
            holds+=actual
            flips+=not actual
        assert O[T(x)][k][0]==O[x][k+1][0]
        C['transfer']+=1
    assert (holds,flips)==(648,5832)
    C['hold']+=holds
    C['flip']+=flips
print(json.dumps(dict(C),sort_keys=True))
