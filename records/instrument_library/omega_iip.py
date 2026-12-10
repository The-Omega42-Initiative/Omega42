"""Omega42 IIP v0.1: finite equivariant interfaces and exact lift checks."""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse
import importlib.util


def require(ok, label):
    if not ok:
        raise ValueError(label)


def permutation(p, n):
    require(len(p) == n and all(type(x) is int for x in p)
            and set(p) == set(range(n)), 'invalid permutation')
    return tuple(p)


def descend(p, f, q):
    """Derive the target permutation; reject a non-commuting quotient."""
    require(type(q) is int and 2 <= q <= len(f), 'invalid target size')
    require(all(type(x) is int for x in f) and set(f) == set(range(q)),
            'invalid surjection')
    p = permutation(p, len(f))
    g = [None] * q
    for x, y in enumerate(f):
        z = f[p[x]]
        require(g[y] is None or g[y] == z, 'non-equivariant quotient')
        g[y] = z
    return permutation(g, q)


def load_engine(path):
    spec = importlib.util.spec_from_file_location('qualification_v2', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(module.VERSION == '2', 'qualification version mismatch')
    return module.Engine


def rows(result, keep, cap=100000):
    if result['status'] != 'EXACT':
        raise ValueError('unresolved upstream computation')
    if result['count'] == 0:
        return set()
    partial = [{}]
    for vs, rs in result['boundary']:
        require(len(partial)*len(rs) <= cap, 'projection cap exceeded')
        partial = [a | dict(zip(vs, r)) for a in partial for r in rs]
    return {tuple(a[v] for v in keep) for a in partial}


def compare(Engine, n, f, q, edges, keep, budget=1000000):
    """Run both domains, compare exact projected relations, not counts alone."""
    target = [(u, v, descend(p, f, q)) for u, v, p in edges]
    e = Engine(budget)
    a = e.run(n, len(f), edges, keep)
    b = e.run(n, q, target, keep)
    ar, br = rows(a, keep), rows(b, keep)
    image = {tuple(f[x] for x in r) for r in ar}
    require(image <= br, 'soundness violation')
    return dict(source_count=a['count'], target_count=b['count'],
                lifted_rows=len(image), target_rows=len(br),
                spurious_rows=len(br-image), fibers=dict(Counter(Counter(f).values())))


def model(m):
    xs = list(product(range(m), repeat=2))
    ids = {x:i for i,x in enumerate(xs)}
    labels = [min(x, tuple(-a%m for a in x)) for x in xs]
    qids = {x:i for i,x in enumerate(sorted(set(labels)))}
    f = tuple(qids[x] for x in labels)
    A = tuple(ids[(b,(a+b)%m)] for a,b in xs)
    neg = tuple(ids[tuple(-a%m for a in x)] for x in xs)
    return f, len(qids), A, neg


def brute(n, size, edges, keep):
    sol = [x for x in product(range(size), repeat=n)
           if all(x[v] == p[x[u]] for u,v,p in edges)]
    return len(sol), {tuple(x[v] for v in keep) for x in sol}


def selftest(Engine):
    checks = 0
    for m in (3,9):
        f,q,A,neg = model(m)
        require(descend(neg,f,q) == tuple(range(q)), 'antipodal action')
        for n,edges,keep in [(2,[(0,1,A)],(0,1)), (1,[(0,0,neg)],(0,)),
                             (2,[(0,1,A),(1,1,neg)],(0,1)),
                             (2,[(0,1,A)],())]:
            r = compare(Engine,n,f,q,edges,keep)
            te = [(u,v,descend(p,f,q)) for u,v,p in edges]
            ac,ar = brute(n,len(f),edges,keep)
            bc,br = brute(n,q,te,keep)
            image = {tuple(f[x] for x in row) for row in ar}
            require((r['source_count'],r['target_count'],r['spurious_rows']) ==
                    (ac,bc,len(br-image)), 'brute comparison')
            print(m,n,keep,r);checks += 1
    f,q,A,neg = model(9)
    bad = list(range(len(f)));bad[0],bad[1]=bad[1],bad[0]
    try: descend(bad,f,q)
    except ValueError: checks += 1
    else: raise RuntimeError('non-equivariant map admitted')
    try: compare(Engine,1,f,q,[(0,0,neg)],(0,),budget=1)
    except ValueError: checks += 1
    else: raise RuntimeError('unresolved upstream admitted')
    try: rows(dict(status='EXACT',count=4,boundary=[((0,),((0,),(1,))),((1,),((0,),(1,)))]),(0,1),cap=3)
    except ValueError: checks += 1
    else: raise RuntimeError('projection cap ignored')
    print('IIP PASS',checks,'cases')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--engine',type=Path,default=Path(__file__).resolve().parents[2]/'cobuilder'/'omega_tome_qualification.py')
    selftest(load_engine(p.parse_args().engine))
