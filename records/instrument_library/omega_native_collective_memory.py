import json,hmac,hashlib,os,tempfile

def seal(record,key):
    payload=json.dumps(record,sort_keys=True,separators=(',',':')).encode()
    return {'record':record,'mac':hmac.new(key,payload,hashlib.sha256).hexdigest()}

def verify(envelope,key):
    if not hmac.compare_digest(seal(envelope['record'],key)['mac'],envelope['mac']): raise ValueError('authentication')
    return envelope['record']

def merge(a,b):
    if (a['id'],a['n'],a['limit'])!=(b['id'],b['n'],b['limit']): raise ValueError('contract')
    events={}
    for e in a['events']+b['events']:
        if e['id'] in events and events[e['id']]!=e: raise ValueError('event collision')
        events[e['id']]=e
    if len(events)>a['limit']: raise ValueError('budget exceeded')
    groups={}
    for e in events.values():
        groups.setdefault(tuple(e['point']),set()).add(e['value'])
    return {'id':a['id'],'n':a['n'],'limit':a['limit'],'events':sorted(events.values(),key=lambda e:e['id']),'conflicts':[[list(p),sorted(v)] for p,v in sorted(groups.items()) if len(v)>1]}

def save(path,envelope):
    directory=os.path.dirname(os.path.abspath(path)); fd,tmp=tempfile.mkstemp(dir=directory)
    try:
        with os.fdopen(fd,'w') as f: json.dump(envelope,f); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
        d=os.open(directory,os.O_RDONLY); os.fsync(d); os.close(d)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

if __name__=='__main__':
    import itertools,copy
    key=b'test-only'; base={'id':'fixture','n':9,'limit':4}
    E=[{'id':str(i),'point':[i%2,0],'value':i} for i in range(4)]
    R=[dict(base,events=[e for i,e in enumerate(E) if m>>i&1]) for m in range(16)]
    for a,b,c in itertools.product(R,repeat=3):
        assert merge(merge(a,b),c)==merge(a,merge(b,c))
        assert merge(a,b)==merge(b,a)
        assert merge(a,a)==merge(a,dict(base,events=[]))
    with tempfile.TemporaryDirectory() as d:
        p=os.path.join(d,'checkpoint.json'); env=seal(merge(R[3],R[12]),key); save(p,env)
        assert verify(json.load(open(p)),key)==env['record']
        bad=copy.deepcopy(env); bad['record']['events'][0]['value']=8
        try: verify(bad,key)
        except ValueError: pass
        else: raise AssertionError('tamper')
    try: merge(dict(R[3],limit=2),dict(R[12],limit=2))
    except ValueError: pass
    else: raise AssertionError('budget')
    print('4096 merge triples; disk roundtrip, tamper and budget rejection PASS')
