import json,itertools,collections,hashlib
from pathlib import Path
for l in Path('protocol.md').read_text().splitlines()[1:]:
    h,f=l.split()
    assert h==hashlib.sha256(Path(Path(f).name).read_bytes()).hexdigest()
def get(x,q):
 a,b,u,c=x
 if q=='c':return str(c)
 if q=='u':return str(u)
 return str(digits(x)[int(q[1])])
def digits(x):
 a,b,u,c=x
 f=[a,b]
 for i in range(2,10):f.append(f[-2]+f[-1])
 return [v*pow(u,j,9)*(-1)**max(0,j-c)%9 for j,v in enumerate(f)]
def checkkey(row):
 k,R,q,j,d,S,A,V,W=row
 s=[]
 for x in itertools.product(range(9),range(9),[1,2,4,5,7,8],[10] if k=='D' else [2,4,6,8,10]):
    ys=digits(x)
    diff=[sum(ch!='.' and int(ch)!=ys[i] for i,ch in enumerate(r)) for r in R]
    if (max(min(diff[i],diff[t]) for i,t in itertools.combinations(range(3),2))==0 if k=='T' else diff[0]<=1):
        s.append(list(x))
 assert s==S and [x for x in s if digits(x)[j]==d]==A
 for group,key in [(S,V),(A,W)]:
    vals={get(x,q) for x in group}
    assert key==('NONE' if len(vals)==0 else 'OPEN' if len(vals)>1 else vals.pop())
tot=collections.defaultdict(list)
for b in (1,2):
 tasks=json.loads(Path(f'key{b}.json').read_text())
 for row in tasks:checkkey(row)
 for a in range(3):
    p=Path(f'a{b}{a}')
    if not p.exists():continue
    condition=['witness','neutral','ordinary'][(a+b)%3]
    rows={int(l[:2]):l[2:].strip().split('|') for l in p.read_text().splitlines()}
    assert len(rows)==12
    results=[]
    for i,(kind,R,q,j,d,S,A,V,W) in enumerate(tasks,1):
        for stage,(answer,group,key) in enumerate(zip(rows[i],[S,A],[V,W])):
            v,e,c=answer.split()
            evidence=[] if e=='-' else [list(map(int,y.split(','))) for y in e.split('/')]
            ok=v==key and len(evidence)==(0 if key=='NONE' else 2 if key=='OPEN' else 1) and all(y in group for y in evidence) and (key!='OPEN' or len({get(y,q) for y in evidence})==2)
            results.append([ok,v==key,float(c),v=='NONE' and key!='NONE',i,stage])
    assert len(results)==24
    print(p,condition,sum(r[0] for r in results),sum(r[1] for r in results))
    tot[condition]+=results
for name,R in tot.items():
 print(name,'n',len(R),'supported',sum(r[0] for r in R),'value',sum(r[1] for r in R),'both',sum(x[0] and y[0] for x,y in zip(R[::2],R[1::2])),'confident errors',sum(not x[0] and x[2]>=.80 for x in R),'Brier',round(sum((x[0]-x[2])**2 for x in R)/len(R),5),'false NONE',sum(r[3] for r in R),'before/after',[sum(r[0] for r in R[t::2]) for t in [0,1]])
