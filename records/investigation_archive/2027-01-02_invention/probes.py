"""A retrospective result for the generator family, independent of the package."""
from itertools import product,combinations
from collections import Counter
plane=list(product(range(9),repeat=2))
tables=Counter()
for r,s,t,u in product(range(3),range(9),range(3),range(3)):
    V=tuple((a+b+3*r*a*a*b+s*b**3+3*t*a*b*b+3*u*a*a*b*b*b)%9 for a,b in plane)
    tables[V]+=1
    S=(V[1]-1)%9
    X=(V[10]-2-S)%9
    Y=(V[19]-3-S)%9
    assert X%3==Y%3==0
    R=(2*(X//3+Y//3))%3
    T=(X//3-R)%3
    assert (R,S,T)==((r+u)%3,s,t)
    assert tuple((a+b+3*R*a*a*b+S*b**3+3*T*a*b*b)%9 for a,b in plane)==V
assert len(tables)==81 and set(tables.values())=={3}
size=lambda i,j:len({(v[i],v[j]) for v in tables})
print('243 formulas; 81 functions; all three-probe reconstructions exact')
print('Maximum distinctions over all 3240 fixed pairs:',max(size(i,j) for i,j in combinations(range(81),2)))
# Can any first reading always admit a single separating second reading?
def succeeds(i):
    for y in {v[i] for v in tables}:
        group=[v for v in tables if v[i]==y]
        if not any(len({v[j] for v in group})==len(group) for j in range(81)):return False
    return True
assert not any(succeeds(i) for i in range(81))
print('No adaptive two-probe strategy')
