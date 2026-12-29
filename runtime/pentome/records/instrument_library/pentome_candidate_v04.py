#!/usr/bin/env python3
"""PenTOME 0.4 development edition (CB-802 candidate): PenTOME 0.3 plus the integrated investigation of CB-801,
consolidated, with three changes requested on 23 December 2026:

  1. S6 verification is typed: DEDUCTIVE, EXHAUSTIVE, PROBABILISTIC or EXPLORATORY.  A probabilistic pass states
     P(detect) = 1 - C(N - b, s) / C(N, s) (uniform sampling without replacement, N eligible states, b incorrect
     states, s samples) and is never reported as proof.
  2. The EXPLOIT gate needs (a) a registered result (a ledger row) for the representation and (b) evidence that the
     result's assumptions hold for THIS observable, checked from its declared expression.  A black-box observable
     cannot be exploited.  An exploited result inherits the status of its provenance (PROPOSED stays PROPOSED).
  3. The access model enters the selection: GRID (any state may be observed) or TRAJECTORY (only the states of one
     orbit).  Under GRID a polynomial observable is fitted by the Kempner canonical form (CB-784) from a grid of
     I_k^2 states; under TRAJECTORY by OmegaSPECTRUM (CB-800).  (CB-801's selector used OmegaSPECTRUM under full
     access, where the Kempner grid needs fewer observations: corrected in CB-802.)

    execute(request)                      PenTOME 0.3 operations unchanged; 'investigate' added, serialisable: the
                                          observable is a declared polynomial [[i, j, c], ...] or a full table
    python3 pentome_candidate_v04.py qualify     qualification pilot (six arms, sealed truth, negative controls)
    python3 pentome_candidate_v04.py selftest
"""
import json, math, os, random, sys
from math import comb, factorial, gcd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pentome_candidate_v03 as V3
import pentome_integration_cb801 as E          # CB-801 engine: orbits, oracle, representations, anchors, classify

VERSION = '0.4-development'
ROOT = E.ROOT
REGISTRY = dict(V3.REGISTRY)
REGISTRY['investigate'] = ('Integrated investigation (CB-801/802)', ['depth', 'observable', 'mode'],
                           'depth 1..4; declared polynomial or full table; GRID or TRAJECTORY access; typed verification')
# representation -> ledger row whose result it applies, and the assumption it needs from the observable
BASIS = {'PROPAGATE': ('CB-783', 'invariant'), 'SYM': ('CB-783', 'homogeneous'),
         'SPECTRUM': ('CB-800', 'polynomial'), 'KEMPNER': ('CB-784', 'polynomial')}
VERIFICATION = ('DEDUCTIVE', 'EXHAUSTIVE', 'PROBABILISTIC', 'EXPLORATORY')


# ------------------------------------------------------------------ observables
def poly_eval(P, x, q):
    return sum(c * pow(x[0], i, q) * pow(x[1], j, q) for i, j, c in P) % q


def kempner_size(k):
    """I_k: the least i with 3^k | i!; canonical forms use (x)_i (y)_j with i, j < I_k"""
    i = 0
    while E.SP.v3(factorial(i), 99) < k:
        i += 1
    return i


def ff(x, i):
    return math.prod(x - m for m in range(i))


def poly_table_grid(P, k):
    q, I = 3 ** k, kempner_size(k)
    return {(a, b): poly_eval(P, (a, b), q) for a in range(I) for b in range(I)}


def same_function_on_grid(g, k):
    """a polynomial function mod 3^k is zero iff it vanishes on the Kempner grid (canonical form, CB-784)"""
    return all(v == 0 for v in g.values())


# ------------------------------------------------------------------ assumption evidence (EXPLOIT gate, part b)
def assumption_evidence(assumption, P, k, degree=None):
    """deductive checks on the declared expression; returns (holds, evidence text)"""
    q = 3 ** k
    if P is None:
        return False, 'black-box observable: no declared expression, assumptions cannot be checked'
    if not all(isinstance(t, list) and len(t) == 3 and all(type(v) is int and v >= 0 for v in t[:2]) and type(t[2]) is int for t in P):
        return False, 'declared expression is not a polynomial with integer coefficients'
    if assumption == 'polynomial':
        return True, 'declared expression is an integer polynomial (%d terms)' % len(P)
    if assumption == 'homogeneous':
        ds = {i + j for i, j, c in P if c % q}
        ok = ds == {degree}
        return ok, 'monomial degrees %s against declared degree %s' % (sorted(ds), degree)
    if assumption == 'invariant':
        I = kempner_size(k)
        g = {(a, b): (poly_eval(P, E.law((a, b), q), q) - poly_eval(P, (a, b), q)) % q for a in range(I) for b in range(I)}
        ok = same_function_on_grid(g, k)
        return ok, 'f o T - f %s on the %dx%d Kempner grid, hence %s as a function mod %d' % (
            'vanishes' if ok else 'does not vanish', I, I, 'zero' if ok else 'nonzero', q)
    return False, 'unknown assumption'


def provenance_row(rep, ledger):
    row_id = BASIS[rep][0]
    row = ledger.get(row_id)
    return (row is not None), row_id, (row or {}).get('status')


# ------------------------------------------------------------------ verification sampling (S6)
def p_detect(N, b, s):
    """exact probability that s states drawn uniformly without replacement from N eligible states, b of them
    incorrect, include at least one incorrect state"""
    if b <= 0:
        return 0.0
    if s > N - b:
        return 1.0
    return 1 - comb(N - b, s) / comb(N, s)


def sample_size(N, b, target):
    """least s with p_detect(N, b, s) >= target"""
    lo, hi = 0, N
    while lo < hi:
        mid = (lo + hi) // 2
        if p_detect(N, b, mid) >= target: hi = mid
        else: lo = mid + 1
    return lo


# ------------------------------------------------------------------ Kempner fit (GRID access)
def rep_kempner(obs, k):
    q, I = 3 ** k, kempner_size(k)
    e = {}
    vals = {(a, b): obs((a, b)) for a in range(I) for b in range(I)}
    consistent = True
    for s in range(2 * I - 1):
        for i in range(I):
            j = s - i
            if not 0 <= j < I:
                continue
            r = (vals[(i, j)] - sum(e[(i2, j2)] * ff(i, i2) * ff(j, j2) for i2 in range(i + 1) for j2 in range(j + 1)
                                    if (i2, j2) != (i, j) and (i2, j2) in e)) % q
            D = factorial(i) * factorial(j); g = gcd(D, q)
            if r % g:
                consistent = False; e[(i, j)] = 0; continue
            e[(i, j)] = (r // g) * pow(D // g, -1, q // g) % (q // g) if q // g > 1 else 0
    table = {(a, b): sum(c * ff(a, i) * ff(b, j) for (i, j), c in e.items() if c) % q for a in range(q) for b in range(q)}
    nz = [c for c in e.values() if c]
    storage = sum(max(1, round(math.log(q // gcd(q, factorial(i) * factorial(j)), 3))) for (i, j), c in e.items() if c)
    mults = sum(1 for c in e.values() if c) * q * q
    return table, I * I, len(nz), storage, mults, consistent


# ------------------------------------------------------------------ the investigation (consolidated)
def investigate(p, f=None, ledger=None, rng_seed=1, law=None, skip_verify=False, skip_gate=False):
    """p: depth, observable {'poly': [[i, j, c], ...]} or {'table': ...} or None (black box, f given in-process),
    declared_class, degree, mode, access ('GRID' / 'TRAJECTORY' with 'start'), tolerance_trits, precision_trits,
    verification {'mode': ..., 'b': ..., 'target': ...}"""
    k = int(p['depth']); q = 3 ** k
    tr = {'version': VERSION, 'request_sha256': V3.digest(p), 'stages': []}
    st = lambda name, **kw: tr['stages'].append(dict(stage=name, **kw))
    P = (p.get('observable') or {}).get('poly')
    if f is None:
        if P is not None:
            f = lambda x: poly_eval(P, x, q)
        elif (p.get('observable') or {}).get('table') is not None:
            T = {tuple(map(int, key.split(','))): v for key, v in p['observable']['table'].items()}
            f = lambda x: T[x]
    oracle = E.Oracle(f, k, p.get('precision_trits'), seed=rng_seed)
    seen = set()
    def obs(x):
        seen.add(x); return oracle(x)
    obs.v_eta = oracle.v_eta
    access = p.get('access', 'GRID'); mode = p.get('mode', 'DISCOVER')
    cls = p.get('declared_class', 'unknown'); d = p.get('degree')
    st('S0 INTAKE', depth=k, mode=mode, access=access, declared_class=cls, degree=d)
    law_fn = law or E.law
    def orbits_by(lawf):
        seen, out = set(), []
        for a in range(q):
            for b in range(q):
                if (a, b) in seen: continue
                o, x = [], (a, b)
                while x not in seen:
                    seen.add(x); o.append(x); x = lawf(x, q)
                out.append(o)
        return out
    O = orbits_by(law_fn)
    if access == 'TRAJECTORY':
        start = tuple(p.get('start', (1, 0)))
        O = [o for o in O if start in o]
        o = O[0]; i0 = o.index(start); O = [o[i0:] + o[:i0]]
    targets = [x for o in O for x in o]
    census = sorted(len(o) for o in orbits_by(law_fn))
    native = sorted(len(o) for o in E.orbits(k))
    law_ok = census == native
    st('S2 OmegaNATIVE', orbits_in_scope=len(O), states_in_scope=len(targets),
       census='matches the native law' if law_ok else 'DOES NOT match the native law: native representations are not applicable')
    # S3 selection and the strengthened gate
    if mode == 'EXPLOIT':
        rep = {'invariant': 'PROPAGATE', 'homogeneous': 'SYM' if p.get('query') == 'sweep' else ('SPECTRUM' if access == 'TRAJECTORY' else 'KEMPNER'),
               'polynomial': 'SPECTRUM' if access == 'TRAJECTORY' else 'KEMPNER'}.get(cls)
        if rep is None:
            st('S3 OmegaBASIS', decision='REFUSED', reason='no representation for class %r' % cls); tr['outcome'] = 'REFUSED'; return tr
        ok_row, row_id, row_status = provenance_row(rep, ledger or {})
        ok_ass, ev = assumption_evidence(BASIS[rep][1], P, k, d)
        if skip_gate:
            ok_row, ok_ass, ev = True, True, 'GATE SKIPPED (arm without assumption evidence)'
        elif rep != 'KEMPNER' and not law_ok:
            ok_ass, ev = False, 'the orbit census contradicts the native law, so %s does not apply' % BASIS[rep][0]
        if not ok_row or not ok_ass:
            st('S3 OmegaBASIS', decision='REFUSED', representation=rep, registered_result=row_id if ok_row else None,
               assumption_evidence=ev, reason='EXPLOIT needs a registered result AND evidence that its assumptions hold for this observable')
            tr['outcome'] = 'REFUSED'; return tr
        st('S3 OmegaBASIS', mode=mode, representation=rep, registered_result=row_id, provenance_status=row_status, assumption_evidence=ev)
        tr['inherited_status'] = row_status
    else:
        rep = 'RAW'
        st('S3 OmegaBASIS', mode=mode, representation='RAW')
    if rep == 'KEMPNER' and access != 'GRID':
        st('S3 OmegaBASIS', decision='REFUSED', reason='KEMPNER needs GRID access'); tr['outcome'] = 'REFUSED'; return tr
    # S4-S5
    table, coeffs, storage, mults = {}, 0, 0, 0
    if rep == 'KEMPNER':
        full, _, coeffs, storage, mults, consistent = rep_kempner(obs, k)
        table = {x: full[x] for x in targets}
        if not consistent:
            st('S5 RECONSTRUCT', note='grid values admit no canonical polynomial: the observable is not polynomial')
    else:
        for o in O:
            if rep == 'PROPAGATE':
                t_, _, c_, op_ = E.rep_propagate(o, obs, q); sto = c_ * k
            elif rep == 'SYM':
                t_, _, c_, op_ = E.rep_sym(o, obs, q, d); sto = c_ * k
            elif rep == 'SPECTRUM':
                t_, _, c_, op_, cf = E.rep_spectrum(o, obs, k); sto = E.trits(cf, k)
            else:
                t_ = {x: obs(x) for x in o}; c_, op_, sto = len(o), 0, len(o) * k
            table.update(t_); coeffs += c_; mults += op_; storage += sto
    tr['costs'] = {'observations': oracle.count, 'coefficients': coeffs, 'storage_trits': storage, 'ring_multiplications': mults}
    st('S4-S5 OBSERVE/RECONSTRUCT', representation=rep, **tr['costs'])
    observed_before = oracle.count
    # S6 typed verification
    vm = (p.get('verification') or {}).get('mode', 'DEDUCTIVE' if mode == 'EXPLOIT' else 'EXHAUSTIVE')
    if rep == 'RAW':
        vm = 'EXHAUSTIVE'
        st('S6 VERIFY', verification='EXHAUSTIVE', note='every state in scope was observed')
    elif skip_verify:
        st('S6 VERIFY', verification='NONE (arm without verification)')
    else:
        eligible = [x for x in targets if x not in seen]        # held-out: never used in reconstruction
        rng = random.Random(rng_seed + 17)
        if vm == 'EXHAUSTIVE':
            sample = eligible
        elif vm == 'PROBABILISTIC':
            b = int((p.get('verification') or {}).get('b', 1)); tgt = float((p.get('verification') or {}).get('target', 0.95))
            s = sample_size(len(eligible), b, tgt); sample = rng.sample(eligible, s)
        elif vm == 'DEDUCTIVE':
            b = int((p.get('verification') or {}).get('b', 1))
            sample = rng.sample(eligible, min(int((p.get('verification') or {}).get('binding_sample', 6)), len(eligible)))
        else:
            sample = rng.sample(eligible, min(3, len(eligible)))
        prec = 3 ** min(oracle.v_eta, k)
        bad = [x for x in sample if table.get(x) is None or (table[x] - oracle(x)) % prec]
        info = dict(verification=vm, eligible=len(eligible), sample=len(sample), mismatches=len(bad))
        if vm in ('PROBABILISTIC', 'DEDUCTIVE'):
            info['p_detect_if_b_incorrect'] = {str(bb): round(p_detect(len(eligible), bb, len(sample)), 6) for bb in (1, b, 10) if bb <= len(eligible)}
        if vm == 'DEDUCTIVE':
            info['basis'] = ('correct for the declared expression by %s under the checked assumption; the held-out sample tests '
                             'only that the observable is the declared expression (probabilistic)') % BASIS[rep][0]
        if vm == 'PROBABILISTIC':
            info['meaning'] = 'a pass bounds the chance of missing b incorrect states; it is not a proof'
        if vm == 'EXPLORATORY':
            info['meaning'] = 'no stated guarantee'
        if bad:
            st('S6 VERIFY', decision='FALSIFIED: result withdrawn; DISCOVER takes over', **info)
            tr['outcome'] = 'FALSIFIED'; tr['verification'] = vm; return tr
        st('S6 VERIFY', **info)
    tr['verification'] = vm
    # S7 anchor on certified uncertainty
    dec, cert = E.anchor_exact(oracle.v_eta, int(p.get('tolerance_trits', k)))
    st('S7 OmegaANCHOR', certified_precision_trits=cert, decision=dec)
    tr['outcome'] = 'RELEASED' if dec == 'RELEASE' else 'WITHHELD'
    tr['table'] = table
    tr['costs']['verification_observations'] = oracle.count - observed_before
    return tr


def execute(request):
    if not isinstance(request, dict) or request.get('op') != 'investigate':
        r = V3.execute(request)
        if isinstance(r, dict) and request.get('op') == 'registry' if isinstance(request, dict) else False:
            r['result']['investigate'] = {'purpose': REGISTRY['investigate'][0], 'required': REGISTRY['investigate'][1],
                                          'contract': REGISTRY['investigate'][2]}
            r['version'] = VERSION
        return r
    try:
        p = request.get('params', {})
        if any(x not in p for x in REGISTRY['investigate'][1]):
            raise ValueError('required parameter missing')
        k = int(p['depth'])
        if not 1 <= k <= 4:
            raise ValueError('depth 1..4')
        ledger = {x['id']: x for x in json.load(open(os.path.join(ROOT, 'records', 'cobuilder', 'ledger.json'), encoding='utf-8'))['items']}
        tr = investigate(p, ledger=ledger)
        tr.pop('table', None)
        tr['execution'] = 'EXECUTED'
        tr['trace'] = {'request_sha256': V3.digest(request), 'response_sha256': V3.digest(tr), 'contract': REGISTRY['investigate'][2],
                       'scope': 'execution receipt, not independent proof'}
        return tr
    except (ValueError, TypeError, KeyError) as e:
        return {'version': VERSION, 'execution': 'NOT COMPUTED', 'error': str(e)}


# ------------------------------------------------------------------ selftest
def selftest():
    R = []
    def check(n, ok, d=''):
        R.append(ok); print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', n, (' -- ' + d) if d else ''))
    # hypergeometric: exact enumeration on a small population, and Monte Carlo on a larger one
    import itertools
    N, b, s = 9, 2, 3
    hits = sum(1 for c in itertools.combinations(range(N), s) if any(i < b for i in c))
    check('P(detect) = 1 - C(N-b,s)/C(N,s) equals exhaustive enumeration at N=9, b=2, s=3 (%d/%d)' % (hits, comb(N, s)),
          abs(p_detect(N, b, s) - hits / comb(N, s)) < 1e-12)
    rng = random.Random(3); N, b, s = 432, 4, 60
    mc = sum(1 for _ in range(20000) if any(i < b for i in rng.sample(range(N), s))) / 20000
    check('Monte Carlo agrees at N=432, b=4, s=60: %.4f against %.4f' % (mc, p_detect(N, b, s)), abs(mc - p_detect(N, b, s)) < 0.01)
    check('b = 1: P(detect) = s/N, so certainty needs s = N (exhaustive)', abs(p_detect(432, 1, 100) - 100 / 432) < 1e-12 and sample_size(432, 1, 1.0) == 432)
    check('sample sizes for 95%%: b=1 -> %d, b=10 -> %d, b=43 -> %d of 432' % (sample_size(432, 1, .95), sample_size(432, 10, .95), sample_size(432, 43, .95)),
          sample_size(432, 1, .95) == 411 and sample_size(432, 10, .95) < 130)
    # Kempner grid
    for k in (2, 3):
        q = 3 ** k
        ok = True
        for _ in range(5):
            P = [[random.randrange(9), random.randrange(9), random.randrange(q)] for _ in range(6)]
            t, n, *_ = rep_kempner(lambda x: poly_eval(P, x, q), k)
            ok &= all(t[(a, c)] == poly_eval(P, (a, c), q) for a in range(q) for c in range(q))
        check('Kempner fit from the %dx%d grid reproduces 5 random polynomials (degree up to 16) at every state of depth %d'
              % (kempner_size(k), kempner_size(k), k), ok)
    # registry compatibility
    r = execute({'op': 'registry'})
    check('registry keeps every PenTOME 0.3 operation and adds investigate', set(V3.REGISTRY) < set(r['result']) and 'investigate' in r['result'])
    r = execute({'op': 'retrieve', 'params': {'depth': 3, 'index': 2}})
    check('a PenTOME 0.3 operation returns the same result through 0.4', r == V3.execute({'op': 'retrieve', 'params': {'depth': 3, 'index': 2}}))
    r = execute({'op': 'investigate', 'params': {'depth': 3, 'mode': 'EXPLOIT', 'declared_class': 'polynomial',
                                                 'observable': {'poly': [[3, 0, 1], [1, 2, 2], [0, 1, 1], [0, 0, 5]]}}})
    check('investigate is serialisable for a declared polynomial: EXPLOIT via KEMPNER, %s, %d observations'
          % (r.get('outcome'), r.get('costs', {}).get('observations', -1)), r.get('outcome') == 'RELEASED' and r['costs']['observations'] == 81)
    led = {x['id']: x for x in json.load(open(os.path.join(ROOT, 'records', 'cobuilder', 'ledger.json'), encoding='utf-8'))['items']}
    cub = [[3, 0, 1], [1, 2, 2], [0, 1, 1], [0, 0, 5]]
    lin = lambda x, q: (x[1], (x[0] + 2 * x[1]) % q)
    t = investigate({'depth': 3, 'mode': 'EXPLOIT', 'declared_class': 'polynomial', 'access': 'TRAJECTORY', 'start': (1, 4),
                     'observable': {'poly': cub}}, ledger=led, law=lin)
    ok = t['outcome'] == 'RELEASED' and all(t['table'][x] == poly_eval(cub, x, 27) for x in t['table'])
    check('a linear law of the same type, (b, a + 2b), is no sham for OmegaSPECTRUM: same orbit census, exact reconstruction (the sham arm uses a nonlinear law)', ok)
    print('PenTOME 0.4 selftest %d/%d' % (sum(R), len(R)))
    return all(R)


# ------------------------------------------------------------------ qualification pilot (phase A, procedural)
ARMS = ('ordinary', 'structured', 'sham', 'pentome', 'equivalent', 'pentome_native')


def run_arm(arm, task, ledger):
    p = dict(task['request'])
    if arm == 'ordinary':
        p['mode'] = 'DISCOVER'
        return investigate(p, f=task['f'], ledger=ledger)
    if arm == 'structured':                                   # declared class trusted: no gate evidence, no S6
        p['mode'] = 'EXPLOIT' if p.get('declared_class') != 'unknown' else 'DISCOVER'
        return investigate(p, f=task['f'], ledger=ledger, skip_verify=True, skip_gate=True)
    if arm == 'sham':                                         # the pipeline with a wrong law, matched budgets
        p['mode'] = 'EXPLOIT'
        return investigate(p, f=task['f'], ledger=ledger, law=lambda x, q: (x[1], (x[0] + x[1] + x[1] * x[1]) % q))
    if arm == 'equivalent':                                   # generic tool: Kempner interpolation, no native law
        if p.get('access') == 'TRAJECTORY':
            return {'outcome': 'REFUSED', 'costs': {'observations': 0}, 'stages': [{'stage': 'S3', 'reason': 'generic grid fit needs GRID access'}]}
        p['mode'] = 'EXPLOIT'; p['declared_class'] = 'polynomial'
        return investigate(p, f=task['f'], ledger=ledger)
    if arm in ('pentome', 'pentome_native'):
        p['mode'] = 'EXPLOIT' if p.get('declared_class') != 'unknown' else 'DISCOVER'
        if arm == 'pentome' and p.get('access') == 'TRAJECTORY' and p['mode'] == 'EXPLOIT':
            p['mode'] = 'DISCOVER'                            # without native tools: observe the trajectory
        tr = investigate(p, f=task['f'], ledger=ledger)
        if tr['outcome'] in ('FALSIFIED', 'REFUSED'):
            p2 = dict(p, mode='DISCOVER')
            fb = investigate(p2, f=task['f'], ledger=ledger)
            fb['fallback_from'] = tr['outcome']
            fb['costs']['observations'] += tr.get('costs', {}).get('observations', 0)
            return fb
        return tr


def tasks(k=3):
    q = 3 ** k
    Np = [[2, 0, 1], [1, 1, 1], [0, 2, q - 1]]
    N2 = [[4, 0, 1], [3, 1, 2], [2, 2, q - 1], [1, 3, q - 2], [0, 4, 1]]
    cub = [[3, 0, 1], [1, 2, 2], [0, 1, 1], [0, 0, 5]]
    rng = random.Random(802)
    hi = [[rng.randrange(14), rng.randrange(14), rng.randrange(q)] for _ in range(8)]
    T = []
    def add(name, P, f, cls, truth, d=None, access='GRID', query=None, extra=None):
        req = {'depth': k, 'declared_class': cls, 'degree': d, 'access': access, 'query': query,
               'observable': ({'poly': P} if P is not None else None),
               'verification': {'mode': 'DEDUCTIVE', 'binding_sample': 6}}
        req.update(extra or {})
        T.append({'name': name, 'request': req, 'f': f or (lambda x, P=P: poly_eval(P, x, q)), 'truth': truth})
    add('invariant N^2', N2, None, 'invariant', 'invariant')
    add('homogeneous N, sweep', Np, None, 'homogeneous', 'homogeneous', d=2, query='sweep')
    add('cubic, grid', cub, None, 'polynomial', 'polynomial')
    add('degree-13 polynomial, grid', hi, None, 'polynomial', 'polynomial')
    add('cubic, one trajectory', cub, None, 'polynomial', 'polynomial', access='TRAJECTORY', extra={'start': (1, 4)})
    add('degree-13, one trajectory', hi, None, 'polynomial', 'polynomial', access='TRAJECTORY', extra={'start': (2, 7)})
    ind = lambda x: 1 if x == (5, 7) else 0
    add('NC: black-box indicator declared polynomial', None, ind, 'polynomial', 'not polynomial')
    add('NC: cubic declared homogeneous', cub, None, 'homogeneous', 'polynomial', d=2, query='sweep')
    add('NC: N declared invariant', Np, None, 'invariant', 'homogeneous')
    flo = lambda x: (x[0] // 3) % q
    add('NC: floor(a/3) black box declared polynomial', None, flo, 'polynomial', 'not polynomial')
    add('NC: coarse observations (1 trit, tolerance 3)', cub, None, 'polynomial', 'polynomial', extra={'precision_trits': 1, 'tolerance_trits': 3})
    add('unknown observable (DISCOVER)', cub, None, 'unknown', 'polynomial')
    bound = lambda x: (poly_eval(cub, x, q) + (1 if x == (20, 22) else 0)) % q
    add('NC: observable differs from its declaration at 1 state, DEDUCTIVE (6-state binding sample)', cub, bound, 'polynomial', 'binding failure')
    add('   same, PROBABILISTIC 95% for b = 1', cub, bound, 'polynomial', 'binding failure',
        extra={'verification': {'mode': 'PROBABILISTIC', 'b': 1, 'target': 0.95}})
    add('   same, EXHAUSTIVE', cub, bound, 'polynomial', 'binding failure', extra={'verification': {'mode': 'EXHAUSTIVE'}})
    return T


def qualify():
    random.seed(802)
    ledger = {x['id']: x for x in json.load(open(os.path.join(ROOT, 'records', 'cobuilder', 'ledger.json'), encoding='utf-8'))['items']}
    k = 3; q = 27
    T = tasks(k)
    sealed = {t['name']: V3.digest({str(x): t['f'](x) % q for x in [(a, b) for a in range(q) for b in range(q)]}) for t in T}
    commitment = V3.digest({'arms': ARMS, 'tasks': [t['name'] for t in T], 'truth': sealed})
    print('commitment (tasks, arms and sealed truth, fixed before any arm runs): %s' % commitment)
    res = {}
    for arm in ARMS:
        for t in T:
            tr = run_arm(arm, t, ledger)
            out = tr['outcome']
            correct = None
            if out == 'RELEASED':
                tab = tr['table']
                prec = 3 ** min(t['request'].get('precision_trits') or k, k)
                correct = all((tab.get(x, -1) - t['f'](x)) % prec == 0 and tab.get(x) is not None for x in tab) and len(tab) > 0
            res[(arm, t['name'])] = (out, correct, tr.get('costs', {}).get('observations', 0), tr.get('verification'), tr.get('fallback_from'))
    w = max(len(t['name']) for t in T)
    print('\n%-*s ' % (w, 'task') + ' '.join('%-16s' % a for a in ARMS))
    for t in T:
        cells = []
        for a in ARMS:
            out, corr, obs, vm, fb = res[(a, t['name'])]
            tag = {'RELEASED': 'ok' if corr else 'FALSE', 'FALSIFIED': 'falsified', 'REFUSED': 'refused', 'WITHHELD': 'withheld'}[out]
            if fb: tag = fb[:4] + '>' + tag
            cells.append('%-16s' % ('%s %d' % (tag, obs)))
        print('%-*s ' % (w, t['name']) + ' '.join(cells))
    false = {a: sum(1 for t in T if res[(a, t['name'])][0] == 'RELEASED' and not res[(a, t['name'])][1]) for a in ARMS}
    print('\nfalse releases by arm (critical errors): %s' % false)
    print('(the three binding rows are single draws with seed 1; the sweep below gives their frequencies)')
    print('\nbinding sweep, arm pentome, 200 seeds: observable differs from its declaration at b = 1 state')
    sweep = {}
    for t in [t for t in T if t['truth'] == 'binding failure']:
        det, ver = 0, 0
        for seed in range(200):
            pp = dict(t['request'], mode='EXPLOIT')
            tr = investigate(pp, f=t['f'], ledger=ledger, rng_seed=seed)
            det += tr['outcome'] == 'FALSIFIED'
            s6 = [x for x in tr['stages'] if x['stage'].startswith('S6')][0]
            ver = s6['sample']; N = s6['eligible']
        vm = t['request']['verification']['mode']
        sweep[vm] = (det / 200, p_detect(N, 1, ver), ver, N)
        print('   %-13s sample %3d of %d eligible: detected %.3f, predicted %.3f; a pass is %s' % (
            vm, ver, N, det / 200, p_detect(N, 1, ver),
            'proof' if vm == 'EXHAUSTIVE' else ('proof for the declared expression only' if vm == 'DEDUCTIVE' else 'not proof')))
    return res, false, commitment, sweep


if __name__ == '__main__':
    a = sys.argv[1:2]
    if a == ['selftest']:
        sys.exit(0 if selftest() else 1)
    if a == ['qualify']:
        qualify(); sys.exit(0)
    print(__doc__)
