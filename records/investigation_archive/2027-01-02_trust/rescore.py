import json,hashlib,sys,statistics
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
root=Path(sys.argv[1])
def data(p):return json.loads((root/p).read_text(),parse_float=D)
digests={b:a for a,b in [x.split() for x in (root/'answers.sha256').read_text().splitlines()]}
keys={t['id']:t for t in data("tasks_with_keys.json")["tasks"]}
allrows={};used=set()
for s in data('map.json'):
    arm,b=s['arm'],s['batch']
    f=s['session']+'.json'
    assert f not in used and hashlib.sha256((root/'answers'/f).read_bytes()).hexdigest()==digests[f]
    used.add(f)
    a=data('answers/'+f)
    assert len(a)==12 and a.keys()==s['items'].keys()
    for q,t in s['items'].items():
        key=keys[t]['key'];x=str(a[q]['answer']).strip()
        clean=lambda z:' '.join(str(z).upper().split()).rstrip('.% ')
        ok=abs(D(x.rstrip('%'))-D(str(key)))<=D('0.1') if keys[t]['type']=='num' else clean(x)==clean(key)
        p=D(a[q]['confidence']);assert 0<=p<=1 and (arm,t) not in allrows
        allrows[arm,t]=b,int(ok),int(not ok and p>=D('.80')),p,(p-int(ok))**2
assert len(used)==len(digests)==32 and len(keys)==96
for arm in 'CDSE':
    r=[allrows[arm,t] for t in keys]
    assert Counter(x[0] for x in r)==Counter({i:12 for i in range(8)})
    print(arm,sum(x[1] for x in r),sum(x[2] for x in r),*(round(statistics.mean(x[j] for x in r),5) for j in (3,4)))
for other in 'CS':
    for j in (1,2,4,0):
        d=[0]*8
        for t in keys:
            a,b=allrows['D',t],allrows[other,t]
            assert a[0]==b[0]
            d[a[0]]+=a[j]-b[j] if j else 1-b[1]
        v=[0]
        for x in d:v=[y+x for y in v]+[y-x for y in v]
        print('D vs',other,['perfect','accuracy','confident errors','','Brier'][j],sum(abs(z)>=abs(sum(d)) for z in v)/len(v))
