"""Provisional typed dual-route executor: exact DC network and bounded clock shift.
Standard library. No natural-language routing, canonical navigation or release authority.
"""
from fractions import Fraction as F
from math import isqrt
from hashlib import sha256
import json


def need(ok, message):
    if not ok:
        raise ValueError(message)


def solve(a, b, jordan=False):
    n = len(b)
    m = [list(row)+[v] for row,v in zip(a,b)]
    for k in range(n):
        pivot = next((i for i in range(k,n) if m[i][k]), None)
        need(pivot is not None, 'singular')
        m[k],m[pivot] = m[pivot],m[k]
        if jordan:
            p=m[k][k]; m[k]=[v/p for v in m[k]]
        for i in (range(n) if jordan else range(k+1,n)):
            if i==k or not m[i][k]: continue
            q=m[i][k]/m[k][k]
            for j in range(k,n+1): m[i][j]-=q*m[k][j]
    if jordan: return [r[-1] for r in m]
    x=[F(0)]*n
    for i in reversed(range(n)):
        x[i]=(m[i][-1]-sum(m[i][j]*x[j] for j in range(i+1,n)))/m[i][i]
    return x


def network(n, edges, p):
    # n nodes, edge (tail,head,positive effective reactance in per unit), p in per unit.
    need(type(n) is int and 2<=n<=16 and 1<=len(edges)<=32 and len(p)==n, 'size')
    need(all(type(x) is F for x in p) and sum(p)==0, 'exact balanced injections')
    for a,b,r in edges:
        need(type(a) is int and type(b) is int and 0<=a<n and 0<=b<n and a!=b and type(r) is F and r>0, 'edge')
    B=[[F((i==a)-(i==b)) for a,b,r in edges] for i in range(1,n)]
    R=[r for a,b,r in edges]; k=len(R); d=n-1
    # Route 1: reduced nodal Laplacian; forward elimination.
    L=[[sum(B[i][e]*B[j][e]/R[e] for e in range(k)) for j in range(d)] for i in range(d)]
    t=solve(L,p[1:]); f=[sum(B[i][e]*t[i] for i in range(d))/R[e] for e in range(k)]
    # Route 2: edge flow + Lagrange multipliers; Gauss-Jordan saddle system.
    M=[[R[i] if i==j else F(0) for j in range(k)]+[-B[j][i] for j in range(d)] for i in range(k)]
    M += [row+[F(0)]*d for row in B]
    g=solve(M,[F(0)]*k+list(p[1:]),True)[:k]
    need(f==g,'dual mismatch')
    validate_flow(n,edges,p,f); validate_flow(n,edges,p,g)
    return f


def validate_flow(n,edges,p,f):
    need(len(f)==len(edges) and all(type(x) is F for x in f),'flow type')
    net=[F(0)]*n
    for (a,b,r),v in zip(edges,f): net[a]+=v;net[b]-=v
    need(net==list(p),'balance residual')
    # Reconstruct potentials by graph propagation, then check every edge (KVL).
    t={0:F(0)}
    while True:
        old=len(t)
        for (a,b,r),v in zip(edges,f):
            if a in t and b not in t: t[b]=t[a]-r*v
            if b in t and a not in t: t[a]=t[b]+r*v
        if len(t)==old: break
    need(len(t)==n,'disconnected')
    need(all(t[a]-t[b]==r*v for (a,b,r),v in zip(edges,f)), 'cycle residual')


def clock(g,h,unit,digits):
    need(type(g) is F and type(h) is F and g>=0 and h>=0 and unit in ('m','cm'), 'clock inputs')
    need(type(digits) is int and 20<=digits<=100,'absolute decimal places')
    x=g*h/(100 if unit=='cm' else 1)/299792458**2
    need(x<=F(1,100),'model domain')
    scale=10**digits; tol=F(1,scale)
    # Route 1: integer square-root bracket of sqrt(1+2x)-1.
    y=(1+2*x)*scale**2; n=isqrt(y.numerator//y.denominator)
    a,b=F(n,scale)-1,F(n+1,scale)-1
    # Route 2: exact polynomial bisection on z^2+2z-2x=0, z in [0,x].
    c,d=F(0),x
    for _ in range(512):
        if d-c<=tol: break
        m=(c+d)/2
        if m*m+2*m<=2*x: c=m
        else: d=m
    def valid(lo,hi): return 0<=lo<=hi and hi-lo<=tol and lo*lo+2*lo<=2*x<=hi*hi+2*hi
    need(valid(a,b) and valid(c,d),'interval residual')
    lo,hi=max(a,c),min(b,d);need(lo<=hi,'dual disagreement')
    return lo,hi


def run(op, payload, budget):
    """Fixed typed registry. Budget is declared cost units, not elapsed time."""
    need(type(budget) is int and budget>=0,'budget')
    if op=='GRID.DC':
        need(set(payload)=={'n','edges','p','unit'} and payload['unit']=='pu','grid unit/schema')
        cost=2*(payload['n']+len(payload['edges']))**3
        if budget<cost: return {'status':'UNRESOLVED_BUDGET','cost':cost}
        result=network(payload['n'],payload['edges'],payload['p'])
        data=[str(v) for v in result]; routes=['nodal','edge-KKT']
    elif op=='CLOCK.SHIFT':
        need(set(payload)=={'g','h','unit','digits'},'clock schema')
        cost=512
        if budget<cost: return {'status':'UNRESOLVED_BUDGET','cost':cost}
        data=[str(v) for v in clock(**payload)];routes=['integer-sqrt','polynomial-bisection']
    else: raise ValueError('unsupported operation')
    # Bind result to typed input and operation; digest not authentication.
    def encode(x):
        if type(x) is F: return {'rational':str(x)}
        raise TypeError('unsupported payload')
    evidence={'operation':op,'payload':payload,'routes':routes,'result':data,'status':'PASS','cost':cost}
    encoded=json.dumps(evidence,default=encode,sort_keys=True,separators=(',',':'))
    return {'status':'PASS','routes':routes,'result':data,'cost':cost,'sha256':sha256(encoded.encode()).hexdigest()}


# CB-214 MATPOWER case14 frozen input: load MW, x per unit, tap ratio.
LOAD='0 21.7 94.2 47.8 7.6 11.2 0 0 29.5 9 3.5 6.1 13.5 14.9'.split()
BRANCH='1 2 .05917 1;1 5 .22304 1;2 3 .19797 1;2 4 .17632 1;2 5 .17388 1;3 4 .17103 1;4 5 .04211 1;4 7 .20912 .978;4 9 .55618 .969;5 6 .25202 .932;6 11 .1989 1;6 12 .25581 1;6 13 .13027 1;7 8 .17615 1;7 9 .11001 1;9 10 .0845 1;9 14 .27038 1;10 11 .19207 1;12 13 .19988 1;13 14 .34802 1'


def case14():
    p=[-F(x)/100 for x in LOAD];p[1]+=F(2,5);p[0]=-sum(p[1:])
    edges=[]
    for row in BRANCH.split(';'):
        a,b,x,tap=row.split();edges.append((int(a)-1,int(b)-1,F(x)*F(tap)))
    return dict(n=14,edges=edges,p=p,unit='pu')


def selftest():
    count=0
    def check(ok):
        nonlocal count
        if not ok: raise RuntimeError('regression')
        count+=1
    def reject(fn):
        nonlocal count
        try: fn()
        except ValueError: count+=1
        else: raise RuntimeError('accepted invalid input')
    grid=case14(); r=run('GRID.DC',grid,100000)
    check(r['status']=='PASS' and len(r['result'])==20)
    check(sum(map(F,LOAD))==259 and grid['p'][0]==F(219,100))
    check(run('GRID.DC',grid,1)['status']=='UNRESOLVED_BUDGET')
    check(run('GRID.DC',grid,100000)==r)
    reject(lambda:run('GRID.DC',dict(grid,unit='MW'),100000))
    reject(lambda:run('GRID.DC',dict(grid,p=[F(0)]*13+[F(1)]),100000))
    e=[(0,1,F(1)),(1,2,F(1)),(0,2,F(1))]; p=[F(1),F(0),F(-1)]
    f=network(3,e,p);check(f==[F(1,3),F(1,3),F(2,3)])
    reject(lambda:validate_flow(3,e,p,[F(2,3),F(2,3),F(1,3)])) # balance passes; KVL fails
    reject(lambda:validate_flow(3,e,p,[F(0)]*3))
    reject(lambda:network(3,e[:1],p))
    c=dict(g=F('9.81'),h=F(1),unit='cm',digits=50); s=run('CLOCK.SHIFT',c,512)
    lo,hi=map(F,s['result']); check(0<lo<=hi and hi-lo<=F(1,10**50))
    check(s['status']=='PASS' and s['routes']==['integer-sqrt','polynomial-bisection'])
    check(clock(F('9.81'),F(1),'cm',50)==clock(F('9.81'),F(1,100),'m',50))
    check(clock(F(0),F(1),'cm',50)==(F(0),F(0)))
    check(clock(F('9.81'),F(1),'cm',50)==(lo,hi))
    check((1+2*float(lo))**.5-1==0)
    check(run('CLOCK.SHIFT',c,511)['status']=='UNRESOLVED_BUDGET')
    reject(lambda:run('CLOCK.SHIFT',dict(c,unit='s'),512))
    reject(lambda:run('CLOCK.SHIFT',dict(c,digits=101),512))
    reject(lambda:run('CLOCK.SHIFT',dict(c,h=F(-1)),512))
    reject(lambda:run('UNKNOWN',{},100000))
    print(f'ARD V04 PASS {count} controls; GRID 14/20 exact dual and residual; clock=[{float(lo):.12g},{float(hi):.12g}] width<=1e-50')
    print('GRID evidence',r['sha256'],'CLOCK evidence',s['sha256'])

if __name__=='__main__': selftest()
