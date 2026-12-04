from collections import Counter, defaultdict
from itertools import product
import json, argparse
S=list(product(range(9),repeat=2))
def T(x): return (x[1],sum(x)%9)
def orbit(x):
    r=[]
    for _ in range(24): r.append(x); x=T(x)
    return r
def norm(x): a,b=x; return (a*a+a*b-b*b)%9
def period(x): return next(t for t in range(1,25) if orbit(x)[t%24]==x)
F={'norm':norm,'norm_squared':lambda x:norm(x)**2%9,'divisible_by_3':lambda x:all(a%3==0 for a in x),'still':lambda x:x==(0,0),'period':period,'coordinate':lambda x:x[0],'orbit':lambda x:min(orbit(x))}
def audit(p):
    if len(p)!=9 or len(set(p))!=7: raise ValueError('need nine labels with seven distinct values')
    g=defaultdict(list)
    for x in S: g[tuple(p[y[0]] for y in orbit(x))].append(x)
    h=next(k for k in range(1,25) if len({t[:k] for t in g})==len(g))
    failures={}
    for name,f in F.items():
        failures[name]=next(([a,b] for v in g.values() for a in v for b in v if f(a)!=f(b)),None)
    return {'classes':len(g),'horizon':h,'fiber_sizes':dict(Counter(map(len,g.values()))),'failures':failures}
def partitions(p=(0,),m=0):
    if len(p)==9:
        if m==6: yield p
        return
    for j in range(min(6,m+1)+1): yield from partitions(p+(j,),max(m,j))
def selftest():
    c=Counter(); f=Counter()
    for p in partitions():
        a=audit(p); c[a['classes']]+=1
        for k,v in a['failures'].items():
            if v is None: f[k]+=1
    assert c=={81:434,77:27,73:1}
    assert f=={'norm':462,'norm_squared':462,'divisible_by_3':462,'still':461,'period':461,'coordinate':434,'orbit':461}
    print(json.dumps({'classes':dict(c),'preserved':dict(f)},sort_keys=True))
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--selftest',action='store_true')
    parser.add_argument('--partition',nargs=9,type=int)
    a=parser.parse_args()
    if a.selftest: selftest()
    elif a.partition: print(json.dumps(audit(a.partition),indent=2))
    else: parser.error('choose --selftest or --partition')
