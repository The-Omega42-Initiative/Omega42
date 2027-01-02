"""Additional checks against runtime/pentome supplied as first argument."""
import sys,itertools
sys.path.insert(0,sys.argv[1])
import recover,transfer
from itertools import product
def check(b):
    if not b: raise ValueError("mismatch")
n=0
for r in product(range(2),repeat=5):
    for f in product(range(2),repeat=5):
        expected=all(f[i]==f[j] for i in range(5) for j in range(i) if r[i]==r[j])
        q=transfer.execute(dict(op='transfer',params=dict(kind='map',records=list(r),facts=list(f))))
        check((q['verdict']=='RECOVERABLE')==expected)
        if expected:check([dict(q['decoder'])[x] for x in r]==list(f))
        else:
            i,j=q['conflict']['states']
            check(r[i]==r[j] and f[i]!=f[j])
        n+=1
print('PT25 map',n)
for x,y,w in product(range(2),repeat=3):
    P=[[x,0],[0,y]]
    Q=[[w,0],[0,1-w]]
    v=transfer.execute(dict(op='transfer',params=dict(kind='channel',kraus=[[[0,1],[1,0]]],P=P,Q=Q)))
    check((v['verdict']=='ONE-WAY CERTAINTY')== (x<=1-w and y<=w))
    check(v['probability_preserved_on_every_input']==(x==1-w and y==w))
print('PT25 channel 8')
m=9
ask=list(map(list,product(range(m),repeat=2)))
n=0
for y,z in product(range(m),repeat=2):
    q=recover.execute(dict(op='recover',params=dict(depth=2,readings=[[0,0,2],[3,0,y],[0,3,z]],ask=ask,degree=1)))
    pairs=[(a,b) for a,b in product(range(m),repeat=2) if (2+3*a)%m==y and (2+3*b)%m==z]
    if not pairs:check(q['outcome']=='INCONSISTENT')
    else:
        check(len(q['answers'])==81)
        for r in q['answers']:
            i,j=r['state']
            values={(2+a*i+b*j)%m for a,b in pairs}
            check((r['status']=='FIXED')==(len(values)==1))
            if len(values)==1:check(r['value'] in values)
            else:check(r['possible_values']==len(values))
            n+=1
print('PT24 affine predictions',n,'and 72 inconsistent inputs')
