"""CB-221: certificate-bound review and dependency replay; provisional, no release authority."""
import hashlib
import json
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec


def need(ok, why):
    if not ok:
        raise ValueError(why)


def pin(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(',', ':'),
                                     ensure_ascii=True, allow_nan=False).encode()).hexdigest()


def checker():
    path = Path(__file__).with_name('omega_ard_v05.py')
    need(hashlib.sha256(path.read_bytes()).hexdigest() ==
         'b19895afcdf0332455c574680f91164b78c6da094f567fb87b37b7feccb78d5b', 'checker pin')
    spec = spec_from_file_location('checker', path)
    m = module_from_spec(spec); spec.loader.exec_module(m)
    return m.verify


def replay(policy, policy_pin, events, head_pin, trusted_reviews, store):
    """All pins must be obtained independently; a digest is not an identity signature."""
    need(pin(policy) == policy_pin and type(policy) is dict and 0 < len(policy) <= 64, 'policy')
    need(type(events) is list and len(events) <= 512, 'events')
    need((pin(events[-1]) if events else 'GENESIS') == head_pin, 'head')
    for t, p in policy.items():
        need(type(t) is str and t and set(p) == {'request','producer','reviewer','deps'}, 'task schema')
        need(p['producer'] != p['reviewer'] and type(p['deps']) is list and set(p['deps']) <= set(policy), 'policy constraints')
    pending, done = set(policy), set()
    while pending:
        ready = {t for t in pending if set(policy[t]['deps']) <= done}
        need(bool(ready), 'cycle'); done |= ready; pending -= ready
    verify = checker(); state = {t:'open' for t in policy}; bound = {}; prev = 'GENESIS'
    for seq, e in enumerate(events, 1):
        need(set(e) == {'seq','prev','task','action','actor','cert'}, 'event schema')
        need(type(e['seq']) is int and e['seq'] == seq and e['prev'] == prev, 'chain')
        t, action, actor, h = (e[k] for k in ('task','action','actor','cert'))
        need(t in policy and h in store, 'reference'); p = policy[t]; raw = store[h]
        need(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == h, 'certificate digest')
        need(verify(raw, p['request'])['status'] == 'MATHEMATICAL_PASS', 'certificate')
        if action == 'submit':
            need(state[t] == 'open' and actor == p['producer'], 'submit')
            need(all(state[d] == 'reviewed' for d in p['deps']), 'prerequisites')
            state[t] = 'submitted'; bound[t] = h
        elif action == 'review':
            need(state[t] == 'submitted' and bound[t] == h, 'review binding')
            need(actor == p['reviewer'] and pin(e) in trusted_reviews, 'review pin')
            need(all(state[d] == 'reviewed' for d in p['deps']), 'prerequisites')
            state[t] = 'reviewed'
        elif action == 'revoke':
            need(state[t] == 'reviewed' and bound[t] == h, 'revoke binding')
            need(actor == p['reviewer'] and pin(e) in trusted_reviews, 'revocation pin')
            affected = {t}
            while True:
                more = affected | {k for k in policy if set(policy[k]['deps']) & affected}
                if more == affected: break
                affected = more
            for k in affected:
                state[k] = 'open'; bound.pop(k, None)
        else:
            raise ValueError('action')
        prev = pin(e)
    return state


def selftest():
    root = Path(__file__).parent
    raw = (root/'ard_v05_clock.json').read_bytes(); h = hashlib.sha256(raw).hexdigest()
    grid = (root/'ard_v05_grid.json').read_bytes(); gh = hashlib.sha256(grid).hexdigest()
    store = {h:raw, gh:grid}; q = pin(json.loads(raw)['request']); gq = pin(json.loads(grid)['request'])
    policy = {t:dict(request=r,producer='A',reviewer='B',deps=d) for t,r,d in
              [('clock',q,[]),('grid',gq,['clock']),('other',gq,[])]}
    pp = pin(policy); events = []; reviews = set(); count = 0
    def add(t,a,cert,actor):
        e = dict(seq=len(events)+1,prev=pin(events[-1]) if events else 'GENESIS',task=t,action=a,actor=actor,cert=cert)
        events.append(e)
        if a != 'submit': reviews.add(pin(e))
    def run(es=events, rs=reviews, st=store, po=policy):
        return replay(po,pp,es,pin(es[-1]) if es else 'GENESIS',rs,st)
    def check(ok):
        nonlocal count
        need(ok,'control'); count += 1
    def reject(fn):
        nonlocal count
        try: fn()
        except ValueError: count += 1
        else: raise RuntimeError('invalid replay accepted')
    add('clock','submit',h,'A'); check(run()['clock']=='submitted')
    add('clock','review',h,'B'); check(run()['clock']=='reviewed')
    reject(lambda:run(rs=set()))
    add('grid','submit',gh,'A'); add('grid','review',gh,'B')
    add('other','submit',gh,'A'); add('other','review',gh,'B')
    check(set(run().values())=={'reviewed'})
    check(run(es=json.loads(json.dumps(events)))==run())
    reject(lambda:run(st={h:raw+b'\n',gh:grid}))
    reject(lambda:run(po={}))
    reject(lambda:replay(policy,pp,events[:-1],pin(events[-1]),reviews,store))
    bad=[dict(events[0],cert=gh)]; reject(lambda:run(es=bad))
    add('clock','revoke',h,'B'); check(run()=={'clock':'open','grid':'open','other':'reviewed'})
    reject(lambda:run(rs=reviews-{pin(events[-1])}))
    add('grid','submit',gh,'A'); reject(run); events.pop()
    add('clock','submit',h,'A'); add('clock','review',h,'B')
    add('grid','submit',gh,'A'); add('grid','review',gh,'B')
    check(set(run().values())=={'reviewed'})
    print(f'ARD V06 PASS {count} controls; certificate-bound review and revocation')


if __name__ == '__main__':
    selftest()
