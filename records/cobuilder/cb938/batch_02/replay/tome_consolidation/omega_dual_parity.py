"""Typed dual-route parity pilot; not canonical four-arm navigation."""
from pathlib import Path
from itertools import product
from random import Random
from math import gcd
import importlib.util
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from omega_sign_lift import act, rep, lift


def need(ok, label):
    if not ok: raise ValueError(label)


def engine(path):
    spec = importlib.util.spec_from_file_location('qualification', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    need(mod.VERSION == '2', 'wrong qualification version')
    return mod.Engine


def dual(m, n, edges, Engine):
    need(type(m) is int and m in (3,9), 'modulus')
    need(type(n) is int and 1 <= n <= 256 and len(edges) <= 1024, 'bounds')
    X = list(product(range(m), repeat=2)); ids = {x:i for i,x in enumerate(X)}
    Q = sorted({rep(x,m) for x in X}); adj = [[] for _ in range(n)]
    source_edges = []
    for u,v,M in edges:
        need(type(u) is int and type(v) is int and 0<=u<n and 0<=v<n, 'vertex')
        need(len(M)==4 and all(type(a) is int for a in M), 'matrix')
        a,b,c,d = M; det = a*d-b*c
        need(gcd(det,m)==1, 'noninvertible')
        z = pow(det,-1,m); inv = tuple(z*t%m for t in (d,-b,-c,a))
        adj[u].append((v,M)); adj[v].append((u,inv))
        source_edges.append((u,v,tuple(ids[act(M,x,m)] for x in X)))
    direct = Engine(10000000).run(n,len(X),source_edges)
    if direct['status'] != 'EXACT': return {'status':'UNRESOLVED_SOURCE'}
    unseen=set(range(n)); count=1; apparent=1; witness=[None]*n; attempts=0
    while unseen:
        r=min(unseen); nodes=[r]; unseen.remove(r)
        for u in nodes:
            for v,_ in adj[u]:
                if v in unseen: unseen.remove(v); nodes.append(v)
        local={v:i for i,v in enumerate(nodes)}
        E=[(local[u],local[v],M) for u,v,M in edges if u in local]
        subtotal=0; candidates=0; w0=None
        for x in Q:
            attempts+=1; values={r:x}; stack=[r]; ok=True
            while stack and ok:
                u=stack.pop()
                for v,M in adj[u]:
                    y=rep(act(M,values[u],m),m)
                    if v in values:
                        if values[v]!=y: ok=False; break
                    else: values[v]=y; stack.append(v)
            if not ok: continue
            candidates+=1
            k,w=lift(m,[values[u] for u in nodes],E); subtotal+=k
            if w is not None and w0 is None: w0=w
        apparent*=candidates; count*=subtotal
        if w0 is not None:
            for u,x in zip(nodes,w0): witness[u]=x
    w=tuple(witness) if count else None
    need(count==direct['count'],'route discrepancy')
    if w is not None: need(all(act(M,w[u],m)==w[v] for u,v,M in edges),'witness')
    return dict(status='EXACT',source_count=direct['count'],lifted_count=count,
                quotient_count=apparent,witness=w,root_trials=attempts)


def selftest(Engine):
    A=(0,1,1,1); J=(1,1,0,-1); S=(4,0,0,4); N=(-1,0,0,-1)
    rng=Random(42); tests=0; gaps=0
    for m in (3,9):
        for i in range(60):
            n=1+i%5
            E=[(rng.randrange(n),rng.randrange(n),rng.choice((A,J,S,N))) for _ in range(i%9)]
            d=dual(m,n,E,Engine); need(d['status']=='EXACT','status')
            if d['lifted_count']==0 and d['quotient_count']>0: gaps+=1
            tests+=1
    for L,expected in ((12,1),(24,81)):
        d=dual(9,L,[(i,(i+1)%L,A) for i in range(L)],Engine)
        need(d['lifted_count']==expected and d['quotient_count']==41,'cycle')
        print('cycle',L,'quotient',d['quotient_count'],'source',d['source_count'])
    d=dual(9,30,[],Engine); need(d['lifted_count']==81**30,'isolated factorization')
    print('isolated 30 count digits',len(str(d['lifted_count'])),'root trials',d['root_trials'])
    try: dual(9,1,[(0,0,(3,0,0,3))],Engine)
    except ValueError: pass
    else: raise RuntimeError('invalid matrix accepted')
    print('DUAL PARITY PASS',tests,'graphs;',gaps,'false existence cases; 4 controls')

if __name__=='__main__':
    default=HERE.parents[1]/'cobuilder'/'omega_tome_qualification.py'
    selftest(engine(Path(sys.argv[1]) if len(sys.argv)>1 else default))
