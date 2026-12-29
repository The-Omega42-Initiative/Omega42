#!/usr/bin/env python3
"""PenTOME integration layer (CB-801 candidate): one investigation pipeline in which OmegaWEB, OmegaNATIVE, OmegaBASIS,
OmegaSPECTRUM, OmegaPROPAGATE and OmegaANCHOR operate together.  It adds no new mathematics: it composes the
established pieces (CB-783/784 Sym^d recurrences, CB-800 hybrid transform and anchor regimes, the OmegaPROPAGATE
observation theorem, the ledger adapter and register consultation) behind PenTOME's request/receipt interface.

    execute({'op': 'investigate', 'params': {...}})     -> trace (stages S0-S7)
    any other op                                        -> delegated unchanged to pentome_candidate_v03.execute

Stages of an investigation:
  S0 INTAKE       freeze the request (SHA-256), the declared class, the mode and the tolerance
  S1 OmegaWEB     consult every register about the statement: REGISTERED-CANDIDATE / ARCHIVED-ELSEWHERE /
                  ID-ONLY / UNREGISTERED.  A match is never novelty evidence either way: absence of a match does
                  not establish novelty (partial recall, CB-800)
  S2 OmegaNATIVE  the orbit decomposition of W_k under the law (one fixed point, 3^j cycles of length 8*3^j)
  S3 OmegaBASIS   mode and representation.  EXPLOIT requires provenance for the declared class (Structural
                  Fidelity); DISCOVER observes every state and derives the representation from the data.  Candidate
                  representations are costed on four separate axes: observations, coefficient count, storage
                  (trits) and computation (ring multiplications); a coefficient count is not a storage cost
  S4 OBSERVE      observations through a counting oracle; the oracle's declared precision v_eta (trits) is the
                  only precision the pipeline may use
  S5 RECONSTRUCT  PROPAGATE (invariants: one observation per orbit), SYM (homogeneous degree d: d + 1 seeds per
                  orbit), SPECTRUM (polynomial observables: 8 * min(k, 3^j) observations per orbit), RAW
  S6 VERIFY       held-out observations against the reconstruction (EXPLOIT): a mismatch falsifies the declared
                  class, the result is withdrawn and the investigation falls back to DISCOVER, recorded as a
                  negative finding.  Agreement is a finite test, not a certificate (L-568)
  S7 OmegaANCHOR  certified uncertainty (from declared precisions and the propagation law) against the tolerance:
                  RELEASE, or FRESH EVIDENCE REQUIRED.  Actual error is reported only where ground truth exists
                  (demonstration), and is never used for the decision
  S8 RECORD       provenance and a DERIVED table; the record text is checked by ledger_adapter.derived_problems

usage: python3 pentome_integration_cb801.py demo      (end-to-end demonstration with negative controls)
"""
import hashlib, json, math, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'records', 'instruments', 'preservation'))
sys.path.insert(0, os.path.join(ROOT, 'records', 'omegaweb'))
import pentome_candidate_v03 as V3                     # PenTOME interface (receipts)
import claude_cb800_omega_spectrum as SP               # GR(3^k, 2), Teichmueller split, Newton
import ledger_adapter as LA                            # DERIVED structure
import register_consult as RC                          # register consultation

VERSION = '0.3-candidate+integration-cb801'
CLASSES = ('invariant', 'homogeneous', 'polynomial', 'unknown')


# ------------------------------------------------------------------ S2 OmegaNATIVE
def law(x, q):
    return (x[1], (x[0] + x[1]) % q)


def orbits(k):
    q = 3 ** k
    seen, out = set(), []
    for a in range(q):
        for b in range(q):
            if (a, b) in seen:
                continue
            orb, x = [], (a, b)
            while x not in seen:
                seen.add(x); orb.append(x); x = law(x, q)
            out.append(orb)
    return out


# ------------------------------------------------------------------ observation oracle
class Oracle:
    """observations of f with declared precision v_eta: the reading equals f(x) mod 3^v_eta exactly and carries an
    unknown perturbation of valuation >= v_eta (v_eta = k: exact)"""

    def __init__(s, f, k, v_eta=None, seed=0):
        s.f, s.k, s.q = f, k, 3 ** k
        s.v_eta = k if v_eta is None else v_eta
        s.count, s.rng = 0, random.Random(seed)

    def __call__(s, x):
        s.count += 1
        y = s.f(x) % s.q
        if s.v_eta < s.k:
            y = (y + 3 ** s.v_eta * s.rng.randrange(1, 3 ** (s.k - s.v_eta))) % s.q
        return y


# ------------------------------------------------------------------ S5 representations
def sym_charpoly(d):
    """integer characteristic polynomial of Sym^d(A): prod_i (x - phi^i (1-phi)^(d-i)), computed in Z[phi]"""
    def mul(u, v):
        return (u[0] * v[0] + u[1] * v[1], u[0] * v[1] + u[1] * v[0] + u[1] * v[1])
    def pw(u, n):
        r = (1, 0)
        for _ in range(n): r = mul(r, u)
        return r
    poly = [(1, 0)]                                   # coefficients, highest degree first
    for i in range(d + 1):
        root = mul(pw((0, 1), i), pw((1, -1), d - i))
        nxt = poly + [(0, 0)]
        for j, c in enumerate(poly):
            m = mul(c, root)
            nxt[j + 1] = (nxt[j + 1][0] - m[0], nxt[j + 1][1] - m[1])
        poly = nxt
    assert all(c[1] == 0 for c in poly)
    return [c[0] for c in poly]


def rep_propagate(orb, obs, q):
    v = obs(orb[0])
    return {x: v for x in orb}, 1, 1, 0


def rep_sym(orb, obs, q, d):
    P = sym_charpoly(d)                               # x^(d+1) + P1 x^d + ... + P_(d+1)
    n = min(len(orb), d + 1)
    s = [obs(orb[t]) for t in range(n)]
    ops = 0
    while len(s) < len(orb):
        s.append(-sum(P[i + 1] * s[-1 - i] for i in range(d + 1)) % q); ops += d + 1
    return {orb[t]: s[t] for t in range(len(orb))}, n, d + 1, ops


def rep_spectrum(orb, obs, k):
    """CB-800 hybrid transform on an orbit of length 8 * 3^j (or the fixed point): observe (r, u) for u < min(k, 3^j),
    every Newton coefficient with n >= k being zero for polynomial observables"""
    R = SP.GR(k); q = R.q
    if len(orb) == 1:
        v = obs(orb[0]); return {orb[0]: v}, 1, 1, 0, [(v, 0)]
    L = len(orb); M = L // 8
    tau = SP.split(R)[0]
    nu = min(k, M)
    G = {}
    inv8 = pow(8, -1, q); taui = R.pw(tau, 7)
    seq = {}
    for r in range(8):
        for u in range(nu):
            t = SP.crt(r, u, M)
            seq[t] = (obs(orb[t]), 0)
    H = []
    ops = 0
    for chi in range(8):
        Gc = []
        for u in range(nu):
            acc = (0, 0)
            for r in range(8):
                acc = R.add(acc, R.mul(R.pw(taui, chi * r), seq[SP.crt(r, u, M)])); ops += 1
            Gc.append(R.scal(inv8, acc))
        H.append(SP.newton(Gc, R) + [(0, 0)] * (M - nu))
    table = {}
    for t in range(L):
        r, u = t % 8, t % M
        acc = (0, 0)
        for chi in range(8):
            for n in range(min(nu, u + 1)):
                if H[chi][n] != (0, 0):
                    acc = R.add(acc, R.mul(R.pw(tau, chi * r), R.scal(math.comb(u, n), H[chi][n]))); ops += 1
        table[orb[t]] = acc[0] % q if acc[1] % q == 0 else None     # a non-real value exposes a wrong class
    coeffs = [c for row in H for c in row if c != (0, 0)]
    return table, 8 * nu, len(coeffs), ops, coeffs


def trits(coeffs, k):
    return sum(2 * (k - min(SP.v3(c[0], k), SP.v3(c[1], k))) for c in coeffs if c != (0, 0))


# ------------------------------------------------------------------ S7 OmegaANCHOR
def anchor_exact(v_obs, p_req):
    """exact law over Z/3^k: reconstruction and propagation are integral, so the certified precision of every
    reconstructed value is the observation precision v_obs, at every horizon (CB-800 section 6)"""
    return ('RELEASE' if v_obs >= p_req else 'FRESH EVIDENCE REQUIRED'), v_obs


def anchor_real(e0, eta, target, phi=(1 + 5 ** 0.5) / 2):
    """real extrapolation: certified bound phi^m e0 + eta (phi^m - 1)/(phi - 1) is the operator-norm worst case"""
    m, err = 0, e0
    while phi * err + eta <= target:
        err = phi * err + eta; m += 1
    return m


def anchor_lipschitz(eps, target, p):
    r = int(target / eps); m = -(-p // (2 * r + 1))
    return m, eps * ((-(-p // m)) // 2)


# ------------------------------------------------------------------ the pipeline
def investigate(p, oracle, sources=None, provenance_ok=None):
    tr = {'stages': []}
    def st(name, **kw):
        tr['stages'].append(dict(stage=name, **kw))
    k = int(p['depth']); q = 3 ** k
    cls = p.get('declared_class', 'unknown'); d = p.get('degree')
    mode = p.get('mode', 'DISCOVER'); tol = int(p.get('tolerance_trits', k))
    st('S0 INTAKE', request_sha256=V3.digest(p), depth=k, declared_class=cls, degree=d, mode=mode, tolerance_trits=tol)
    # S1
    if sources is not None and p.get('statement'):
        c = RC.consult(p['statement'], sources)
        reading = {'REGISTERED-CANDIDATE': 'registration to confirm by reading (do not register as new)',
                   'ARCHIVED-ELSEWHERE': 'association: another record states it',
                   'ID-ONLY': 'unresolved: identifier without matching numbers',
                   'UNREGISTERED': 'unresolved: no match (not evidence of novelty)'}[c['verdict']]
        st('S1 OmegaWEB', verdict=c['verdict'], reading=reading,
           top=[{k2: h[k2] for k2 in ('source', 'unit', 'strength')} for h in c['hits'][:2]])
        tr['register'] = c['verdict']
    # S2
    O = orbits(k)
    lens = sorted({len(o) for o in O})
    st('S2 OmegaNATIVE', orbits=len(O), orbit_lengths=lens, states=q * q)
    # S3
    if mode == 'EXPLOIT':
        prov = p.get('provenance')
        ok = bool(prov) and (provenance_ok(prov) if provenance_ok else True)
        if not ok:
            st('S3 OmegaBASIS', decision='REFUSED', reason='EXPLOIT needs provenance for the declared class (Structural Fidelity)')
            tr['outcome'] = 'REFUSED'
            return tr
    rep = {'invariant': 'PROPAGATE', 'homogeneous': 'SYM' if p.get('query') == 'sweep' else 'SPECTRUM',
           'polynomial': 'SPECTRUM', 'unknown': 'RAW'}[cls] if mode == 'EXPLOIT' else 'RAW'
    st('S3 OmegaBASIS', mode=mode, representation=rep, provenance=p.get('provenance'))
    # S4 + S5
    table, obs_n, coeff_n, ops, coeffs = {}, 0, 0, 0, []
    for orb in O:
        if rep == 'PROPAGATE':
            t_, o_, c_, op_ = rep_propagate(orb, oracle, q)
        elif rep == 'SYM':
            t_, o_, c_, op_ = rep_sym(orb, oracle, q, d)
        elif rep == 'SPECTRUM':
            t_, o_, c_, op_, cf = rep_spectrum(orb, oracle, k); coeffs += cf
        else:
            t_ = {x: oracle(x) for x in orb}; o_, c_, op_ = len(orb), len(orb), 0
        table.update(t_); obs_n += o_; coeff_n += c_; ops += op_
    storage = trits(coeffs, k) if rep == 'SPECTRUM' else coeff_n * k
    st('S4-S5 OBSERVE/RECONSTRUCT', observations=oracle.count, coefficients=coeff_n, storage_trits=storage, ring_multiplications=ops)
    tr['costs'] = {'observations': oracle.count, 'coefficients': coeff_n, 'storage_trits': storage, 'ring_multiplications': ops}
    # DISCOVER: derive the class from the data and the cheapest exact representation
    if rep == 'RAW':
        found = classify(table, O, k)
        st('S5 DISCOVER', consistent_with=found)
        tr['discovered'] = found
    # S6
    if mode == 'EXPLOIT':
        rng = random.Random(p.get('seed', 1))
        h = int(p.get('held_out', 6))
        states = [(rng.randrange(q), rng.randrange(q)) for _ in range(h)]
        mism = [x for x in states if table.get(x) is None or (table[x] - oracle(x)) % 3 ** min(oracle.v_eta, k) != 0]
        if mism:
            st('S6 VERIFY', held_out=h, mismatches=len(mism), decision='CLASS FALSIFIED: result withdrawn; fall back to DISCOVER',
               negative_finding='the declared class %s does not hold for this observable' % cls)
            tr['outcome'] = 'FALSIFIED'
            q2 = dict(p, mode='DISCOVER'); q2.pop('provenance', None)
            o2 = Oracle(oracle.f, k, oracle.v_eta, seed=7)
            tr['fallback'] = investigate(q2, o2)
            return tr
        st('S6 VERIFY', held_out=h, mismatches=0, status='agrees on %d fresh observations (finite test, not a certificate)' % h)
    # S7
    dec, cert = anchor_exact(oracle.v_eta, tol)
    st('S7 OmegaANCHOR', certified_precision_trits=cert, tolerance_trits=tol, decision=dec,
       note='certified uncertainty, from the declared observation precision; independent of horizon under the exact law')
    tr['anchor'] = dec
    tr['outcome'] = 'RELEASED' if dec == 'RELEASE' else 'WITHHELD: fresh evidence required'
    tr['table'] = table
    return tr


def classify(table, O, k):
    """DISCOVER: which classes is the observed table consistent with (exact tests on all states)"""
    q = 3 ** k
    out = []
    if all(len({table[x] for x in o}) == 1 for o in O):
        out.append('invariant')
    for d in range(1, 5):
        P = sym_charpoly(d)
        if all(len(o) <= d + 1 or all(sum(P[i] * table[o[(t + d + 1 - i) % len(o)]] for i in range(d + 2)) % q == 0
                                      for t in range(len(o))) for o in O):
            out.append('homogeneous:%d' % d); break
    R = SP.GR(k); tau = SP.split(R)[0]
    poly_ok = True
    for o in O:
        if len(o) < 8:
            continue
        M = len(o) // 8
        H = forward_orbit([(table[x], 0) for x in o], R, tau, M)
        if any(H[chi][n] != (0, 0) for chi in range(8) for n in range(k, M)):
            poly_ok = False; break
    if poly_ok:
        out.append('spectrum-short (Newton length < k on every orbit)')
    return out or ['none of the tested classes']


def forward_orbit(s, R, tau, M):
    inv8 = pow(8, -1, R.q); taui = R.pw(tau, 7); H = []
    for chi in range(8):
        G = []
        for u in range(M):
            acc = (0, 0)
            for r in range(8):
                acc = R.add(acc, R.mul(R.pw(taui, chi * r), s[SP.crt(r, u, M)]))
            G.append(R.scal(inv8, acc))
        H.append(SP.newton(G, R))
    return H


def projection_compatible(f, k):
    """f_(k+1) mod 3^k == f_k o reduction, on every state of depth k + 1"""
    q, q1 = 3 ** k, 3 ** (k + 1)
    return all(f((a, b), q1) % q == f((a % q, b % q), q) % q for a in range(q1) for b in range(q1))


def execute(request):
    if not isinstance(request, dict) or request.get('op') != 'investigate':
        return V3.execute(request)
    raise ValueError('investigate needs an oracle: call investigate() in-process (observations are not serialised)')


# ------------------------------------------------------------------ end-to-end demonstration
def demo():
    RES = []
    def check(name, ok, detail=''):
        RES.append(ok); print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, (' -- ' + detail) if detail else ''))
    random.seed(801)
    k = 3; q = 27
    src = RC.load_sources(ROOT)
    N2 = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) ** 2
    Nf = lambda x: x[0] * x[0] + x[0] * x[1] - x[1] * x[1]
    Pf = lambda x: x[0] ** 3 + 2 * x[0] * x[1] ** 2 + x[1] + 5
    ind = lambda x: 1 if x == (1, 2) else 0
    reg = {'MF-195', 'CB-783', 'CB-800'}
    pv = lambda pr: pr.split(':')[0] in reg
    print('\n== Scenario 1: DISCOVER an unknown observable, then EXPLOIT it ==')
    o = Oracle(Pf, k)
    t1 = investigate({'depth': k, 'declared_class': 'unknown', 'mode': 'DISCOVER', 'statement': 'a^3 + 2ab^2 + b + 5 along the orbits of W_3'}, o, src)
    check('DISCOVER observes all 729 states and finds the table spectrum-short, not invariant or homogeneous',
          t1['costs']['observations'] == 729 and t1['discovered'] == ['spectrum-short (Newton length < k on every orbit)'], str(t1['discovered']))
    check('S1 reports the register reading without treating no match as novelty', t1['register'] in ('UNREGISTERED', 'ID-ONLY'), t1['register'])
    o = Oracle(Pf, k)
    t2 = investigate({'depth': k, 'declared_class': 'polynomial', 'mode': 'EXPLOIT', 'provenance': 'CB-800:section 5 (polynomial observables)'}, o, None, pv)
    exact = all(t2['table'][(a, b)] == Pf((a, b)) % q for a in range(q) for b in range(q))
    c2 = t2['costs']
    check('EXPLOIT via SPECTRUM reconstructs all 729 values exactly from %d observations (+6 held out)' % (c2['observations'] - 6), exact and t2['outcome'] == 'RELEASED')
    check('costs stay on separate axes: %d coefficients, %d trits of storage, %d ring multiplications, %d observations'
          % (c2['coefficients'], c2['storage_trits'], c2['ring_multiplications'], c2['observations']),
          c2['coefficients'] != c2['storage_trits'] and c2['ring_multiplications'] > c2['observations'])
    print('\n== Scenario 2: the selector across classes (EXPLOIT, exact observations) ==')
    rows = []
    for name, f, cls, d, query, prov in [('N^2 (invariant)', N2, 'invariant', None, None, 'CB-783:orbit invariant'),
                                         ('N (homogeneous, sweep)', Nf, 'homogeneous', 2, 'sweep', 'CB-783:Sym^2'),
                                         ('N (homogeneous, random access)', Nf, 'homogeneous', 2, 'random', 'CB-783:Sym^2'),
                                         ('cubic (polynomial)', Pf, 'polynomial', None, None, 'CB-800:section 5')]:
        o = Oracle(f, k)
        t = investigate({'depth': k, 'declared_class': cls, 'degree': d, 'query': query, 'mode': 'EXPLOIT', 'provenance': prov}, o, None, pv)
        ok = t['outcome'] == 'RELEASED' and all(t['table'][(a, b)] == f((a, b)) % q for a in range(q) for b in range(q))
        rows.append((name, t['stages'][2]['representation'], t['costs'], ok))
    for r in rows:
        print('     %-32s %-9s obs %4d  coeff %4d  trits %5d  mults %6d  exact %s' % (r[0], r[1], r[2]['observations'], r[2]['coefficients'],
              r[2]['storage_trits'], r[2]['ring_multiplications'], r[3]))
    check('every class is reconstructed exactly by its selected representation', all(r[3] for r in rows))
    check('observations: PROPAGATE %d < SYM %d < SPECTRUM %d < RAW 729 (task-relative selection)' % (rows[0][2]['observations'], rows[1][2]['observations'], rows[2][2]['observations']),
          rows[0][2]['observations'] < rows[1][2]['observations'] < rows[2][2]['observations'] < 729)
    print('\n== Negative controls ==')
    o = Oracle(Pf, k)
    t = investigate({'depth': k, 'declared_class': 'polynomial', 'mode': 'EXPLOIT'}, o, None, pv)
    check('NC1 EXPLOIT without provenance is refused before any observation (Structural Fidelity)', t['outcome'] == 'REFUSED' and o.count == 0)
    o = Oracle(Pf, k)
    t = investigate({'depth': k, 'declared_class': 'polynomial', 'mode': 'EXPLOIT', 'provenance': 'a remark in passing'}, o, None, pv)
    check('NC2 EXPLOIT with provenance outside the register is refused', t['outcome'] == 'REFUSED')
    o = Oracle(ind, k)
    t = investigate({'depth': k, 'declared_class': 'polynomial', 'mode': 'EXPLOIT', 'provenance': 'CB-800:wrongly applied', 'held_out': 729, 'seed': 3}, o, None, pv)
    check('NC3 a phase indicator declared polynomial: held-out observations falsify the class, the result is withdrawn and DISCOVER takes over',
          t['outcome'] == 'FALSIFIED' and t['fallback']['outcome'] == 'RELEASED' and 'none of the tested classes' in t['fallback']['discovered'][0],
          str(t['fallback'].get('discovered')))
    o = Oracle(Pf, k)
    t = investigate({'depth': k, 'declared_class': 'homogeneous', 'degree': 2, 'query': 'sweep', 'mode': 'EXPLOIT', 'provenance': 'CB-783:Sym^2 misapplied'}, o, None, pv)
    check('NC4 a mixed-degree cubic declared homogeneous of degree 2: held-out falsification', t['outcome'] == 'FALSIFIED')
    o = Oracle(Pf, k, v_eta=1, seed=5)
    t = investigate({'depth': k, 'declared_class': 'polynomial', 'mode': 'EXPLOIT', 'provenance': 'CB-800:section 5', 'tolerance_trits': 3}, o, None, pv)
    act = min(SP.v3((t['table'][(a, b)] - Pf((a, b))) % q, k) for a in range(q) for b in range(q)) if 'table' in t else None
    check('NC5 observations certified to 1 trit, tolerance 3 trits: ANCHOR withholds the result and requires fresh evidence',
          t['outcome'].startswith('WITHHELD') and t['stages'][-1]['certified_precision_trits'] == 1,
          'actual worst error has valuation %s (demonstration only; not used for the decision)' % act)
    o = Oracle(Pf, k, v_eta=2, seed=5)
    t = investigate({'depth': k, 'declared_class': 'polynomial', 'mode': 'EXPLOIT', 'provenance': 'CB-800:section 5', 'tolerance_trits': 2}, o, None, pv)
    check('   control: certified to 2 trits against a tolerance of 2 trits: RELEASED', t['outcome'] == 'RELEASED')
    fA = lambda x, qq: (x[0] ** 3 + 2 * x[0] * x[1] ** 2 + x[1] + 5) % qq
    fB = lambda x, qq: (x[0] // 3) % qq
    check('NC6 cross-depth: an integer polynomial is projection-compatible (3 -> 4); floor(a/3) is not, so prefix stability may not be used',
          projection_compatible(fA, 3) and not projection_compatible(fB, 3))
    t = investigate({'depth': k, 'declared_class': 'unknown', 'mode': 'DISCOVER', 'statement': 'the operators commuting with the law have dimension 281 = 25 + 112 + 144'},
                    Oracle(N2, k), src)
    check('NC7 a statement already in the register (MF-195) is reported REGISTERED-CANDIDATE: not to be registered as new', t['register'] == 'REGISTERED-CANDIDATE')
    print('\n== Cross-depth refinement 3 -> 4 (projection-compatible observable) ==')
    R3, R4 = SP.GR(3), SP.GR(4)
    t3, t4 = SP.split(R3)[0], SP.split(R4)[0]
    s4 = SP.orbit_values(R4, (1, 4), lambda x: fA(x, 81)); s3 = SP.orbit_values(R3, (1, 4), lambda x: fA(x, 27))
    H4 = SP.forward(s4, R4, t4); H3 = SP.forward(s3, R3, t3)
    same = all((H4[c][n][0] % 27, H4[c][n][1] % 27) == H3[c][n] for c in range(8) for n in range(9))
    nz3 = [c for row in H3 for c in row if c != (0, 0)]; nz4 = [c for row in H4 for c in row if c != (0, 0)]
    pos3 = [(c, n) for c in range(8) for n in range(9) if H3[c][n] != (0, 0)]
    pos4 = [(c, n) for c in range(8) for n in range(27) if H4[c][n] != (0, 0)]
    deeper = sum(1 for c, n in pos3 if H4[c][n][0] // 27 or H4[c][n][1] // 27)
    fresh = [(c, n) for c, n in pos4 if (c, n) not in pos3]
    check('refined coefficients keep their depth-3 residues; %d of the %d acquire a further trit, and %d new coefficients appear (residue 0 at depth 3, %d of them at n = 3)'
          % (deeper, len(pos3), len(fresh), sum(1 for _, n in fresh if n == 3)),
          same and deeper > 0 and all(n >= 3 or (H4[c][n][0] % 27, H4[c][n][1] % 27) == (0, 0) for c, n in fresh))
    print('     storage: %d trits at depth 3, %d trits at depth 4 (coefficient count %d -> %d): counts and storage differ' %
          (trits(nz3, 3), trits(nz4, 4), len(nz3), len(nz4)))
    print('\n== OmegaANCHOR across regimes: certified uncertainty, not actual error ==')
    m = anchor_real(1e-9, 1e-9, 1e-3)
    phi = (1 + 5 ** 0.5) / 2
    rng = random.Random(9); worst_actual = 0
    for _ in range(200):
        e = [rng.uniform(-1, 1) * 1e-9 / 2 ** 0.5, rng.uniform(-1, 1) * 1e-9 / 2 ** 0.5]
        for t in range(m):
            w = [rng.uniform(-1, 1) * 1e-9 / 2 ** 0.5 for _ in range(2)]
            e = [e[1] + w[0], e[0] + e[1] + w[1]]
        worst_actual = max(worst_actual, math.hypot(*e))
    check('real extrapolation: re-anchor every %d steps from the operator-norm bound; random errors reach %.2g, below the 1e-3 tolerance'
          % (m, worst_actual), m == 26 and worst_actual <= 1e-3)
    ev = [1 / math.hypot(1, 1 - phi), (1 - phi) / math.hypot(1, 1 - phi)]
    e = [1e-9 * ev[0], 1e-9 * ev[1]]
    for t in range(40):
        e = [e[1], e[0] + e[1]]
    check('the bound is worst case: an error along the contracting eigenvector shrinks by (phi - 1)^40', math.hypot(*e) < 1e-9 * 1e-8)
    xs = [(1, 1), (0, 3)]
    vals = []
    for x, y in xs:
        u = ((y - x) / 3, x)
        vals.append(min(SP.v3(int(abs(c)), 99) if float(c).is_integer() else -1 for c in u if c != 0))
    check('non-integral matrices need not expand every vector: C^-1 keeps (1, 1) at valuation 0 but takes (0, 3) from 1 to %d' % vals[1], vals[0] == 0 and vals[1] == 0)
    mm, worst = anchor_lipschitz(0.01, 0.05, 216)
    check('Lipschitz (OmegaPROPAGATE): %d observations on a cycle of 216 certify %.2f against a tolerance of 0.05' % (mm, worst), worst <= 0.05)
    print('\n== S8 RECORD: DERIVED and provenance ==')
    rec = '# investigation\n\n## DERIVED\n\n| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |\n|---|---|---|---|---|---|\n' \
          '| 1633c15a | observations for the cubic at depth 3 | %d | SPECTRUM, EXPLOIT | %d | AGREES |\n' % (c2['observations'], c2['observations'])
    check('the generated record carries a DERIVED table accepted by the ledger adapter', LA.derived_problems(rec) == [])
    check('negative control: the same record without DERIVED is rejected', LA.derived_problems('# investigation\n\nno table\n') != [])
    check('the trace is bound to its request by SHA-256 (PenTOME receipt form)', len(t2['stages'][0]['request_sha256']) == 64)
    check('other PenTOME operations pass through unchanged', execute({'op': 'registry'})['version'] == V3.VERSION)
    print('\nPenTOME integration demonstration (CB-801): %d/%d' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    if sys.argv[1:2] == ['demo']:
        sys.exit(0 if demo() else 1)
    print(__doc__)
