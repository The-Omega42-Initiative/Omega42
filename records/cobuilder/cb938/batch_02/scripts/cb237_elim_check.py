# Independent exact min-sum (own min-degree elimination) on CB-237 instances dumped from the replay.
import json, sys, itertools
d=json.load(open(sys.argv[1])); seen=set(); res=[]
def solve(n,es,u,cost):
    factors=[((i,),u[i]) for i in range(n)]+[((a,b),cost[k]) for k,(a,b) in enumerate(es)]
    # table index: sum value_i * 3^i over scope order
    F=[(s,dict(zip(itertools.product(range(3),repeat=len(s)),
          [v[sum(x*3**i for i,x in enumerate(a))] for a in itertools.product(range(3),repeat=len(s))]))) for s,v in factors]
    alive=set(range(n)); width=0
    while alive:
        def nb(x): return {y for s,_ in F if x in s for y in s if y!=x}
        x=min(alive,key=lambda z:(len(nb(z)),z)); sc=sorted(nb(x)); width=max(width,len(sc))
        use=[f for f in F if x in f[0]]; F=[f for f in F if x not in f[0]]
        tab={}
        for a in itertools.product(range(3),repeat=len(sc)):
            asg=dict(zip(sc,a)); best=None
            for j in range(3):
                asg[x]=j; e=sum(t[tuple(asg[v] for v in s)] for s,t in use)
                best=e if best is None or e<best else best
            tab[a]=best
        F.append((tuple(sc),tab)); alive.discard(x)
    return sum(t[()] for s,t in F), width
for x in d:
    k=(x['n'],len(x['es']),x['seed'],json.dumps(x['es'])[:200])
    if k in seen: continue
    seen.add(k)
    E,w=solve(x['n'],x['es'],x['u'],x['cost'])
    res.append((x['n'],len(x['es']),x['seed'],E,w)); print('n',x['n'],'edges',len(x['es']),'seed',x['seed'],'energy',E,'own min-degree width',w,flush=True)
