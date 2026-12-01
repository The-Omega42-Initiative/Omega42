"""Independent finite enumeration; not execution of tools/fsg.py.
Reference: main tools/fsg.py blob c77cb35b5eaedde3325bdefaf796b0ecb5aa518a.
Run: python3 mf44-independent-certificate.py
Expected stdout: {1: 1, 8: 1, 24: 3} [[1, 8], [2, 7], [4, 5]]
Expected exit: 0. No canonical status changes.
"""
from collections import Counter
s={(a,b) for a in range(9) for b in range(9)}
c=Counter()
norms=[]
while s:
    x=min(s)
    o=[]
    y=x
    while y not in o:
        o.append(y)
        y=(y[1],sum(y)%9)
    if y!=x or not set(o)<=s:
        raise RuntimeError('invalid partition')
    s.difference_update(o)
    c[len(o)]+=1
    if len(o)==24:
        norms.append(sorted({(a*a+a*b-b*b)%9 for a,b in o}))
print(dict(sorted(c.items())), sorted(norms))
if c!={1:1,8:1,24:3} or sorted(norms)!=[[1,8],[2,7],[4,5]]:
    raise SystemExit(1)
