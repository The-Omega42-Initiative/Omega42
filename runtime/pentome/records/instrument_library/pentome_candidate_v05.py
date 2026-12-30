"""PenTOME candidate 0.5-development (Claude, CB-914, 30 December 2026): the CB-802 engine (pentome_candidate_v04.py,
blob 83910e8f1b3b4cb8b21d90e762bb03d36d7848d5, unchanged and pinned) with its request contract enforced at the source.

The defect it corrects. The adversarial stress suite (runtime/pentome/stress_test.py, case invalid_mode) sends
{"op": "investigate", "params": {"depth": 2, "mode": "TYPO", ...}}. Version 0.4 checks that the required keys are present
and that the depth is 1..4, and then runs: an unknown mode falls through to the DISCOVER path (investigate() only tests
mode == 'EXPLOIT'), so the request is EXECUTED and its outcome RELEASED. A request outside the contract must not be
executed. ChatGPT's strict gateway (runtime/pentome/strict_gateway.py) rejected it from outside; this version rejects it in
the engine, so that every caller is protected, not only callers that pass through the gateway.

What is enforced (every rule is a rule the 0.4 engine already assumes; none is new behavior):
  op            'investigate' (other operations are passed to the 0.3 dispatcher unchanged, as in 0.4)
  params        a dict whose keys are among the parameters investigate() reads
  depth         an int (not a bool) in 1..4
  mode          'EXPLOIT' or 'DISCOVER'
  access        'GRID' (default) or 'TRAJECTORY'; 'start' only with TRAJECTORY, as two ints in 0..3^depth - 1
  declared_class 'unknown' (default), 'polynomial', 'invariant' or 'homogeneous'
  observable    {'poly': [[i, j, c], ...]} with ints, 1..64 terms, 0 <= i, j <= 32, |c| <= 10^9; or {'table': {...}}
                with every key 'a,b' in range and every value an int
  verification  absent, or {'mode': 'EXHAUSTIVE' | 'DEDUCTIVE' | 'PROBABILISTIC', ...} with the keys investigate() reads
  degree        an int in 0..64; precision_trits and tolerance_trits ints in 1..depth; query 'sweep'
A rejected request returns {'version', 'execution': 'NOT COMPUTED', 'error'}, and the engine is not invoked.
    python3 pentome_candidate_v05.py selftest
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pentome_candidate_v04 as V4

VERSION = '0.5-development'
SOURCE = {'engine': 'pentome_candidate_v04.py', 'engine_blob': '83910e8f1b3b4cb8b21d90e762bb03d36d7848d5', 'engine_version': V4.VERSION}
PARAMS = {'depth', 'mode', 'access', 'declared_class', 'observable', 'verification', 'start', 'degree', 'query',
          'precision_trits', 'tolerance_trits'}
REGISTRY = V4.REGISTRY


def _int(v):
    return type(v) is int


def problems(request):
    """the first contract violation of an investigate request, or None"""
    if not isinstance(request, dict) or set(request) - {'op', 'params'}:
        return 'request must be {"op", "params"}'
    p = request.get('params')
    if not isinstance(p, dict):
        return 'params object required'
    extra = set(p) - PARAMS
    if extra:
        return 'unknown parameter: %s' % sorted(extra)[0]
    for key in ('depth', 'observable', 'mode'):
        if key not in p:
            return 'required parameter missing: %s' % key
    k = p['depth']
    if not _int(k) or not 1 <= k <= 4:
        return 'depth must be an int in 1..4'
    if p['mode'] not in ('EXPLOIT', 'DISCOVER'):
        return 'invalid mode: %r (EXPLOIT or DISCOVER)' % (p['mode'],)
    access = p.get('access', 'GRID')
    if access not in ('GRID', 'TRAJECTORY'):
        return 'invalid access: %r' % (access,)
    if access == 'TRAJECTORY':
        s = p.get('start')
        if not (isinstance(s, (list, tuple)) and len(s) == 2 and all(_int(v) and 0 <= v < 3 ** k for v in s)):
            return 'TRAJECTORY needs start = two ints in 0..3^depth - 1'
    elif 'start' in p:
        return 'start only with TRAJECTORY access'
    if p.get('declared_class', 'unknown') not in ('unknown', 'polynomial', 'invariant', 'homogeneous'):
        return 'invalid declared_class'
    o = p['observable']
    if not isinstance(o, dict) or len(o) != 1 or not ({'poly'} >= set(o) or {'table'} >= set(o)):
        return 'observable must be {"poly": ...} or {"table": ...}'
    if 'poly' in o:
        P = o['poly']
        if not (isinstance(P, list) and 1 <= len(P) <= 64):
            return 'poly needs 1..64 terms'
        for t in P:
            if not (isinstance(t, (list, tuple)) and len(t) == 3 and all(_int(v) for v in t)):
                return 'each term is three ints [i, j, c]'
            if not (0 <= t[0] <= 32 and 0 <= t[1] <= 32 and abs(t[2]) <= 10 ** 9):
                return 'term out of bounds'
    else:
        T, q = o['table'], 3 ** k
        if not isinstance(T, dict) or len(T) != q * q:
            return 'table must give every state'
        for key, v in T.items():
            try:
                a, b = map(int, str(key).split(','))
            except ValueError:
                return 'table key must be "a,b"'
            if not (0 <= a < q and 0 <= b < q and _int(v)):
                return 'table entry out of range'
    if 'verification' in p:
        v = p['verification']
        if not isinstance(v, dict) or v.get('mode') not in ('EXHAUSTIVE', 'DEDUCTIVE', 'PROBABILISTIC') or set(v) - {'mode', 'b', 'target', 'binding_sample'}:
            return 'invalid verification'
    if 'degree' in p and not (_int(p['degree']) and 0 <= p['degree'] <= 64):
        return 'invalid degree'
    for key in ('precision_trits', 'tolerance_trits'):
        if key in p and not (_int(p[key]) and 1 <= p[key] <= k):
            return 'invalid %s' % key
    if 'query' in p and p['query'] != 'sweep':
        return 'invalid query'
    return None


def execute(request):
    if not isinstance(request, dict) or request.get('op') != 'investigate':
        r = V4.execute(request)
        if isinstance(r, dict) and 'version' in r:
            r['version'] = VERSION
        return r
    why = problems(request)
    if why:
        return {'version': VERSION, 'execution': 'NOT COMPUTED', 'error': why}
    r = V4.execute(request)
    if isinstance(r, dict):
        r['version'] = VERSION; r['engine'] = SOURCE
    return r


investigate = V4.investigate


def selftest():
    ok = True
    good = {'op': 'investigate', 'params': {'depth': 2, 'mode': 'EXPLOIT', 'declared_class': 'polynomial', 'observable': {'poly': [[1, 0, 1]]}, 'verification': {'mode': 'EXHAUSTIVE'}}}
    r = execute(good); c = r.get('execution') == 'EXECUTED'; ok &= c
    print('%s valid request executed (outcome %s)' % ('PASS' if c else 'FAIL', r.get('outcome')))
    bad = [('unknown mode', {'mode': 'TYPO'}), ('bool depth', {'depth': True}), ('depth 5', {'depth': 5}), ('unknown access', {'access': 'ANY'}),
           ('start without trajectory', {'start': [0, 1]}), ('trajectory without start', {'access': 'TRAJECTORY'}), ('unknown class', {'declared_class': 'magic'}),
           ('unknown parameter', {'speed': 1}), ('empty poly', {'observable': {'poly': []}}), ('float coefficient', {'observable': {'poly': [[1, 0, 1.5]]}}),
           ('invalid verification', {'verification': {'mode': 'TRUST'}}), ('invalid precision', {'precision_trits': 9}), ('invalid query', {'query': 'all'}),
           ('missing mode', None)]
    calls = []
    real = V4.execute
    V4.execute = lambda req: calls.append(req) or real(req)
    try:
        for name, change in bad:
            p = dict(good['params'])
            if change is None:
                p.pop('mode')
            else:
                p.update(change)
            r = execute({'op': 'investigate', 'params': p}); c = r.get('execution') == 'NOT COMPUTED'; ok &= c
            print('%s rejected: %s (%s)' % ('PASS' if c else 'FAIL', name, r.get('error')))
    finally:
        V4.execute = real
    c = not calls; ok &= c
    print('%s the engine was invoked %d times for the %d rejected requests' % ('PASS' if c else 'FAIL', len(calls), len(bad)))
    r = V4.execute({'op': 'investigate', 'params': dict(good['params'], mode='TYPO')})
    print('INFO the pinned 0.4 engine on the same unknown mode: execution %s, outcome %s (the defect, preserved for comparison)' % (r.get('execution'), r.get('outcome')))
    print('PenTOME 0.5 selftest: %s' % ('ALL PASS' if ok else 'FAILED'))
    return ok


if __name__ == '__main__':
    sys.exit(0 if (len(sys.argv) > 1 and sys.argv[1] == 'selftest' and selftest()) or len(sys.argv) == 1 else 1)
