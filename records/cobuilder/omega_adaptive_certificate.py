from itertools import product
from functools import lru_cache
W=tuple(range(81))
Q=[lambda x:x//9%3,lambda x:x%9%3]+[lambda x,r=r:x//9 if x//9%3==r else 9 for r in range(3)]+[lambda x,r=r:x%9 if x%9%3==r else 9 for r in range(3)]
def split(F,i):
    groups={}
    for x in F: groups.setdefault(Q[i](x),[]).append(x)
    return tuple(tuple(g) for g in groups.values())
@lru_cache(None)
def opt(F,d):
    if d==0 or len(F)==1:return 1
    return max(sum(opt(g,d-1) for g in split(F,i)) for i in range(8))
def fixed(s):
    return len({tuple(Q[i](x) for i in s) for x in W})
def verify():
    if opt(W,4)!=81: raise RuntimeError('adaptive optimum mismatch')
    if max(map(fixed,product(range(8),repeat=4)))!=49: raise RuntimeError('fixed optimum mismatch')
    for x in W:
        a,b=x//9,x%9
        s=(0,2+a%3,1,5+b%3)
        F=W
        for i in s:F=tuple(y for y in F if Q[i](y)==Q[i](x))
        if F!=(x,): raise RuntimeError(f'adaptive fibre mismatch: {x}')
if __name__=='__main__':
    verify()
    print('adaptive=81 fixed=49')
