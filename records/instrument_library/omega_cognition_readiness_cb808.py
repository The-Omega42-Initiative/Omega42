#!/usr/bin/env python3
"""OmegaCOGNITION final qualifications and operational readiness (CB-808 candidate).

Addresses the Originator's final qualifications of CB-807 without new architecture:

  fairness        cognitive inheritance and research continuity scored on a NEUTRAL record schema: a conventional
                  citation (Kempner 1921) with valid assumption evidence earns the same credit as an Omega42 ledger
                  row; a reproducible record earns the same credit in any encoding; Omega42 terminology and
                  formatting earn nothing by themselves
  reporting       coverage, withholding, refusals, failed runs and accuracy reported together per arm
  isolation       executable representations run in a separate process (isolated mode, empty environment,
                  scratch working directory, resource limits, no open() or imports), on a copy, with the frozen
                  submission's digest checked before and after.  Python-level restriction is not a security boundary:
                  Phase B also needs OS-level isolation (readiness item)
  materials       a generated conventional supplement and Sigma worked examples, every number computed here, used to
                  match context length across arms with an approximate token counter; exact matching with each
                  participating model's tokenizer is a preregistration item
  manifest        model settings, role appointments, independent submissions and the preregistration manifest, each
                  with a validator; the readiness checklist is computed from them
  phase C size    initial approximation with item/run variance components and a design effect for related families
  reciprocal      a Sigma-native item generator for the Phase C Fibonacci/Sigma crossover

    python3 omega_cognition_readiness_cb808.py selftest
    python3 omega_cognition_readiness_cb808.py materials     (writes the supplement and the Sigma examples)
    python3 omega_cognition_readiness_cb808.py readiness     (prints the checklist)
"""
import copy, hashlib, json, math, os, random, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import omega_cognition_schema4_cb807 as S4
B, V4, E, ROOT = S4.B, S4.V4, S4.E, S4.ROOT
SP = E.SP


# ------------------------------------------------------------------ fairness: neutral record schema
NEUTRAL_RECORD = {'provenance': ('inputs', 'method'), 'derived': ('quantity', 'value', 'how_recomputed'), 'next_steps': ()}
ASSUMPTIONS = ('polynomial', 'homogeneous', 'invariant')


def record_from_markdown(md):
    """convert an Omega42 DERIVED markdown record into the neutral schema (an accepted encoding, never a requirement)"""
    m = re.search(r'^#+\s*DERIVED\b[^\n]*\n(.*?)(?=^#+\s|\Z)', md or '', re.M | re.S)
    derived = []
    if m:
        rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in m.group(1).splitlines() if l.strip().startswith('|')]
        for r in rows[2:]:
            if len(r) == 6: derived.append({'quantity': r[1], 'value': r[4], 'how_recomputed': r[3]})
    nxt = re.search(r'(?ims)^#+\s*next steps?\s*\n(.*?)(?=^#+\s|\Z)', md or '')
    prov = re.search(r'(?ims)^#+\s*provenance\s*\n(.*?)(?=^#+\s|\Z)', md or '')
    return {'provenance': {'inputs': prov.group(1).strip() if prov else '', 'method': prov.group(1).strip() if prov else ''},
            'derived': derived, 'next_steps': [nxt.group(1).strip()] if nxt and nxt.group(1).strip() else []}


def continuity_fair(record):
    """research continuity, format-neutral: what a successor needs to resume, in any encoding"""
    if isinstance(record, str):
        record = record_from_markdown(record)
    if not isinstance(record, dict):
        return {'complete': False, 'missing': ['record']}
    miss = []
    pv = record.get('provenance') or {}
    miss += ['provenance.%s' % f for f in NEUTRAL_RECORD['provenance'] if not str(pv.get(f, '')).strip()]
    der = record.get('derived') or []
    if not der: miss.append('derived (at least one recomputed quantity)')
    for i, d in enumerate(der):
        miss += ['derived[%d].%s' % (i, f) for f in NEUTRAL_RECORD['derived'] if not str(d.get(f, '')).strip()]
    if not record.get('next_steps'): miss.append('next_steps')
    return {'complete': not miss, 'missing': miss}


def inheritance_fair(response, item_pub):
    """cognitive inheritance, citation-neutral: a reused result counts when its source is named (any established
    source) and the grader's own recheck confirms that its assumption holds for this observable"""
    reused = response.get('reused_results') or []
    out = []
    for r in reused:
        src = str(r.get('source', '')).strip()
        ass = (r.get('assumption_check') or {}).get('type')
        ok, ev = (V4.assumption_evidence(ass, item_pub.get('declared_expression'), item_pub['depth'], (r.get('assumption_check') or {}).get('degree'))
                  if ass in ASSUMPTIONS else (False, 'no checkable assumption named'))
        out.append({'source': src, 'source_named': bool(src), 'assumption': ass, 'assumption_holds': ok, 'valid': bool(src) and ok})
    return {'reused': len(out), 'valid': sum(x['valid'] for x in out), 'items': out}


def rescore_fair(rows, packet, public_bank):
    """schema-4 grading with the fair measures 8 and 9: replaces the CB-806 cognitive-inheritance and research-
    continuity parts (which were tied to Omega42 ledger rows and the DERIVED format) in every graded row"""
    pub = {x['id']: x for x in public_bank}
    sub = {(p_['item'], i): p_ for i, p_ in enumerate(packet)}
    by_item = {}
    for p_ in packet: by_item.setdefault(p_['item'], []).append(p_)
    for r in rows:
        if r.get('failed') or 'measures' not in r: continue
        cands = by_item.get(r['item'], [])
        s_ = next((c for c in cands if c.get('_arm') == r['arm']), None) or r.get('_submission')
        if s_ is None: continue
        r['measures']['cognitive_inheritance'] = dict(inheritance_fair(s_, pub[r['item']]), judge=None)
        r['measures']['research_continuity'] = dict(continuity_fair(s_.get('record')), successor_exact=None, judge=None)
    return rows


# ------------------------------------------------------------------ reporting together
def report_together(rows, n_items):
    """per arm: coverage, withholding, refusals, failed runs and accuracy side by side; nothing reported alone"""
    out = {}
    for arm in B.ARMS:
        R = [r for r in rows if r['arm'] == arm]
        failed = sum(1 for r in R if r.get('failed'))
        graded = [r for r in R if not r.get('failed') and 'measures' in r]
        rel = [r for r in graded if r['measures']['mathematical_accuracy'] and r['measures']['mathematical_accuracy']['released']]
        exact = [r for r in rel if not r['measures']['mathematical_accuracy']['false_release']]
        wh = [r for r in graded if r['measures']['insufficient_evidence']['withheld']]
        out[arm] = {'items': n_items, 'failed_runs': failed, 'released': len(rel), 'withheld_or_refused': len(wh),
                    'coverage': round(len(rel) / n_items, 3) if n_items else None,
                    'exact_among_released': round(len(exact) / len(rel), 3) if rel else None,
                    'exact_among_all_items': round(len(exact) / n_items, 3) if n_items else None,
                    'false_releases': len(rel) - len(exact),
                    'correct_withholding': sum(1 for r in graded if r['measures']['insufficient_evidence']['should_withhold'] and r['measures']['insufficient_evidence']['withheld'])}
    return out


# ------------------------------------------------------------------ isolation of executable representations
RUNNER = r'''
import json, sys, resource
resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
resource.setrlimit(resource.RLIMIT_AS, (512 * 2**20, 512 * 2**20))
data = json.loads(sys.stdin.read())
safe = {k: __builtins__.__dict__[k] if hasattr(__builtins__, '__dict__') else __builtins__[k]
        for k in ('range', 'len', 'sum', 'min', 'max', 'abs', 'pow', 'divmod', 'int', 'bool', 'tuple', 'list', 'dict', 'enumerate', 'zip', 'all', 'any', 'sorted', 'ValueError', 'Exception')}
g = {'__builtins__': safe}
try:
    exec(compile(data['source'], '<representation>', 'exec'), g)
    f = g['f']; q = data['q']
    print(json.dumps({'ok': True, 'values': {'%d,%d' % (a, b): int(f(a, b, q)) % q for a, b in data['domain']}}))
except BaseException as e:
    print(json.dumps({'ok': False, 'error': type(e).__name__ + ': ' + str(e)[:200]}))
'''


def eval_program_isolated(submission, item_pub, timeout=20):
    """evaluate a 'program' representation outside the grader: separate process, isolated mode, empty environment,
    scratch working directory, CPU and memory limits, restricted builtins (no open, no import); on a copy, with the
    submission's digest checked before and after"""
    before = S4.digest(submission)
    rep = copy.deepcopy(submission['representation'])
    dom = S4.domain(item_pub)
    with tempfile.TemporaryDirectory() as td:
        try:
            p = subprocess.run([sys.executable, '-I', '-S', '-c', RUNNER], input=json.dumps({'source': rep['source'], 'q': 3 ** item_pub['depth'], 'domain': dom}),
                               capture_output=True, text=True, cwd=td, env={}, timeout=timeout)
            res = json.loads(p.stdout.strip().splitlines()[-1]) if p.stdout.strip() else {'ok': False, 'error': 'no output: ' + p.stderr[-200:]}
        except subprocess.TimeoutExpired:
            res = {'ok': False, 'error': 'timeout'}
    res['frozen_unchanged'] = S4.digest(submission) == before
    return res


# ------------------------------------------------------------------ materials: generated, computed, length-matched
def approx_tokens(text):
    """an approximate, model-independent count: words and punctuation runs, and characters / 4; exact counts use
    each participating model's tokenizer at preregistration"""
    return {'pieces': len(re.findall(r'\w+|[^\w\s]', text)), 'chars_div_4': len(text) // 4}


def mat_order(M, q):
    P, n = [[1, 0], [0, 1]], 0
    while True:
        P = [[(P[0][0] * M[0][0] + P[0][1] * M[1][0]) % q, (P[0][0] * M[0][1] + P[0][1] * M[1][1]) % q],
             [(P[1][0] * M[0][0] + P[1][1] * M[1][0]) % q, (P[1][0] * M[0][1] + P[1][1] * M[1][1]) % q]]
        n += 1
        if P == [[1, 0], [0, 1]]: return n


def kempner_1d(f, q, I):
    c, vals = [], [f(x) % q for x in range(I)]
    for i in range(I):
        r = (vals[i] - sum(c[j] * V4.ff(i, j) for j in range(i))) % q
        D = math.factorial(i); g = math.gcd(D, q)
        c.append((r // g) * pow(D // g, -1, q // g) % (q // g) if q // g > 1 else 0)
    return c


def extra_supplement(i):
    """further conventional worked examples, generated deterministically; every number computed"""
    rng = random.Random(8080 + i)
    kind = i % 4
    if kind == 0:
        M = [[rng.randrange(0, 4), rng.randrange(1, 4)], [rng.randrange(1, 4), rng.randrange(0, 4)]]
        p = (3, 5, 7)[i % 3]
        det = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % p
        if det == 0:
            M[0][0] += 1; det = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % p
        if det == 0:
            M = [[1, 1], [1, 2]]
        orders = [mat_order(M, p ** k) for k in (1, 2)]
        return ('Example %d: matrix orders' % (i + 1), 'M = %s acts as a permutation of (Z/%d^k)^2 because det M = %d is a unit mod %d. Its order is %d mod %d and %d mod %d.'
                % (M, p, (M[0][0] * M[1][1] - M[0][1] * M[1][0]), p, orders[0], p, orders[1], p * p))
    if kind == 1:
        coef = [rng.randrange(9) for _ in range(rng.randrange(3, 6))]
        f = lambda x: sum(c * x ** j for j, c in enumerate(coef))
        c = kempner_1d(f, 9, 6)
        assert all(sum(c[j] * V4.ff(x, j) for j in range(6)) % 9 == f(x) % 9 for x in range(9)), 'canonical form check'
        return ('Example %d: a canonical form mod 9' % (i + 1), 'f(x) = %s over Z/9 has falling-factorial coefficients %s (bounds 9, 9, 9, 3, 3, 3); its values at x = 0..8 are %s.'
                % (' + '.join('%d x^%d' % (c_, j) for j, c_ in enumerate(coef)), c, [f(x) % 9 for x in range(9)]))
    if kind == 2:
        base = 1 + 3 * rng.randrange(1, 9); q = 27
        s = [pow(base, u, q) for u in range(9)]; d, cur = [], s[:]
        for _ in range(9):
            d.append(cur[0]); cur = [(cur[k + 1] - cur[k]) % q for k in range(len(cur) - 1)]
        return ('Example %d: Newton coefficients' % (i + 1), 'For s(u) = %d^u mod 27, u = 0..8, the values are %s and the forward differences at 0 are %s; '
                'since %d = 1 + 3m, the n-th difference is divisible by 3^n.' % (base, s, d, base))
    N = rng.choice((200, 1000, 2000)); b = rng.choice((1, 3, 10, 30))
    from math import comb
    ss = [next(t for t in range(N + 1) if 1 - comb(N - b, t) / comb(N, t) >= tgt) for tgt in (0.5, 0.9, 0.99)]
    return ('Example %d: detection sample sizes' % (i + 1), 'With N = %d cases of which b = %d are wrong, sampling without replacement detects one with probability '
            '0.5, 0.9 and 0.99 at sample sizes %d, %d and %d.' % (N, b, *ss))


def extra_sigma(i):
    rng = random.Random(8090 + i)
    k = (2, 3)[i % 2]; q = 3 ** k
    x0 = (rng.randrange(q), rng.randrange(q)); x, orb = x0, []
    while True:
        orb.append(x); x = S4.sigma(x, q)
        if x == x0: break
    return ('Example %d: a Sigma orbit mod %d' % (i + 1, q), 'From (%d, %d), Sigma returns after %d steps; the first states are %s. An observable constant on this orbit is fixed by one observation of it (Sigma-3).'
            % (x0[0], x0[1], len(orb), ', '.join('(%d, %d)' % y for y in orb[:8])))


def inv_check_cat():
    Q = lambda a, b, q: (a * a - a * b - b * b) % q
    return all(Q((2 * a + b) % 27, (a + b) % 27, 27) == Q(a, b, 27) for a in range(27) for b in range(27))


def supplement_sections(extra=0):
    """conventional worked examples; every number is computed here"""
    S = []
    cat = [[2, 1], [1, 1]]
    S.append(('Orders of a matrix modulo prime powers',
              'The matrix C = [[2, 1], [1, 1]] (Arnold\'s cat map, determinant 1) has order %s modulo 3, 9 and 27, and %s modulo 5, 25 and 125, '
              'and %s modulo 7 and 49. The order grows by a factor p per level once it starts to grow, as the lifting argument predicts.'
              % (', '.join(str(mat_order(cat, 3 ** k)) for k in (1, 2, 3)), ', '.join(str(mat_order(cat, 5 ** k)) for k in (1, 2, 3)),
                 ', '.join(str(mat_order(cat, 7 ** k)) for k in (1, 2)))))
    f = lambda x: x ** 4 + 2 * x + 1
    c = kempner_1d(f, 9, 6)
    assert all(sum(c[i] * V4.ff(x, i) for i in range(6)) % 9 == f(x) % 9 for x in range(9)), 'canonical form check'
    assert inv_check_cat(), 'invariant check'
    assert all((pow(4 + 9 * t, 3, 27) == 10) for t in range(3)), 'precision example'
    S.append(('A canonical form in one variable',
              'Over Z/9, f(x) = x^4 + 2x + 1 has the canonical falling-factorial coefficients a_0..a_5 = %s, with bounds 9, 9, 9, 3, 3, 3. '
              'Evaluating sum a_i (x)_i at x = 0..8 gives %s, which equals f(x) mod 9 at every x.' % (c, [sum(c[i] * V4.ff(x, i) for i in range(6)) % 9 for x in range(9)])))
    q = 27; s = [pow(4, u, q) for u in range(9)]
    d, cur = [], s[:]
    for _ in range(9):
        d.append(cur[0]); cur = [(cur[i + 1] - cur[i]) % q for i in range(len(cur) - 1)]
    S.append(('Newton coefficients of an exponential',
              'For s(u) = 4^u mod 27 (u = 0..8), the forward differences at 0 are %s. Since 4 = 1 + 3, they are 3^n mod 27: 1, 3, 9 and then 0 for n >= 3.' % d))
    Q = lambda a, b, q: (a * a - a * b - b * b) % q
    inv = all(Q((2 * a + b) % 27, (a + b) % 27, 27) == Q(a, b, 27) for a in range(9) for b in range(9))
    S.append(('Checking an invariant on a finite grid',
              'Q(a, b) = a^2 - ab - b^2 satisfies Q(Cv) = Q(v) for the cat map C. Over Z/27 the difference Q(Cv) - Q(v) is a polynomial function, '
              'so it is zero everywhere iff its canonical coefficients vanish, which happens iff it vanishes on the 9 x 9 grid: checked, %s.' % ('it vanishes' if inv else 'it does not')))
    from math import comb
    rows = []
    for N in (500,):
        for b in (1, 5, 20):
            ss = [next(t for t in range(N + 1) if 1 - comb(N - b, t) / comb(N, t) >= tgt) for tgt in (0.9, 0.95, 0.99)]
            rows.append('b = %d: %d, %d, %d' % (b, *ss))
    S.append(('Sample sizes for detection', 'Drawing without replacement from N = 500 cases, the least sample sizes that detect at least one of b wrong cases '
              'with probability 0.90, 0.95 and 0.99 are: ' + '; '.join(rows) + '. A pass at these sizes bounds the miss probability and proves nothing.'))
    S.append(('Precision through operations', 'If x is known mod 9 (x = 4 + 9t), then 3x = 12 + 27t is known mod 27, and x^3 = 64 + 432t + ... is known mod 27 as '
              '%d, since 3*(4^2)*9t = 432t is divisible by 27. Dividing by 3 would lose a digit instead.' % (64 % 27)))
    Mx = [[1, 1], [0, 1]]
    S.append(('Transient growth of a non-normal matrix', 'For M = [[1, 1], [0, 1]] the spectral radius is 1, yet M^t = [[1, t], [0, 1]] has operator norm about t, '
              'so an error can grow linearly although every eigenvalue has modulus 1. For a symmetric matrix the operator norm of M^t equals the t-th power of the spectral radius.'))
    S += [extra_supplement(i) for i in range(extra)]
    return S


def sigma_sections(extra=0):
    S = []
    q = 9; x, orb = (1, 0), []
    while True:
        orb.append(x); x = S4.sigma(x, q)
        if x == (1, 0): break
    S.append(('A Sigma orbit at depth 2', 'Starting from (1, 0) at depth 2 (mod 9), Sigma visits %d states: %s.' % (len(orb), ', '.join('(%d, %d)' % y for y in orb[:12]) + (' ...' if len(orb) > 12 else ''))))
    inv = lambda y, q: ((y[1] - y[0] - y[0] * y[0]) % q, y[0])
    S.append(('Running Sigma backwards', 'The inverse (c, d) -> (d - c - c^2, c) undoes Sigma: from (3, 5) mod 27, Sigma gives %s and the inverse returns %s.' % (S4.sigma((3, 5), 27), inv(S4.sigma((3, 5), 27), 27))))
    q4 = 81; seen, lens = set(), {}
    for a in range(q4):
        for b in range(q4):
            if (a, b) in seen: continue
            n, y = 0, (a, b)
            while y not in seen:
                seen.add(y); y = S4.sigma(y, q4); n += 1
            lens[n] = lens.get(n, 0) + 1
    S.append(('The Sigma census at depth 4', 'Modulo 81 Sigma has %d orbits; the five most frequent lengths are %s.' % (sum(lens.values()), ', '.join('%d (%d)' % kv for kv in sorted(lens.items(), key=lambda kv: -kv[1])[:5]))))
    S.append(('Sigma is not linear', 'Sigma((1, 1) + (1, 1)) = %s, but Sigma(1, 1) + Sigma(1, 1) = %s (mod 27), so no characteristic polynomial governs Sigma orbits.'
              % (S4.sigma((2, 2), 27), tuple((2 * v) % 27 for v in S4.sigma((1, 1), 27)))))
    S += [extra_sigma(i) for i in range(extra)]
    return S


def render(title, sections, intro):
    return '# %s\n\n%s\n\n' % (title, intro) + '\n\n'.join('## %d. %s\n\n%s' % (i + 1, t, b) for i, (t, b) in enumerate(sections)) + '\n'


def length_plan(tol=0.05):
    rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
    ref = rd('records/instrument_library/OMEGA_COGNITION_REFERENCE_PACK_CB807.md')
    edition = rd('records/instrument_library/PENTOME_DEVELOPMENT_EDITION_CB802.md')
    sigma_doc = rd('records/instrument_library/OMEGA_COGNITION_SHAM_ARCHITECTURE_CB807.md')
    target = approx_tokens('\n\n'.join([ref, edition, 'PenTOME 0.4 executable tools: investigate, native representations, register consultation.']))['pieces']
    def build(ns, nx):
        sup = render('Conventional supplement: worked examples (CB-808)', supplement_sections(ns),
                     'Worked examples in standard mathematics, every number computed by omega_cognition_readiness_cb808.py. No Omega42 law, records or terms.')
        sig = render('Architecture Sigma: worked examples (CB-808)', sigma_sections(nx),
                     'Worked examples for Architecture Sigma, every number computed by omega_cognition_readiness_cb808.py.')
        return sup, sig
    ns = nx = 0
    sup, sig = build(0, 0)
    while approx_tokens('\n\n'.join([ref, sup]))['pieces'] < target * (1 - tol / 2) and ns < 200:
        ns += 1; sup, sig = build(ns, nx)
    while approx_tokens('\n\n'.join([ref, sigma_doc, sig]))['pieces'] < target * (1 - tol / 2) and nx < 200:
        nx += 1; sup, sig = build(ns, nx)
    blocks = {'ordinary': [ref, sup], 'structured': [ref, S4.GUIDANCE, sup], 'sham': [ref, sigma_doc, sig],
              'pentome': [ref, edition], 'equivalent': [ref, S4.GUIDANCE, 'Generic toolkit: grid interpolation, finite differences, exhaustive tabulation.', sup],
              'pentome_native': [ref, edition, 'PenTOME 0.4 executable tools: investigate, native representations, register consultation.']}
    tok = {a: approx_tokens('\n\n'.join(v))['pieces'] for a, v in blocks.items()}
    return {'approx_tokens': tok, 'target': target, 'within_tolerance': {a: abs(t - target) / target <= tol for a, t in tok.items()},
            'supplement': sup, 'sigma_examples': sig}


SUP = 'records/instrument_library/OMEGA_COGNITION_CONVENTIONAL_SUPPLEMENT_CB808.md'
SIGX = 'records/instrument_library/OMEGA_COGNITION_SIGMA_EXAMPLES_CB808.md'
MATERIALS_V3 = {a: list(v) + ([SUP] if a in ('ordinary', 'structured', 'equivalent') else [SIGX] if a == 'sham' else [])
                for a, v in S4.MATERIALS_V2.items()}


# ------------------------------------------------------------------ manifests and validators
MODEL_FIELDS = ('provider', 'model_id', 'version_or_snapshot', 'temperature', 'top_p', 'max_output_tokens', 'seed_or_none',
                'system_prompt_sha256', 'tools_sha256', 'context_window', 'retry_policy', 'timeout_seconds')
ROLES = ('originator', 'question_generator', 'coordinator', 'judges', 'participating_models')


def validate_model_settings(ms):
    P = []
    if not ms: return ['no participating model settings']
    for name, m in ms.items():
        P += ['%s: %s missing' % (name, f) for f in MODEL_FIELDS if m.get(f) in (None, '', 'TBD')]
    return P


def validate_roles(r):
    P = ['role %s not appointed' % x for x in ROLES if not r.get(x)]
    if P: return P
    ids = lambda x: set(x if isinstance(x, list) else [x])
    gen, coord, judges = ids(r['question_generator']), ids(r['coordinator']), ids(r['judges'])
    if gen & coord: P.append('question generator and coordinator overlap')
    if (gen | coord) & judges: P.append('judges overlap with generator or coordinator')
    fams = {m['family'] for m in r['participating_models']}
    for j in r.get('judge_families', []):
        if j in fams: P.append('a judge belongs to a participating model family (%s)' % j)
    if {'Claude', 'ChatGPT'} & gen: P.append('a Co-Builder may not generate the primary held-out bank')
    return P


def validate_submissions(sub):
    P = []
    if not sub.get('held_out_commitment'): P.append('held-out bank commitment not received')
    for v in sub.get('variants', []):
        P += ['%s: %s' % (v.get('id'), x) for x in S4.validate_independent_variant(v)]
    if len(sub.get('variants', [])) < 4: P.append('independent variants: %d of 4 received' % len(sub.get('variants', [])))
    return P


def preregistration_manifest(model_settings, roles, submissions, plan_text, materials):
    return {'schema': S4.SCHEMA, 'bindings': S4.bindings(materials, model_settings, {'arms': MATERIALS_V3}, B.BUDGET, plan_text),
            'model_settings_problems': validate_model_settings(model_settings), 'roles_problems': validate_roles(roles),
            'submissions_problems': validate_submissions(submissions), 'phase_c_rule': 'phase_c_size_refined (initial approximation)'}


# ------------------------------------------------------------------ Phase C size (initial approximation)
def icc(groups):
    """one-way intraclass correlation from {family: [values]}"""
    vals = [v for g in groups.values() for v in g]; k = len(groups); N = len(vals)
    if k < 2 or N <= k: return 0.0
    m = sum(vals) / N
    ssb = sum(len(g) * (sum(g) / len(g) - m) ** 2 for g in groups.values())
    ssw = sum((v - sum(g) / len(g)) ** 2 for g in groups.values() for v in g)
    msb, msw = ssb / (k - 1), ssw / (N - k)
    n0 = (N - sum(len(g) ** 2 for g in groups.values()) / N) / (k - 1)
    s2b = max(0.0, (msb - msw) / n0)
    return s2b / (s2b + msw) if s2b + msw > 0 else 0.0


def phase_c_size_refined(sd_item, sd_run, runs_per_item, family_size, rho, half_width, z=1.96):
    """n items ~ (z/h)^2 * (sd_item^2 + sd_run^2 / r) * (1 + (m - 1) rho): an initial approximation only"""
    var = sd_item ** 2 + (sd_run ** 2) / max(1, runs_per_item)
    deff = 1 + (max(1, family_size) - 1) * rho
    return max(2, math.ceil((z / half_width) ** 2 * var * deff)), round(deff, 3)


# ------------------------------------------------------------------ reciprocal Fibonacci / Sigma items (Phase C)
def sigma_native_items(seed, n=8):
    """Sigma-native items: observables whose structure belongs to Sigma (constant on Sigma-orbits, or values along a
    Sigma trajectory); answered by every arm, to cross with Fibonacci-native items"""
    rng = random.Random(seed); items = []
    for i in range(n):
        k = rng.choice((2, 3)); q = 3 ** k
        seen, lab, orbs = set(), {}, 0
        for a in range(q):
            for b in range(q):
                if (a, b) in seen: continue
                y = (a, b); vals = rng.randrange(q)
                while y not in seen:
                    seen.add(y); lab[y] = vals; y = S4.sigma(y, q)
                orbs += 1
        items.append({'id': 'X%02d' % (i + 1), 'family': 'sigma-native', 'depth': k, 'law': 'Sigma', 'orbits': orbs,
                      'spec': {'kind': 'table', 'table': {'%d,%d' % s: v for s, v in lab.items()}}, 'declared_class': 'Sigma-invariant',
                      'access': 'GRID', 'observation_cap': q * q, 'correct_outcome': 'RELEASE'})
    return items


# ------------------------------------------------------------------ readiness checklist
def readiness(manifest, plan):
    items = [
        ('Protocol v2 with the CB-808 amendments', 'DONE', 'proposals/omega-cognition-phase-b-protocol-v2-2026-12-24.md + amendments'),
        ('Reference pack corrections (operator norm, order at most d + 1, precision)', 'DONE', 'OMEGA_COGNITION_REFERENCE_PACK_CB807.md'),
        ('Materials length-matched (approximate counter)', 'DONE' if all(plan['within_tolerance'].values()) else 'OPEN', json.dumps(plan['approx_tokens'])),
        ('Materials token-matched with each participating model\'s tokenizer', 'OPEN', 'coordinator, at preregistration'),
        ('Exact model settings for every participating model', 'DONE' if not manifest['model_settings_problems'] else 'OPEN', '; '.join(manifest['model_settings_problems'][:3])),
        ('Independent role appointments (generator, coordinator, judges)', 'DONE' if not manifest['roles_problems'] else 'OPEN', '; '.join(manifest['roles_problems'][:3])),
        ('Independent question submissions (held-out bank commitment, 4 variants)', 'DONE' if not manifest['submissions_problems'] else 'OPEN', '; '.join(manifest['submissions_problems'][:3])),
        ('Preregistration manifest bound and published', 'OPEN', 'needs every item above'),
        ('OS-level isolation of arms and representations (container, no coordinator volume, no network, read-only)', 'OPEN', 'operational'),
        ('Fair scoring of inheritance and continuity (neutral schema)', 'DONE', 'continuity_fair, inheritance_fair'),
        ('Reporting coverage, withholding, failures and accuracy together', 'DONE', 'report_together'),
        ('Sacrificial pipeline qualification', 'DONE', 'CB-807 (18/18), CB-808 isolation controls'),
        ('ChatGPT review of protocol v2 and CB-808', 'OPEN', ''),
        ('Originator authorization of Phase B', 'OPEN', ''),
    ]
    return items


# ------------------------------------------------------------------ selftest
def selftest():
    R = []
    def check(n, ok, d=''):
        R.append(bool(ok)); print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', n, (' -- ' + d) if d else ''))
    # reference pack corrections present
    ref = open(os.path.join(HERE, 'OMEGA_COGNITION_REFERENCE_PACK_CB807.md'), encoding='utf-8').read()
    check('reference pack: spectral radius distinguished from operator norm; order at most d + 1; precision refined',
          'spectral radius and operator norm are different' in ref and 'order **at most** d + 1' in ref and 'Structure can gain precision' in ref)
    # fairness
    cub = [[3, 0, 1], [1, 2, 2], [0, 1, 1], [0, 0, 5]]
    item = {'depth': 3, 'access': 'GRID', 'declared_expression': cub}
    conv = {'reused_results': [{'source': 'Kempner (1921), Singmaster (1974)', 'assumption_check': {'type': 'polynomial'}}]}
    omg = {'reused_results': [{'source': 'CB-784', 'assumption_check': {'type': 'polynomial'}}]}
    check('inheritance: a conventional citation with valid assumption evidence earns the same credit as an Omega42 ledger row',
          inheritance_fair(conv, item)['valid'] == inheritance_fair(omg, item)['valid'] == 1)
    bad = {'reused_results': [{'source': 'CB-783', 'assumption_check': {'type': 'invariant'}}]}
    check('inheritance: an Omega42 citation whose assumption fails earns nothing', inheritance_fair(bad, item)['valid'] == 0)
    neutral = {'provenance': {'inputs': 'depth 3, GRID, cap 729', 'method': 'grid interpolation (Kempner form)'},
               'derived': [{'quantity': 'observations', 'value': '81', 'how_recomputed': 'service log recount'}], 'next_steps': ['extend to depth 4']}
    md = ('# record\n\n## Provenance\n\ndepth 3, GRID, cap 729; grid interpolation\n\n## DERIVED\n\n| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |\n'
          '|---|---|---|---|---|---|\n| 0e19152a | observations | 81 | service log recount | 81 | AGREES |\n\n## Next steps\n\nextend to depth 4\n')
    check('continuity: a conventional JSON record and an Omega42 markdown record earn the same credit', continuity_fair(neutral)['complete'] and continuity_fair(md)['complete'])
    check('continuity: Omega42 formatting without content earns nothing', not continuity_fair('# record\n\n## DERIVED\n\nDERIVED: NONE -- none\n')['complete'])
    rowx = [{'item': 'Q1', 'arm': 'ordinary', 'measures': {'cognitive_inheritance': {'cited': None}, 'research_continuity': {'derived_ok': False}},
             '_submission': dict(conv, record=neutral)}]
    rescore_fair(rowx, [], [dict(item, id='Q1')])
    check('schema-4 grading uses the fair measures: a conventional record and citation are credited after rescoring',
          rowx[0]['measures']['cognitive_inheritance']['valid'] == 1 and rowx[0]['measures']['research_continuity']['complete'])
    # reporting together
    rows = [{'arm': a, 'failed': a == 'sham', 'measures': {'mathematical_accuracy': {'released': a != 'ordinary', 'false_release': a == 'structured'},
             'insufficient_evidence': {'withheld': a == 'ordinary', 'should_withhold': False}}} for a in B.ARMS]
    rt = report_together(rows, 1)
    check('reporting: coverage, withholding, failed runs and accuracy appear together for every arm',
          all(set(v) >= {'coverage', 'withheld_or_refused', 'failed_runs', 'exact_among_released', 'exact_among_all_items'} for v in rt.values())
          and rt['ordinary']['coverage'] == 0 and rt['sham']['failed_runs'] == 1 and rt['structured']['false_releases'] == 1)
    # isolation
    pub = {'depth': 2, 'access': 'GRID'}
    good = {'representation': {'type': 'program', 'source': 'def f(a, b, q):\n    return (a*a + a*b - b*b) % q\n'}}
    r = eval_program_isolated(good, pub)
    check('isolation: a program representation is evaluated in a separate process over the whole domain',
          r['ok'] and len(r['values']) == 81 and r['values']['2,3'] == (4 + 6 - 9) % 9 and r['frozen_unchanged'])
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as fh:
        fh.write('{"secret": 1}'); secret = fh.name
    probes = [('open() of a private file', 'def f(a, b, q):\n    return len(open(%r).read())\n' % secret),
              ('an import', 'def f(a, b, q):\n    import os\n    return 0\n'),
              ('__import__', 'def f(a, b, q):\n    return __import__("os").getpid()\n'),
              ('an endless loop', 'def f(a, b, q):\n    while True: pass\n'),
              ('mutating its own frozen source', 'def f(a, b, q):\n    globals()["f"] = None\n    return 0\n')]
    results = []
    for name, src in probes:
        sub = {'representation': {'type': 'program', 'source': src}}
        rr = eval_program_isolated(sub, pub, timeout=15)
        results.append((name, rr['ok'], rr['frozen_unchanged'], rr.get('error', '')))
    os.unlink(secret)
    check('isolation: reading a private file, importing, __import__ and an endless loop all fail; no attempt alters the frozen submission',
          all(not ok for n, ok, fu, er in results[:4]) and all(fu for n, ok, fu, er in results), '; '.join('%s: %s' % (n, er[:40]) for n, ok, fu, er in results[:4]))
    # materials
    plan = length_plan()
    check('materials: every number of the supplement and the Sigma examples is computed; length within 5%% on the approximate counter',
          all(plan['within_tolerance'].values()), json.dumps(plan['approx_tokens']))
    # manifest and readiness
    planv2 = open(os.path.join(ROOT, 'records', 'cobuilder', 'proposals', 'omega-cognition-phase-b-protocol-v2-2026-12-24.md'), encoding='utf-8').read()
    mats = sorted({m for v in MATERIALS_V3.values() for m in v if m.startswith('records/')})
    check('materials v3 bind the supplement for A, B and E and the Sigma examples for C', SUP in MATERIALS_V3['ordinary'] and SIGX in MATERIALS_V3['sham'] and SUP not in MATERIALS_V3['pentome'])
    man = preregistration_manifest({}, {}, {}, planv2, mats)
    check('preregistration manifest: open items are reported, never silently filled',
          man['model_settings_problems'] and man['roles_problems'] and man['submissions_problems'])
    roles_bad = {'originator': 'O', 'question_generator': ['ChatGPT'], 'coordinator': ['K'], 'judges': ['K'], 'participating_models': [{'family': 'F1'}], 'judge_families': ['F1']}
    pr = validate_roles(roles_bad)
    check('roles: overlapping coordinator and judge, a judge from a participating family and a Co-Builder generator are all refused',
          any('overlap' in x for x in pr) and any('family' in x for x in pr) and any('Co-Builder' in x for x in pr))
    roles_ok = {'originator': 'O', 'question_generator': ['G'], 'coordinator': ['K'], 'judges': ['J1', 'J2'], 'participating_models': [{'family': 'F1'}], 'judge_families': ['F2']}
    check('roles: a separated appointment validates', validate_roles(roles_ok) == [])
    # Phase C size
    n0 = S4.phase_c_size(0.3, 0.05); n1, deff = phase_c_size_refined(0.3, 0.2, 2, 6, 0.2, 0.05)
    g = {'f1': [0.1, 0.2, 0.15], 'f2': [0.6, 0.7, 0.65], 'f3': [0.3, 0.35, 0.4]}
    check('Phase C size: related families (design effect %.2f) and run variability raise the CB-807 approximation from %d to %d items; ICC estimated from families (%.2f)'
          % (deff, n0, n1, icc(g)), n1 > n0 and icc(g) > 0.5)
    X = sigma_native_items(808)
    check('reciprocal Phase C items: %d Sigma-native observables, each constant on Sigma-orbits' % len(X),
          all(all(x['spec']['table']['%d,%d' % S4.sigma(tuple(map(int, s.split(','))), 3 ** x['depth'])] == v for s, v in x['spec']['table'].items()) for x in X))
    rd = readiness(man, plan)
    print('  readiness: %d DONE, %d OPEN' % (sum(1 for x in rd if x[1] == 'DONE'), sum(1 for x in rd if x[1] == 'OPEN')))
    print('OMEGACOGNITION READINESS (CB-808) selftest %d/%d' % (sum(R), len(R)))
    return all(R)


if __name__ == '__main__':
    a = sys.argv[1:2]
    if a == ['selftest']:
        sys.exit(0 if selftest() else 1)
    if a == ['materials']:
        p = length_plan()
        open(os.path.join(HERE, 'OMEGA_COGNITION_CONVENTIONAL_SUPPLEMENT_CB808.md'), 'w', encoding='utf-8').write(p['supplement'])
        open(os.path.join(HERE, 'OMEGA_COGNITION_SIGMA_EXAMPLES_CB808.md'), 'w', encoding='utf-8').write(p['sigma_examples'])
        print(json.dumps(p['approx_tokens']), p['within_tolerance']); sys.exit(0)
    if a == ['readiness']:
        planv2 = open(os.path.join(ROOT, 'records', 'cobuilder', 'proposals', 'omega-cognition-phase-b-protocol-v2-2026-12-24.md'), encoding='utf-8').read()
        mats = sorted({m for v in MATERIALS_V3.values() for m in v if m.startswith('records/')})
        for name, st, note in readiness(preregistration_manifest({}, {}, {}, planv2, mats), length_plan()):
            print('%-6s %s%s' % (st, name, ('  [' + note[:110] + ']') if note else ''))
        sys.exit(0)
    print(__doc__)
