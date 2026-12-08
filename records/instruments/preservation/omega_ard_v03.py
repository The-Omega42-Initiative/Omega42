"""Provisional typed selection, exact closure reconstruction, revocation propagation."""
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations

@dataclass(frozen=True)
class Route:
    name: str
    operation: str
    representation: str
    unit: str
    digits: int
    cost: int
    family: str
    lossless: bool


def select(routes, operation, representation, unit, digits, budget, dual=True):
    if type(digits) is not int or digits < 0 or type(budget) is not int or budget < 0:
        raise ValueError('invalid request')
    if len({r.name for r in routes}) != len(routes):
        raise ValueError('duplicate route')
    eligible = [r for r in routes if r.operation == operation and r.representation == representation
                and r.unit == unit and r.digits >= digits and r.lossless and r.cost > 0]
    candidates = [(a,b) for a in eligible for b in eligible if a.family != b.family and a.name < b.name] if dual else [(a,) for a in eligible]
    feasible = [p for p in candidates if sum(r.cost for r in p) <= budget]
    if not feasible:
        return {'status':'UNRESOLVED', 'routes':()}
    p = min(feasible, key=lambda p:(sum(r.cost for r in p),tuple(r.name for r in p)))
    return {'status':'PLANNED','routes':tuple(r.name for r in p)}


def closure(phase):
    if type(phase) is not int: raise ValueError('integer phase')
    states = [(a,b) for a in range(9) for b in range(9)]
    def rep(x): return min(x,tuple(-v%9 for v in x))
    def step(x):
        for _ in range(phase%24): x=(x[1],sum(x)%9)
        return x
    native = {x for x in states if step(x)==x}
    quotient = {rep(x) for x in states if rep(step(x))==rep(x)}
    lift = {x for x in states if rep(x) in quotient}
    return len(native),len(quotient),len(lift-native)


def revoke(deps, verified, revoked):
    if not set(revoked)<=set(deps) or not set(verified)<=set(deps) or any(not set(ds)<=set(deps) for ds in deps.values()):
        raise ValueError('unknown task')
    # Reject cycles by topological removal, even if not currently verified.
    pending=set(deps); done=set()
    while pending:
        ready={t for t in pending if set(deps[t])<=done}
        if not ready: raise ValueError('cycle')
        done.update(ready); pending-=ready
    valid=set(verified)-set(revoked)
    while True:
        new={t for t in valid if set(deps[t])<=valid}
        if new==valid: return sorted(valid), sorted(set(verified)-valid)
        valid=new


def selftest():
    count=0
    def check(ok):
        nonlocal count
        if not ok: raise RuntimeError('control failed')
        count+=1
    def reject(fn):
        nonlocal count
        try: fn()
        except ValueError: count+=1
        else: raise RuntimeError('expected rejection')
    routes=[Route('a','clock','decimal','ratio',50,3,'rationalized',True),Route('b','clock','decimal','ratio',60,4,'direct-high-precision',True),Route('c','clock','decimal','ratio',50,1,'rationalized',True),Route('d','clock','decimal','ratio',12,1,'naive',True),Route('e','clock','decimal','ratio',60,1,'lossy',False)]
    def plan(rs=routes,b=5,d=50,dual=True,u='ratio',rep='decimal'): return select(rs,'clock',rep,u,d,b,dual)
    expected={'status':'PLANNED','routes':('b','c')}
    check(plan()==expected)
    for rs in permutations(routes): check(plan(rs)==expected)
    check(plan(b=4)['status']=='UNRESOLVED')
    check(plan(d=61)['status']=='UNRESOLVED')
    check(plan(u='seconds')['status']=='UNRESOLVED')
    check(plan(rep='binary')['status']=='UNRESOLVED')
    check(plan(b=1,dual=False)['routes']==('c',))
    reject(lambda:plan(rs=routes+[routes[0]]))
    reject(lambda:plan(b=-1))
    check(closure(12)==(1,41,80))
    check(closure(24)==(81,41,0))
    # Independent matrix orbit oracle over all 24 phases.
    a,b,c,d=1,0,0,1
    for n in range(24):
        fixed=sum(((a*x+b*y-x)%9==0 and (c*x+d*y-y)%9==0) for x in range(9) for y in range(9))
        check(closure(n)[0]==fixed)
        a,b,c,d=c,d,(a+c)%9,(b+d)%9
    deps={'source':(), 'solver':('source',), 'review':('solver',), 'other':()}
    check(revoke(deps,deps,{'source'})==(['other'],['review','solver','source']))
    check(revoke(deps,deps,{'solver'})==(['other','source'],['review','solver']))
    check(revoke(deps,{'review'},set())==([],['review']))
    reject(lambda:revoke({'a':('b',),'b':('a',)},set(),set()))
    reject(lambda:revoke(deps,deps,{'unknown'}))
    print(f'ARD V03 PASS {count} controls; phase12 false lifts=80; phase24 false lifts=0')

if __name__=='__main__': selftest()
