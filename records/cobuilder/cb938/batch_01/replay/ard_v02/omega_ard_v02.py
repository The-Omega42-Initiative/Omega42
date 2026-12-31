"""Provisional ΩARD v0.2: pinned replay plus typed TOME operations; stdlib only."""
import hashlib
import json
from decimal import Decimal, localcontext
from fractions import Fraction


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                     ensure_ascii=True, allow_nan=False).encode()).hexdigest()


def append(events, task, action, artifact, actor):
    event = dict(seq=len(events)+1, prev=digest(events[-1]) if events else 'GENESIS',
                 task=task, action=action, artifact=artifact, actor=actor)
    return [*events, event]


def replay(policy, policy_pin, events, head_pin, review_pins, artifacts):
    """Pins must arrive over an independently trusted channel, not the event log."""
    need(digest(policy) == policy_pin, 'policy pin')
    need((digest(events[-1]) if events else 'GENESIS') == head_pin, 'head pin')
    need(isinstance(policy, dict) and bool(policy), 'empty policy')
    state = {t: 'open' for t in policy}
    submitted = {}
    prev = 'GENESIS'
    for n, e in enumerate(events, 1):
        need(set(e) == {'seq','prev','task','action','artifact','actor'}, 'event schema')
        need(type(e['seq']) is int and e['seq'] == n and e['prev'] == prev, 'chain')
        t, a, h, actor = (e[k] for k in ('task','action','artifact','actor'))
        need(t in policy and h in artifacts and digest(artifacts[h]) == h, 'artifact')
        p = policy[t]
        need(p['baseline'] == artifacts[h]['baseline'] and artifacts[h]['task'] == t, 'artifact context')
        if a == 'submit':
            need(state[t] == 'open' and actor == p['producer'], 'submit transition')
            need(all(state[d] == 'verified' for d in p['deps']), 'dependency')
            state[t], submitted[t] = 'submitted', h
        elif a == 'verify':
            need(state[t] == 'submitted' and submitted[t] == h, 'verify transition')
            need(actor == p['reviewer'] and actor != p['producer'], 'reviewer')
            need(digest(e) in review_pins, 'independent review pin')
            need(artifacts[h]['result'] == 'PASS', 'failed evidence')
            state[t] = 'verified'
        else:
            raise ValueError('action')
        prev = digest(e)
    gates = sorted(t for t in policy if policy[t]['critical'] and state[t] != 'verified')
    return {'states': state, 'gates': gates, 'head': prev}


def operate(op, args):
    """Explicit typed request, not natural-language interpretation or canonical navigation."""
    if op == 'UNIT.IMPULSE':
        value, source, target = args
        need(type(value) is Fraction, 'exact Fraction required')
        scales = {'N*s': Fraction(1), 'lbf*s': Fraction('4.4482216152605')}
        need(source in scales and target in scales, 'impulse unit required')
        return value * scales[source] / scales[target]
    if op == 'CLOCK.SHIFT':
        g, height, unit, places = args
        need(type(g) is str and type(height) is str and unit in ('m','cm'), 'decimal/unit')
        need(type(places) is int and 10 <= places <= 100, 'precision budget')
        with localcontext() as c:
            c.prec = places + 12
            g, height = Decimal(g), Decimal(height)
            need(g.is_finite() and height.is_finite(), 'finite inputs')
            x = g * height / (100 if unit == 'cm' else 1) / Decimal(299792458)**2
            need(abs(x) <= Decimal('.01'), 'weak-field domain')
            z = 2*x / ((1+2*x).sqrt()+1)
            c.prec = places
            return +z
    if op == 'STATE.CLOSURE':
        phase, representation = args
        need(type(phase) is int and representation in ('source','antipodal'), 'phase/representation')
        states = [(a,b) for a in range(9) for b in range(9)]
        def rep(x):
            return min(x, tuple(-v % 9 for v in x)) if representation == 'antipodal' else x
        fixed = 0
        for x in set(map(rep, states)):
            y = x
            for _ in range(phase % 24):
                y = (y[1], sum(y)%9)
            fixed += rep(y) == x
        return fixed
    raise ValueError('unsupported operation')


def selftest():
    count = 0
    def check(ok):
        nonlocal count
        need(ok, 'test failed')
        count += 1
    def reject(fn):
        nonlocal count
        try:
            fn()
        except ValueError:
            count += 1
        else:
            raise RuntimeError('negative control accepted')
    policy = {'TOME': dict(critical=True, baseline='f6be2cc9', producer='A', reviewer='B', deps=[])}
    pp = digest(policy)
    artifact = dict(task='TOME', baseline='f6be2cc9', result='PASS', output='fixture')
    h = digest(artifact)
    store = {h:artifact}
    s = append([], 'TOME','submit',h,'A')
    v = append(s,'TOME','verify',h,'B')
    pin = digest(v[-1])
    run = lambda e, head, reviews, a=store, p=policy: replay(p, pp, e, head, reviews, a)
    check(run(s,digest(s[-1]),set())['gates'] == ['TOME'])
    check(run(v,pin,{pin})['gates'] == [])
    check(run(v,pin,{pin}) == run(json.loads(json.dumps(v)),pin,{pin}))
    reject(lambda: run(v,pin,set()))
    reject(lambda: run(s,pin,{pin}))
    reject(lambda: run(v,pin,{pin},{h:dict(artifact,output='tampered')}))
    reject(lambda: run(v,pin,{pin},p={}))
    for change in (dict(task='OTHER'), dict(baseline='other'), dict(result='FAIL')):
        bad = dict(artifact, **change); bh = digest(bad)
        seq = append(append([], 'TOME','submit',bh,'A'),'TOME','verify',bh,'B')
        bp = digest(seq[-1])
        reject(lambda: run(seq,bp,{bp},{bh:bad}))
    forged = append(s,'TOME','verify',h,'A')
    reject(lambda: run(forged,digest(forged[-1]),{digest(forged[-1])}))
    broken = [dict(s[0],actor='X'),v[1]]
    reject(lambda: run(broken,pin,{pin}))
    check(operate('UNIT.IMPULSE',(Fraction(1),'lbf*s','N*s')) == Fraction('4.4482216152605'))
    check(operate('UNIT.IMPULSE',(Fraction('4.4482216152605'),'N*s','lbf*s')) == 1)
    reject(lambda: operate('UNIT.IMPULSE',(Fraction(1),'N','N*s')))
    reject(lambda: operate('UNIT.IMPULSE',(1.0,'N*s','N*s')))
    z = operate('CLOCK.SHIFT',('9.81','1','cm',50))
    check(z == operate('CLOCK.SHIFT',('9.81','.01','m',50)))
    check(z > 0 and (1+2*float(z))**.5-1 == 0)
    check(abs(z-operate('CLOCK.SHIFT',('9.81','1','cm',30))) < Decimal('1e-47'))
    reject(lambda: operate('CLOCK.SHIFT',('9.81','1','s',50)))
    reject(lambda: operate('CLOCK.SHIFT',('9.81','1','cm',101)))
    check([operate('STATE.CLOSURE',x) for x in [(12,'source'),(12,'antipodal'),(24,'source')]] == [1,41,81])
    reject(lambda: operate('STATE.CLOSURE',(12,'unknown')))
    reject(lambda: operate('UNKNOWN',()))
    print(f'ARD V02 PASS {count} controls; clock={z}; closure=1,41,81')


if __name__ == '__main__':
    selftest()
