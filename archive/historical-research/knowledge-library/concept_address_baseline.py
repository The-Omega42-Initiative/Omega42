"""Finite-address baseline; not semantic validation."""
from collections import Counter
from itertools import product
def T(x): return (x[1],sum(x)%9)
def orbit(x):
    a=[x]; y=T(x)
    while y!=x:
        a.append(y); y=T(y)
    return a
def signature(x):
    a,b=x
    return min(orbit(x)),len(orbit(x)),((a*a+a*b-b*b)**2)%9
def address(text):
    # Deliberately simple negative-control encoding, not a semantic model.
    s=''.join(c for c in text.casefold() if c.isalnum())
    return sum(map(ord,s))%9, sum((i+1)*ord(c) for i,c in enumerate(s))%9
def run():
    states=list(product(range(9),repeat=2))
    counts=Counter(signature(x)[1] for x in states)
    assert counts=={1:1,8:8,24:72}
    assert len({signature(x) for x in states})==5
    assert all(signature(x)==signature(T(x)) for x in states)
    words=['resonance','oscillation','vibration','frequency','bank','river bank','financial bank']
    print([(w,address(w),signature(address(w))) for w in words])
    print('81 addresses; 5 orbit signatures; 82 distinct concepts force an address collision')
if __name__=='__main__': run()
