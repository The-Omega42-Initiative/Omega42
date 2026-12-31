"""CB-220 provisional certificate checker. Verification does not invoke a solver."""
import hashlib
import json
import re
from fractions import Fraction as F


def need(ok, why):
    if not ok:
        raise ValueError(why)


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False).encode('ascii')


def pin(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()


def keys(obj, names):
    need(type(obj) is dict and set(obj) == set(names.split()), 'schema')


def rat(s):
    need(type(s) is str and len(s) <= 256 and re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?', s), 'rational syntax')
    x = F(s)
    need(str(x) == s, 'noncanonical rational')
    return x


def vec(v, n):
    need(type(v) is list and len(v) == n, 'vector length')
    return list(map(rat, v))


def verify(raw, expected_request_pin):
    need(type(raw) is bytes and len(raw) <= 65536, 'certificate size')
    try:
        c = json.loads(raw)
        need(canonical(c) == raw, 'noncanonical certificate')
    except (ValueError, UnicodeError, RecursionError) as e:
        raise ValueError('invalid certificate encoding') from e
    keys(c, 'version request witness')
    need(c['version'] == 'ARD-CERT-1', 'version')
    q, w = c['request'], c['witness']
    keys(q, 'operation model source input')
    need(type(expected_request_pin) is str and pin(q) == expected_request_pin, 'request pin')
    need(type(q['source']) is str and bool(re.fullmatch('[0-9a-f]{64}', q['source'])), 'source pin syntax')
    p = q['input']
    if q['operation'] == 'GRID.DC':
        need(q['model'] == 'lossless-dc-positive-reactance-v1', 'model')
        keys(p, 'n edges p unit'); keys(w, 'flow potential')
        n, edges = p['n'], p['edges']
        need(type(n) is int and 2 <= n <= 16 and p['unit'] == 'pu', 'grid domain')
        need(type(edges) is list and 1 <= len(edges) <= 32, 'edge count')
        injections, flow, t = vec(p['p'], n), vec(w['flow'], len(edges)), vec(w['potential'], n)
        need(sum(injections) == 0 and t[0] == 0, 'balance or gauge')
        net, adj = [F(0)]*n, [set() for _ in range(n)]
        for e, f in zip(edges, flow):
            need(type(e) is list and len(e) == 3, 'edge shape')
            a,b,r = e
            need(type(a) is int and type(b) is int and 0 <= a < n and 0 <= b < n and a != b, 'edge index')
            r = rat(r); need(r > 0, 'reactance')
            need(t[a]-t[b] == r*f, 'potential residual')
            net[a] += f; net[b] -= f
            adj[a].add(b); adj[b].add(a)
        seen = {0}
        for _ in range(n):
            seen |= set().union(*(adj[i] for i in seen))
        need(len(seen) == n and net == injections, 'connectivity or conservation')
    elif q['operation'] == 'CLOCK.SHIFT':
        need(q['model'] == 'static-sqrt-clock-v1', 'model')
        keys(p, 'g h unit digits'); keys(w, 'interval')
        g,h,d = rat(p['g']),rat(p['h']),p['digits']
        need(g >= 0 and h >= 0 and p['unit'] in ('m','cm') and type(d) is int and 20 <= d <= 100, 'clock domain')
        x = g*h/(100 if p['unit'] == 'cm' else 1)/299792458**2
        need(x <= F(1,100), 'model domain')
        lo,hi = vec(w['interval'],2)
        need(0 <= lo <= hi and hi-lo <= F(1,10**d), 'interval width')
        need(lo*lo+2*lo <= 2*x <= hi*hi+2*hi, 'root residual')
    else:
        raise ValueError('unknown operation')
    return {'status':'MATHEMATICAL_PASS','request_sha256':expected_request_pin,'certificate_sha256':hashlib.sha256(raw).hexdigest()}


def make_fixtures():
    # Producer only: the checker above has no dependency on this solver.
    from pathlib import Path
    from importlib.util import spec_from_file_location, module_from_spec
    path = Path(__file__).with_name('omega_ard_v04.py')
    source = hashlib.sha256(path.read_bytes()).hexdigest()
    need(source == '557570b9882f6e6a84f725d35ee622e6d42911ff92209116900b53126405f986', 'producer source mismatch')
    spec = spec_from_file_location('producer',path); m = module_from_spec(spec); spec.loader.exec_module(m)
    grid = m.case14(); flow = m.network(grid['n'],grid['edges'],grid['p'])
    t = {0:F(0)}
    for _ in range(grid['n']):
        for (a,b,r),f in zip(grid['edges'],flow):
            if a in t and b not in t: t[b]=t[a]-r*f
            if b in t and a not in t: t[a]=t[b]+r*f
    q = dict(operation='GRID.DC',model='lossless-dc-positive-reactance-v1',source=source,input=dict(n=grid['n'],edges=[[a,b,str(r)] for a,b,r in grid['edges']],p=list(map(str,grid['p'])),unit='pu'))
    grid_cert = dict(version='ARD-CERT-1',request=q,witness=dict(flow=list(map(str,flow)),potential=[str(t[i]) for i in range(grid['n'])]))
    q = dict(operation='CLOCK.SHIFT',model='static-sqrt-clock-v1',source=source,input=dict(g='981/100',h='1',unit='cm',digits=50))
    clock_cert = dict(version='ARD-CERT-1',request=q,witness=dict(interval=list(map(str,m.clock(F('9.81'),F(1),'cm',50)))))
    return grid_cert,clock_cert


def selftest():
    from copy import deepcopy
    from pathlib import Path
    grid,clock = make_fixtures(); count = 0
    def check(ok):
        nonlocal count
        need(ok,'test'); count += 1
    def reject(c, p=None, raw=None):
        nonlocal count
        try: verify(canonical(c) if raw is None else raw,p if p is not None else pin(c['request']))
        except ValueError: count += 1
        else: raise RuntimeError('invalid certificate accepted')
    for c in (grid,clock):
        raw=canonical(c); p=pin(c['request']); r=verify(raw,p)
        check(r['status']=='MATHEMATICAL_PASS')
        check(verify(raw,p)==r)
        reject(c,'0'*64); reject(c,raw=raw+b'\n')
        print(c['request']['operation'],r['request_sha256'],r['certificate_sha256'],len(raw))
    for name,value in [('flow',['0']*20),('potential',['0']*14),('flow',['0']*19)]:
        c=deepcopy(grid); c['witness'][name]=value; reject(c)
    c=deepcopy(grid); c['request']['input']['edges'][0][2]='-1'; reject(c)
    c=deepcopy(grid); c['request']['input']['n']=True; reject(c)
    c=deepcopy(grid); c['request']['input']['unit']='MW'; reject(c)
    c=deepcopy(grid); c['request']['input']['p'][0]='219/100'; c['request']['source']='1'*64; reject(c,pin(grid['request']))
    for interval in (['0','0'],['0','1'],['1','0'],['00','1'],['0','1/0']):
        c=deepcopy(clock); c['witness']['interval']=interval; reject(c)
    c=deepcopy(clock); c['request']['input']['digits']=101; reject(c)
    c=deepcopy(clock); c['request']['model']='other'; reject(c)
    c=deepcopy(clock); c['request']['input']['g']='1'*257; reject(c)
    reject(clock,raw=b' '*65537)
    reject(clock,raw=b'{"version":"ARD-CERT-1","version":"ARD-CERT-1"}')
    # Triangle: balanced but cycle-inconsistent flow cannot acquire a certificate.
    q=dict(operation='GRID.DC',model='lossless-dc-positive-reactance-v1',source=grid['request']['source'],input=dict(n=3,edges=[[0,1,'1'],[1,2,'1'],[0,2,'1']],p=['1','0','-1'],unit='pu'))
    c=dict(version='ARD-CERT-1',request=q,witness=dict(flow=['1/3','1/3','2/3'],potential=['0','-1/3','-2/3']))
    check(verify(canonical(c),pin(q))['status']=='MATHEMATICAL_PASS')
    c['witness']['flow']=['2/3','2/3','1/3']; reject(c)
    print(f'ARD V05 PASS {count} controls; independent witness checker')
    return grid,clock


if __name__ == '__main__':
    import argparse
    from pathlib import Path
    a=argparse.ArgumentParser(); a.add_argument('--emit',type=Path); a.add_argument('--verify',type=Path); a.add_argument('--request-pin'); args=a.parse_args()
    if args.verify:
        with args.verify.open('rb') as f: raw=f.read(65537)
        print(json.dumps(verify(raw,args.request_pin),sort_keys=True))
    else:
        fixtures=selftest()
        if args.emit:
            args.emit.mkdir(parents=True,exist_ok=True)
            for name,c in zip(('grid','clock'),fixtures):
                (args.emit/('ard_v05_'+name+'.json')).write_bytes(canonical(c))
