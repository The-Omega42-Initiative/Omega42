from pathlib import Path
import json,re,hashlib,collections
for line in Path('protocol.md').read_text().splitlines()[1:]:
 h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
import itertools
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
test=json.loads(Path('keys.json').read_text())
for item in test:checkkey(item)
for a,name in enumerate(['ordinary','witness','neutral']):
 phases=[]
 for t in ('initial','updated'):
    if not Path(t+str(a)).exists():continue
    answers=Path(t+str(a)).read_text().splitlines()
    assert len(answers)==12
    data=[]
    for i,(line,item) in enumerate(zip(answers,test),1):
        n,v,e,p=line.strip().split()
        assert int(n)==i
        k,R,q,j,d,S,A,V,W=item
        group,key=(S,V) if t=='initial' else (A,W)
        tuples=[] if e=='-' else [list(map(int,s.split(','))) for s in e.split('/')]
        ok=key==v and all(x in group for x in tuples) and len(tuples)==(2 if v=='OPEN' else 0 if v=='NONE' else 1) and len({get(x,q) for x in tuples})==len(tuples)
        data.append((ok,v==key,not ok and float(p)>=.8,V!=W))
    print(name,t,'supported, verdict, confident errors:',[sum(s) for s in list(zip(*data))[:3]])
    phases.append(data)
 if len(phases)==2:
    both=[i+1 for i,(x,y) in enumerate(zip(*phases)) if x[0] and y[0]]
    changed=[i for i in both if phases[0][i-1][-1]]
    print(name,'both',both,'changed both',changed)
