"""CB-022. Enumerate exactly with integer arithmetic. Python 3."""
from collections import defaultdict, Counter
m = 243
team = (141,155,211,282,338,409)
a,b = 1,0
rows = []
for i in range(648):
    rows.append((a,b))
    a,b = b,(a+b)%m
assert (a,b)==(1,0)
def read(i,x,y):
    u,v=rows[i]
    return ((u*x+v*y)%m)%7
groups=defaultdict(list)
for x in range(m):
    for y in range(m):
        groups[tuple(read(i,x,y) for i in team)].append((x,y))
pairs=[g for g in groups.values() if len(g)>1]
assert len(groups)==59041 and len(pairs)==8 and all(len(g)==2 for g in pairs)
splits=[sum(read(i,*x)!=read(i,*y) for x,y in pairs) for i in range(648)]
print(len(groups),len(pairs),sorted(Counter(splits).items()))
print('first successful phases', [i for i,v in enumerate(splits) if v==8][:10])
assert splits.count(8)==446 and splits[1]==8
