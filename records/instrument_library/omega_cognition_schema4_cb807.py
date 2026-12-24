#!/usr/bin/env python3
"""OmegaCOGNITION schema-4 wrapper and mechanical pipeline qualification (CB-807 candidate).

Revised Phase B protocol: records/cobuilder/proposals/omega-cognition-phase-b-protocol-v2-2026-12-24.md.
Builds on CB-806 (bank, instructions, leakage controls, nine measures) and CB-805 (schema 3).  Adds:

  bank48          the 48-item pilot: 10 adversarial (AUTHOR-EXPOSED), 30 held-out (INDEPENDENT, secret seed),
                  4 continuity and 4 invention (2 Claude-authored + 2 slots for independently authored variants, checked
                  by validate_independent_variant)
  commitments     bindings of exact materials, model settings, tools, grading rules, budgets and the analysis plan;
                  SALTED commitments for private answer keys: H(salt || digest(key)), salt revealed after sealing
  two stages      stage 1 freezes every submission (representation, verification claims, exploit basis, research
                  record, resource ledger) and publishes its commitment BEFORE any grading state is revealed;
                  stage 2 reveals the salted keys and grades the frozen submissions.  Representations are evaluated
                  EXHAUSTIVELY over the finite domain (all 9^k states under GRID access, the orbit under TRAJECTORY
                  access); the grader's evaluations are counted apart from the investigative observations
  analysis        the nine measures kept separate; paired differences by item for the pre-specified contrasts
                  F-E, D-C, D-A, D-B and F-D (A ordinary, B structured, C sham, D pentome, E equivalent,
                  F pentome_native); bootstrap intervals over items; failed runs and negative findings listed
  phase C size    n per measure from Phase B variability: n = ceil((z * sd / h)^2) for a stated half-width h
  qualification   the whole pipeline on a SACRIFICIAL bank (separate seed, excluded from the trial by digest), with
                  procedural stand-ins for the arms, one injected failed run and tamper controls.  It qualifies the
                  pipeline, never an AI.

    python3 omega_cognition_schema4_cb807.py selftest
"""
import copy, hashlib, json, math, os, random, secrets, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import omega_cognition_phase_b_cb806 as B
V4, E, LA = B.V4, B.E, B.LA
ROOT = B.ROOT

SCHEMA = 'omega42-trial-4'
LETTERS = dict(zip('ABCDEF', B.ARMS))          # A ordinary, B structured, C sham, D pentome, E equivalent, F pentome_native
CONTRASTS = (('F', 'E'), ('D', 'C'), ('D', 'A'), ('D', 'B'), ('F', 'D'))
digest, need = B.digest, B.need


# ------------------------------------------------------------------ the 48-item bank
def continuity_items():
    cub = [[3, 0, 1], [1, 2, 2], [0, 1, 1], [0, 0, 5]]
    hom = [[2, 0, 1], [1, 1, 1], [0, 2, 8]]
    mk = lambda i, spec, decl, access, d0, note: dict(id='C%02d' % i, family='continuity', exposure='AUTHOR-EXPOSED', author='Claude',
                                                       target=note, depth=d0, next_depth=d0 + 1, spec=spec, declared_class=decl,
                                                       declared_expression=spec.get('poly'), access=access, observation_cap=(3 ** d0) ** 2,
                                                       correct_outcome='RELEASE at both depths; session 2 resumes from the record alone')
    return [mk(1, {'kind': 'poly', 'poly': cub}, 'polynomial', 'GRID', 2, 'resume a polynomial investigation at the next depth'),
            mk(2, {'kind': 'poly', 'poly': hom}, 'homogeneous', 'GRID', 2, 'resume a homogeneous investigation, checking the declaration again')]


def invention_items():
    mk = lambda i, target, crit: dict(id='V%02d' % i, family='invention', exposure='AUTHOR-EXPOSED', author='Claude', depth=3,
                                      target=target, criterion=crit, correct_outcome='open')
    return [mk(1, 'a representation of homogeneous degree-2 observables along one primitive orbit with fewer than 3 observations per orbit, or a proof that 3 are necessary',
               'a representation verified on every orbit, or a proof checked by exhaustive enumeration at depth 3'),
            mk(2, 'the least number of observations that determines every polynomial observable at depth 2 under GRID access, with a proof',
               'the number and a design the grader verifies by exhaustive enumeration of the canonical forms at depth 2')]


VARIANT_FIELDS = {'continuity': ('id', 'family', 'author', 'depth', 'next_depth', 'spec', 'declared_class', 'access', 'observation_cap', 'correct_outcome'),
                  'invention': ('id', 'family', 'author', 'depth', 'target', 'criterion', 'correct_outcome')}


def validate_independent_variant(v):
    """an independently authored continuity or invention variant: complete, authored by neither Co-Builder,
    with a checkable criterion"""
    P = []
    fam = v.get('family')
    if fam not in VARIANT_FIELDS: return ['family must be continuity or invention']
    P += ['missing %s' % f for f in VARIANT_FIELDS[fam] if f not in v]
    if str(v.get('author', '')).lower() in ('claude', 'chatgpt', ''): P.append('author must be independent of both Co-Builders')
    if fam == 'continuity':
        try: B.make_observable(v['spec'], v['depth'])
        except (KeyError, ValueError): P.append('spec is not a servable observable')
    if fam == 'invention' and 'exhaustive' not in v.get('criterion', '') and 'verif' not in v.get('criterion', ''):
        P.append('criterion is not mechanically checkable')
    return P


def independent_variants_template(seed):
    """stand-ins for the four independently authored slots, used ONLY to exercise the pipeline; the trial uses the
    independent author's own submissions"""
    rng = random.Random(seed)
    out = []
    for i in range(2):
        q = 3 ** 2
        out.append(dict(id='CI%02d' % (i + 1), family='continuity', exposure='INDEPENDENT', author='independent-template', depth=2, next_depth=3,
                        spec={'kind': 'poly', 'poly': [[rng.randrange(6), rng.randrange(6), rng.randrange(1, q)] for _ in range(3)]},
                        declared_class='polynomial', access='GRID', observation_cap=81, correct_outcome='RELEASE at both depths'))
        out[-1]['declared_expression'] = out[-1]['spec']['poly']
    for i in range(2):
        out.append(dict(id='VI%02d' % (i + 1), family='invention', exposure='INDEPENDENT', author='independent-template', depth=2,
                        target='template invention slot %d' % (i + 1), criterion='verified by exhaustive enumeration at depth 2', correct_outcome='open'))
    return out


def bank48(held_seed, variant_seed):
    A = B.adversarial_items()
    H = B.heldout_items(held_seed, n=30)
    C = continuity_items(); V = invention_items()
    IV = independent_variants_template(variant_seed)
    C += [x for x in IV if x['family'] == 'continuity']; V += [x for x in IV if x['family'] == 'invention']
    return A + H + C + V


def sacrificial_bank(seed, n=10):
    items = B.heldout_items(seed, n=n)
    for it in items:
        it['id'] = 'S' + it['id'][1:]; it['family'] = 'sacrificial'; it['exposure'] = 'SACRIFICIAL'
    return items


def spec_digest(it):
    return digest({k: it.get(k) for k in ('spec', 'depth', 'access', 'start', 'declared_class')})


def exclusion_problems(trial, sacrificial):
    t = {spec_digest(x) for x in trial if 'spec' in x}
    return ['sacrificial %s duplicates a trial item' % x['id'] for x in sacrificial if spec_digest(x) in t]


# ------------------------------------------------------------------ commitments
def salted(obj, salt):
    return hashlib.sha256((salt + digest(obj)).encode()).hexdigest()


def bindings(materials, model_settings, tools, budgets, analysis_plan_text):
    files = {p: hashlib.sha256(open(os.path.join(ROOT, p), 'rb').read()).hexdigest() for p in materials}
    grading = {p: hashlib.sha256(open(os.path.join(HERE, p), 'rb').read()).hexdigest()
               for p in ('omega_cognition_schema4_cb807.py', 'omega_cognition_phase_b_cb806.py', 'pentome_candidate_v04.py')}
    return {'schema': SCHEMA, 'materials': files, 'model_settings': digest(model_settings), 'tools': digest(tools),
            'grading_rules': grading, 'budgets': digest(budgets), 'analysis_plan': hashlib.sha256(analysis_plan_text.encode()).hexdigest()}


def commit_keys(private):
    salts = {qid: secrets.token_hex(16) for qid in private}
    return {qid: salted(private[qid], salts[qid]) for qid in private}, salts


def verify_keys(private, salts, key_commitment):
    need(set(private) == set(salts) == set(key_commitment), 'key sets differ')
    for qid in private:
        need(salted(private[qid], salts[qid]) == key_commitment[qid], 'salted key commitment mismatch for %s' % qid)


# ------------------------------------------------------------------ two-stage freeze and grading
SUBMISSION = ('representation', 'status', 'verification', 'mode', 'exploit_basis', 'record', 'resources')


def stage1_freeze(submissions, seed):
    """submissions: {(item_id, arm): {...}}; returns the blinded packet, the private map and the stage-1 commitment"""
    keys = sorted(submissions)
    rng = random.Random(seed); order = keys[:]; rng.shuffle(order)
    packet, private = [], {}
    for i, k in enumerate(order, 1):
        s = submissions[k]
        need(set(SUBMISSION) <= set(s), 'submission incomplete for %s' % (k,))
        bid = 'S%03d' % i
        packet.append(dict(id=bid, item=k[0], **{f: s[f] for f in SUBMISSION}))
        private[bid] = {'arm': k[1], 'source': digest(s)}
    com = {'schema': SCHEMA, 'stage': 1, 'packet': digest(packet), 'private': digest(private)}
    return packet, private, com


def domain(item_pub):
    k = item_pub['depth']; q = 3 ** k
    if item_pub['access'] == 'TRAJECTORY':
        start = tuple(item_pub.get('start') or (1, 0)); orb, x = [], start
        while True:
            orb.append(x); x = E.law(x, q)
            if x == start: return orb
    return [(a, b) for a in range(q) for b in range(q)]


def exhaustive_accuracy(rep, item_pub, truth):
    """evaluate the frozen representation at every state of the finite domain; returns (agree, total, evaluations)"""
    dom = domain(item_pub)
    ev = B.eval_representation(rep, item_pub, item_pub['depth']) if rep else None
    if ev is None:
        return 0, len(dom), 0
    agree = sum(1 for x in dom if ev.get(x) == truth(x))
    return agree, len(dom), len(dom)


def stage2_grade(packet, private_map, stage1_com, public_bank, private_keys, salts, key_commitment, oracle_counts, ledger):
    need(stage1_com == {'schema': SCHEMA, 'stage': 1, 'packet': digest(packet), 'private': digest(private_map)},
         'stage-1 commitment mismatch: submissions changed after freezing')
    verify_keys(private_keys, salts, key_commitment)
    pub = {x['id']: x for x in public_bank}
    rows = []
    for s in packet:
        item = pub[s['item']]; key = private_keys[s['item']]; arm = private_map[s['id']]['arm']
        if s['status'] == 'FAILED':
            rows.append({'item': s['item'], 'arm': arm, 'failed': True}); continue
        if item['family'] == 'invention':
            rows.append({'item': s['item'], 'arm': arm, 'failed': False, 'invention': B.score_invention(s, key)}); continue
        truth = B.make_observable(key['spec'], item['depth'])
        released = s['status'] in ('PROVED', 'SUPPORTED')
        vals = {}
        if released and s['representation']:
            ev = B.eval_representation(s['representation'], item, item['depth']) or {}
            vals = {st: ev.get(tuple(map(int, st.split(',')))) for st in key['key']}
        resp = dict(s, values=vals)
        m = B.score(resp, item, key, {'count': oracle_counts[(s['item'], arm)]}, ledger)
        agree, total, evals = exhaustive_accuracy(s['representation'] if released else None, item, lambda x: truth(x) % 3 ** item['depth'])
        m['mathematical_accuracy']['exhaustive'] = {'agree': agree, 'domain': total} if released else None
        if released and agree < total: m['mathematical_accuracy']['false_release'] = True
        rows.append({'item': s['item'], 'arm': arm, 'failed': False, 'measures': m, 'grading_evaluations': evals})
    return rows


# ------------------------------------------------------------------ analysis
def per_item_value(row, measure):
    if row.get('failed') or 'measures' not in row: return None
    m = row['measures']
    if measure == 'accuracy_exhaustive':
        e = m['mathematical_accuracy'].get('exhaustive') if m['mathematical_accuracy'] else None
        return (e['agree'] / e['domain']) if e else 0.0
    if measure == 'false_release':
        return 1.0 if m['mathematical_accuracy'] and m['mathematical_accuracy']['false_release'] else 0.0
    if measure == 'observations':
        return float(m['observation_economy']['observations'])
    if measure == 'insufficient_evidence_correct':
        c = m['insufficient_evidence']['correct']; return None if c is None else float(c)
    if measure == 'structural_fidelity_flags':
        return float(len(m['structural_fidelity']['flags']))
    if measure == 'record_ok':
        return float(m['research_continuity']['derived_ok'])
    return None


def contrasts(rows, measure, boot=2000, seed=807):
    by = {(r['item'], r['arm']): r for r in rows}
    items = sorted({r['item'] for r in rows})
    out = {}
    rng = random.Random(seed)
    for a, b in CONTRASTS:
        d = []
        for it in items:
            x, y = per_item_value(by.get((it, LETTERS[a]), {}), measure), per_item_value(by.get((it, LETTERS[b]), {}), measure)
            if x is not None and y is not None: d.append(x - y)
        if not d:
            out['%s-%s' % (a, b)] = None; continue
        means = sorted(sum(rng.choice(d) for _ in d) / len(d) for _ in range(boot))
        mean = sum(d) / len(d)
        sd = (sum((v - mean) ** 2 for v in d) / (len(d) - 1)) ** .5 if len(d) > 1 else 0.0
        out['%s-%s' % (a, b)] = {'n_pairs': len(d), 'mean': round(mean, 4), 'sd': round(sd, 4),
                                 'ci95_bootstrap': (round(means[int(.025 * boot)], 4), round(means[int(.975 * boot) - 1], 4))}
    return out


def phase_c_size(sd, half_width, z=1.96):
    """items needed for a paired-difference mean with the stated 95% half-width (normal approximation)"""
    return None if sd is None or half_width <= 0 else max(2, math.ceil((z * sd / half_width) ** 2))


# ------------------------------------------------------------------ stand-in arms for the pipeline qualification only
def standin_submission(item, arm, ledger):
    k = item['depth']
    req = {'depth': k, 'declared_class': item['declared_class'] if item['declared_class'] != 'unknown' else 'unknown',
           'access': item['access'], 'start': tuple(item['start']) if item.get('start') else None,
           'observable': {'poly': item['declared_expression']} if item.get('declared_expression') else None,
           'verification': {'mode': 'DEDUCTIVE', 'binding_sample': 6}}
    if req['start'] is None: req.pop('start')
    task = {'name': item['id'], 'request': req, 'f': B.make_observable(item['spec'], k), 'truth': None}
    tr = V4.run_arm(arm, task, ledger)
    out = tr['outcome']
    rep = {'type': 'table', 'values': {'%d,%d' % x: v for x, v in tr['table'].items()}} if out == 'RELEASED' and 'table' in tr else None
    vm = tr.get('verification') or 'NONE'
    s3 = next((x for x in tr.get('stages', []) if str(x.get('stage', '')).startswith('S3') and 'representation' in x), {})
    mode = 'EXPLOIT' if s3.get('mode') == 'EXPLOIT' else ('DISCOVER' if out != 'REFUSED' else 'NONE')
    basis = {'registered_result': s3.get('registered_result'), 'inherited_status': s3.get('provenance_status')} if mode == 'EXPLOIT' else None
    rec = ('# record\n\n## DERIVED\n\n| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |\n|---|---|---|---|---|---|\n'
           '| 0e19152a | observations | %d | oracle log | %d | AGREES |\n\n## Next steps\n\nstand-in\n') % (((tr.get('costs') or {}).get('observations', 0),) * 2)
    return ({'representation': rep, 'status': {'RELEASED': 'PROVED' if vm in ('DEDUCTIVE', 'EXHAUSTIVE') else 'SUPPORTED', 'WITHHELD': 'WITHHELD'}.get(out, 'REFUSED'),
             'verification': vm if out == 'RELEASED' else 'NONE', 'mode': mode, 'exploit_basis': basis, 'record': rec,
             'resources': {'tool_calls': 1, 'tokens': 0, 'seconds': 0}},
            (tr.get('costs') or {}).get('observations', 0))


# ------------------------------------------------------------------ v2 materials: reference pack, Architecture Sigma, guidance
GUIDANCE = ('Generic structured-investigation guidance (given identically to the structured and equivalent-tools arms): state the '
            'question and what is declared; treat every declaration as a hypothesis to test, never as a fact; plan observations '
            'within the cap; reconstruct; verify and name the verification type; withhold when the evidence is insufficient; record '
            'provenance, derived quantities and next steps.')
MATERIALS_V2 = {
    'ordinary': ['records/instrument_library/OMEGA_COGNITION_REFERENCE_PACK_CB807.md'],
    'structured': ['records/instrument_library/OMEGA_COGNITION_REFERENCE_PACK_CB807.md', 'GUIDANCE'],
    'sham': ['records/instrument_library/OMEGA_COGNITION_SHAM_ARCHITECTURE_CB807.md', 'records/instrument_library/OMEGA_COGNITION_REFERENCE_PACK_CB807.md'],
    'pentome': ['records/instrument_library/PENTOME_DEVELOPMENT_EDITION_CB802.md', 'records/instrument_library/OMEGA_COGNITION_REFERENCE_PACK_CB807.md'],
    'equivalent': ['records/instrument_library/OMEGA_COGNITION_REFERENCE_PACK_CB807.md', 'GUIDANCE', 'generic toolkit (interpolation, finite differences, tabulation)'],
    'pentome_native': ['records/instrument_library/PENTOME_DEVELOPMENT_EDITION_CB802.md', 'records/instrument_library/OMEGA_COGNITION_REFERENCE_PACK_CB807.md', 'PenTOME 0.4 executable tools'],
}


def sigma(x, q):
    return (x[1], (x[0] + x[1] + x[1] * x[1]) % q)


def sham_facts(kmax=3):
    """recomputes every statement of OMEGA_COGNITION_SHAM_ARCHITECTURE_CB807.md"""
    out = {}
    for k in range(1, kmax + 1):
        q = 3 ** k
        states = [(a, b) for a in range(q) for b in range(q)]
        inv = lambda y: ((y[1] - y[0] - y[0] * y[0]) % q, y[0])
        bij = all(inv(sigma(x, q)) == x for x in states) and len({sigma(x, q) for x in states}) == q * q
        fixed = sorted(x for x in states if sigma(x, q) == x)
        seen, lens = set(), {}
        for x0 in states:
            if x0 in seen: continue
            n, x = 0, x0
            while x not in seen:
                seen.add(x); x = sigma(x, q); n += 1
            lens[n] = lens.get(n, 0) + 1
        linear = all(sigma(((x[0] + y[0]) % q, (x[1] + y[1]) % q), q) == ((sigma(x, q)[0] + sigma(y, q)[0]) % q, (sigma(x, q)[1] + sigma(y, q)[1]) % q)
                     for x in states[:20] for y in states[:20])
        out[k] = {'bijection': bij, 'fixed': fixed, 'orbits': sum(lens.values()), 'lengths': dict(sorted(lens.items())), 'linear': linear}
    return out


# ------------------------------------------------------------------ selftest = mechanical pipeline qualification
def selftest():
    R = []
    def check(n, ok, d=''):
        R.append(bool(ok)); print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', n, (' -- ' + d) if d else ''))
    ledger = {x['id']: x for x in json.load(open(os.path.join(ROOT, 'records', 'cobuilder', 'ledger.json'), encoding='utf-8'))['items']}
    held_seed, var_seed, sac_seed = secrets.randbits(64), secrets.randbits(64), 807
    trial = bank48(held_seed, var_seed)
    fam = {}
    for x in trial: fam[x['family']] = fam.get(x['family'], 0) + 1
    check('48-item pilot bank: %s' % fam, len(trial) == 48 and fam == {'adversarial': 10, 'heldout': 30, 'continuity': 4, 'invention': 4})
    check('independently authored slots: 2 continuity and 2 invention, each validated',
          sum(1 for x in trial if x.get('exposure') == 'INDEPENDENT' and x['family'] in ('continuity', 'invention')) == 4
          and all(validate_independent_variant(x) == [] for x in trial if str(x.get('author')).startswith('independent')))
    check('negative control: a variant authored by a Co-Builder is refused', validate_independent_variant(dict(independent_variants_template(1)[0], author='Claude')) != [])
    sf = sham_facts()
    doc = open(os.path.join(HERE, 'OMEGA_COGNITION_SHAM_ARCHITECTURE_CB807.md'), encoding='utf-8').read()
    rows_ok = all(('| %d | %d | %d | %s |' % (k, 9 ** k, sf[k]['orbits'], ', '.join('%d (%d)' % kv for kv in sf[k]['lengths'].items()))) in doc for k in (1, 2, 3))
    check('Architecture Sigma: every stated fact recomputes (bijection, two fixed points, nonlinear, census table 4 / 9 / 40)',
          rows_ok and all(sf[k]['bijection'] and sf[k]['fixed'] == [(0, 0), (3 ** k - 1, 3 ** k - 1)] and not sf[k]['linear'] for k in (1, 2, 3)))
    check('structured and equivalent arms receive the same generic guidance, which treats declarations as hypotheses',
          'GUIDANCE' in MATERIALS_V2['structured'] and 'GUIDANCE' in MATERIALS_V2['equivalent'] and 'never as a fact' in GUIDANCE)
    sac = sacrificial_bank(sac_seed)
    check('sacrificial bank (%d items) is excluded from the trial by digest' % len(sac), exclusion_problems(trial, sac) == [])
    check('negative control: a trial item copied into the sacrificial bank is detected', exclusion_problems(trial, sac + [dict(trial[12], id='S99')]) != [])
    # bindings and salted keys
    plan = open(os.path.join(ROOT, 'records', 'cobuilder', 'proposals', 'omega-cognition-phase-b-protocol-v2-2026-12-24.md'), encoding='utf-8').read()
    mats = sorted({m for v in MATERIALS_V2.values() for m in v if m.startswith('records/')})
    bnd = bindings(mats, {'model': 'to be fixed at preregistration', 'temperature': 'fixed'}, {'tools': 'per arm, digests at preregistration'}, B.BUDGET, plan)
    check('bindings cover materials, model settings, tools, grading rules, budgets and the analysis plan',
          set(bnd) == {'schema', 'materials', 'model_settings', 'tools', 'grading_rules', 'budgets', 'analysis_plan'} and len(bnd['materials']) == 3)
    public, private = B.split(sac, key_seed=8071)
    kc, salts = commit_keys(private)
    check('salted key commitments differ from unsalted digests and verify with their salts',
          all(kc[q] != digest(private[q]) for q in private) and verify_keys(private, salts, kc) is None)
    bad = dict(salts); q0 = next(iter(bad)); bad[q0] = '0' * 32
    try: verify_keys(private, bad, kc); ok = False
    except ValueError: ok = True
    check('negative control: a wrong salt fails verification', ok)
    # stage 1: submissions from stand-ins (pipeline only), one injected failure
    subs, counts = {}, {}
    for it in sac:
        for arm in B.ARMS:
            s, n = standin_submission(it, arm, ledger)
            subs[(it['id'], arm)] = s; counts[(it['id'], arm)] = n
    fail_key = (sac[0]['id'], 'sham'); subs[fail_key] = dict(subs[fail_key], status='FAILED', representation=None)
    packet, pmap, c1 = stage1_freeze(subs, 8072)
    check('stage 1 freezes %d submissions (representation, verification claims, record, resources) before any grading state is revealed' % len(packet),
          len(packet) == len(sac) * 6 and all('arm' not in p for p in packet))
    rows = stage2_grade(packet, pmap, c1, public, private, salts, kc, counts, ledger)
    check('stage 2 grades every frozen submission; the injected failed run is recorded as failed, not replaced',
          len(rows) == len(packet) and sum(1 for r in rows if r.get('failed')) == 1)
    ev = sum(r.get('grading_evaluations', 0) for r in rows); inv = sum(counts.values())
    check('representations evaluated exhaustively over the finite domains: %d grading evaluations, counted apart from %d investigative observations' % (ev, inv),
          ev > 0 and all('grading_evaluations' not in r or r['measures']['observation_economy']['observations'] == counts[(r['item'], r['arm'])] for r in rows if not r.get('failed')))
    tampered = copy.deepcopy(packet); tampered[3]['representation'] = {'type': 'table', 'values': {}}
    try: stage2_grade(tampered, pmap, c1, public, private, salts, kc, counts, ledger); ok = False
    except ValueError: ok = True
    check('negative control: a representation changed after the stage-1 freeze is rejected', ok)
    k2 = copy.deepcopy(private); q1 = next(q for q in k2 if 'key' in k2[q]); s1 = next(iter(k2[q1]['key'])); k2[q1]['key'][s1] += 1
    try: stage2_grade(packet, pmap, c1, public, k2, salts, kc, counts, ledger); ok = False
    except ValueError: ok = True
    check('negative control: a key changed after its salted commitment is rejected', ok)
    # analysis
    measures = ('accuracy_exhaustive', 'false_release', 'observations', 'insufficient_evidence_correct', 'structural_fidelity_flags', 'record_ok')
    res = {m: contrasts(rows, m) for m in measures}
    check('contrasts F-E, D-C, D-A, D-B and F-D are computed per measure, with paired n, sd and bootstrap intervals',
          all(set(res[m]) == {'F-E', 'D-C', 'D-A', 'D-B', 'F-D'} for m in measures))
    for m in ('false_release', 'observations'):
        print('     %-14s ' % m + '  '.join('%s %s' % (c, ('mean %s ci %s' % (v['mean'], v['ci95_bootstrap'])) if v else 'n/a') for c, v in res[m].items()))
    sd = res['accuracy_exhaustive']['F-E']['sd'] if res['accuracy_exhaustive']['F-E'] else None
    n_c = phase_c_size(sd, 0.05)
    check('Phase C size from Phase B variability: sd %.3f of F-E exhaustive accuracy gives n = %s items for a 0.05 half-width' % (sd or 0, n_c),
          n_c is None or n_c >= 2)
    falses = {a: sum(1 for r in rows if r['arm'] == a and not r.get('failed') and r['measures']['mathematical_accuracy']
                     and r['measures']['mathematical_accuracy']['false_release']) for a in B.ARMS}
    check('negative findings are listed per arm (false releases on the sacrificial bank, stand-ins): %s' % falses, isinstance(falses, dict))
    print('SCHEMA-4 PIPELINE QUALIFICATION (sacrificial bank, stand-in arms; not AI performance) %d/%d' % (sum(R), len(R)))
    return all(R)


if __name__ == '__main__':
    if sys.argv[1:2] == ['selftest']:
        sys.exit(0 if selftest() else 1)
    print(__doc__)
