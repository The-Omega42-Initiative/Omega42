"""Run after package verification and selftest. Supply extracted ZIP root."""
import math
import sys, subprocess, json, hashlib, itertools as it
from collections import Counter
from pathlib import Path
root=Path(sys.argv[1])/'pentome'
sys.path.insert(0,str(root/'instruments'))
import omegacompletion_ext as x, omegageometria_ext as g
def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def run(p):
    req={'op':'investigate','params':p}
    r=subprocess.run([sys.executable,'-I',str(root/'evaluate.py'),'investigate'],input=json.dumps(req),capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
count=Counter()
for k in range(1,5):
    m=3**k
    for start in [None,[0,0],[0,m//3],[2%m,5%m]]:
        states=set()
        if start is not None:
            a,b=start
            while (a,b) not in states:
                states.add((a,b));a,b=b,(a+b)%m
        n=len(states) if start else m*m
        for mode in ('DISCOVER','EXPLOIT'):
            p=dict(depth=k,mode=mode,declared_class='polynomial',observable={'poly':[[3,0,1],[1,2,2],[0,1,1]]})
            if start:p.update(access='TRAJECTORY',start=start)
            r=run(p)
            count[r.get('outcome','unknown')]+=1
            if 'trace' not in r:print(k,start,mode,r.get('error'));continue
            assert r['stages'][1]['states_in_scope']==n
            count['scope']+=1
            v=next((s for s in r['stages'] if s['stage'].startswith('S6')),None)
            if v and 'sample' in v:
                assert v['sample']==v['eligible'] and v['mismatches']==0
                count['empty' if not v['sample'] else 'nonempty']+=1
            else:count[str(v)]+=1
            norm=dict(p,verification={'mode':'EXHAUSTIVE'})
            tr=r.pop('trace')
            assert digest(norm)==r['request_sha256'] and digest(dict(op='investigate',params=norm))==tr['request_sha256']
            count['normalized']+=1
            count['public_digest_match']+=int(digest(r)==tr['response_sha256'])
            r['version']=r.pop('engine')['engine_version']
            assert digest(r)==tr['response_sha256']
            count['inner_digest_match']+=1
print(count)
base=dict(depth=2,mode='EXPLOIT',declared_class='polynomial',observable={'poly':[[1,0,1]]})
for a,b in it.product([1,2],repeat=2):
    r=run(dict(base,precision_trits=a,tolerance_trits=b))
    assert r['outcome']==('RELEASED' if a>=b else 'WITHHELD')
print('precision 4/4')
for patch in [dict(depth=True),dict(depth=5),dict(mode='guess'),dict(verification={'mode':'TRUST'}),dict(access='TRAJECTORY'),dict(start=[1,1]),dict(observable={'poly':[[0,0,False]]}),dict(precision_trits=0)]:
    assert run({**base,**patch})['execution']=='NOT COMPUTED'
print('refusals 8/8')
frames=0
for m in (3,9,27,81):
    rows=[(1,0),(0,1)]
    while len(rows)<25:rows.append(tuple((a+b)%m for a,b in zip(*rows[-2:])))
    for i,j in it.combinations(range(25),2):
        W=[rows[i],rows[j]]
        expected=sum(1 for a,b in it.product(range(m),repeat=2) if all((a*u+b*v)%m==0 for u,v in W))
        assert x.linear_fibre_size(W,m)==expected
        assert math.gcd(rows[j-i][1],m)==expected
        frames+=1
print('Fibonacci observation pairs',frames)
for m in (3,9,27,81):
    W=[[1,0],[2,3]]
    print('modulus',m,'survivors',x.linear_fibre_size(W,m),'after time 5',x.linear_fibre_size(W+[[3,5]],m))
for n,S in [(24,[0,5,8,12,18]),(12,[0,1,4,6])]:
    r=g.cyclic_turnpike(S,n)
    def profile(P):return tuple(len(set(P)&{(a+t)%n for a in P}) for t in range(n))
    target=profile(S)
    hits={P for P in it.combinations(range(n),len(S)) if profile(P)==target}
    for key,signs in [('classes_up_to_rotation',[1]),('classes_up_to_rotation_and_reflection',[1,-1])]:
        assert {tuple(sorted((s*a+t)%n for a in P)) for P in r[key] for s in signs for t in range(n)}==hits
    assert r['sets']==len(hits)
    print(n,r)
# An additive, independently checkable outer receipt. Preserve the original.
def receipt(request,response):
    return dict(spec='outer-v1',submitted=digest(request),returned=digest(response),
                package=hashlib.sha256((root.parent/'VERSION.json').read_bytes()).hexdigest())
req={'op':'investigate','params':base}
result=run(base)
rec=receipt(req,result)
assert rec==receipt(req,json.loads(json.dumps(result,indent=2)))
for key in ['version','outcome','engine','trace']:
    assert receipt(req,{**result,key:None})!=rec
assert receipt({**req,'params':{}},result)!=rec
print('outer receipt example',rec,'5/5 changes detected')
