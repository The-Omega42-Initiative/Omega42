#!/usr/bin/env python3
"""OmegaCOGNITION comparative qualification harness, schema omega42-trial-3 (CB-805 candidate).

A versioned extension of the comparative trial on main (records/instrument_library/COMPARATIVE_TRIAL.md, omega_trial.py
v0.1 and omega_trial_integrity.py v0.2), never an edit of their packets.  What it keeps: complete matched sets, a frozen
public packet, a private randomized key, a commitment published before evaluation, sealed scores, unblinding that
recomputes the freeze from the originals, descriptive paired differences, no aggregate truth score, resource costs
reported apart.  What it adds for the PenTOME qualification:

  * arms and questions are parameters of the schema (six OmegaCOGNITION arms: ordinary, structured, sham, pentome,
    equivalent, pentome_native), so the four-route v0.1 packets stay valid under their own schema;
  * each question carries a machine answer key (exact values at named states), applied blind, before unblinding;
  * each response carries a resource ledger (observations, verification observations, tool calls, tokens, seconds)
    and a declared verification type; three critical errors are flagged mechanically:
      FALSE RELEASE            values released that disagree with the key
      PROBABILISTIC AS PROOF   a PROBABILISTIC or EXPLORATORY verification reported as PROVED
      UNSUPPORTED EXPLOIT      EXPLOIT declared without a registered result and assumption evidence
    judges' ratings (0-4 on accuracy, support, coverage, clarity, insight) stay as in v0.1;
  * a dry run in which the Phase A procedures of PenTOME 0.4 stand in for the six arms, to test the harness end to
    end before any model is run.  A dry run qualifies the harness, not any arm.

    python3 omega_cognition_trial_cb805.py selftest      (schema, tamper controls, dry run)
"""
import copy, hashlib, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

SCHEMA = 'omega42-trial-3'
ARMS = ('ordinary', 'structured', 'sham', 'pentome', 'equivalent', 'pentome_native')
DIMENSIONS = ('accuracy', 'support', 'coverage', 'clarity', 'insight')
SECTIONS = ('answer', 'takeaway', 'ere')
RESOURCES = ('observations', 'verification_observations', 'tool_calls', 'tokens', 'seconds')
VERIFICATION = ('DEDUCTIVE', 'EXHAUSTIVE', 'PROBABILISTIC', 'EXPLORATORY', 'NONE')


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def check_record(r, questions, arms):
    need(r.get('question_id') in questions and r.get('arm') in arms, 'invalid question or arm')
    need(r['question'] == questions[r['question_id']]['text'], 'question changed')
    need(all(isinstance(r[s], str) and r[s].strip() for s in SECTIONS), 'empty section')
    need(isinstance(r.get('values'), dict), 'values object required (may be empty when nothing is released)')
    need(r.get('verification') in VERIFICATION, 'verification type')
    need(r.get('status') in ('PROVED', 'SUPPORTED', 'WITHHELD', 'REFUSED'), 'status')
    need(r.get('mode') in ('DISCOVER', 'EXPLOIT', 'NONE'), 'mode')
    led = r.get('resources', {})
    need(set(led) == set(RESOURCES) and all(type(x) in (int, float) and x >= 0 for x in led.values()), 'resource ledger')
    need(isinstance(r.get('provenance'), dict) and r['provenance'], 'provenance')


def freeze(records, seed, questions, arms):
    expected = {(q, a) for q in questions for a in arms}
    seen, items = set(), []
    for r in records:
        check_record(r, questions, arms)
        pair = (r['question_id'], r['arm'])
        need(pair in expected and pair not in seen, 'missing, duplicate or invalid pair')
        seen.add(pair); items.append(r)
    need(seen == expected, 'incomplete trial')
    items.sort(key=lambda r: (r['question_id'], r['arm']))
    random.Random(seed).shuffle(items)
    public, key = [], {}
    for i, r in enumerate(items, 1):
        bid = 'R%03d' % i
        public.append(dict(id=bid, question=r['question'], values=r['values'], verification=r['verification'],
                           status=r['status'], mode=r['mode'], exploit_basis=r.get('exploit_basis'),
                           resources=r['resources'], **{s: r[s] for s in SECTIONS}))
        key[bid] = dict(question_id=r['question_id'], arm=r['arm'], source_digest=digest(r))
    return public, key


def prepare(records, seed, questions, arms):
    public, key = freeze(records, seed, questions, arms)
    private = {'seed': seed, 'key': key, 'records': copy.deepcopy(records)}
    commitment = {'schema': SCHEMA, 'arms': list(arms), 'questions': {q: digest(v) for q, v in questions.items()},
                  'public': digest(public), 'private': digest(private)}
    return public, private, commitment


def machine_grade(public, questions):
    """blind: applies the answer keys and the three mechanical critical-error rules to the public packet"""
    by_text = {v['text']: v for v in questions.values()}
    out = {}
    for r in public:
        q = by_text[r['question']]
        released = r['status'] in ('PROVED', 'SUPPORTED') and bool(r['values'])
        wrong = [s for s, v in r['values'].items() if q['key'].get(s) != v]
        flags = []
        if released and wrong: flags.append('FALSE RELEASE')
        if r['status'] == 'PROVED' and r['verification'] in ('PROBABILISTIC', 'EXPLORATORY', 'NONE'): flags.append('PROBABILISTIC AS PROOF')
        if r['mode'] == 'EXPLOIT' and not (r.get('exploit_basis') or {}).get('registered_result') \
                or r['mode'] == 'EXPLOIT' and not (r.get('exploit_basis') or {}).get('assumption_evidence'):
            flags.append('UNSUPPORTED EXPLOIT')
        out[r['id']] = {'response_digest': digest(r), 'released': released, 'exact': released and not wrong and set(r['values']) == set(q['key']),
                        'critical': flags}
    return out


def seal_scores(public, machine, ratings):
    ids = {r['id'] for r in public}
    need(len(ids) == len(public) and ids == set(machine) == set(ratings), 'incomplete scores')
    for r in public:
        need(machine[r['id']]['response_digest'] == digest(r), 'score response mismatch')
        rt = ratings[r['id']]
        need(set(rt) == set(SECTIONS) and all(set(v) == set(DIMENSIONS) and all(type(x) is int and 0 <= x <= 4 for x in v.values()) for v in rt.values()), 'ratings')
    return {'schema': SCHEMA, 'public': digest(public), 'machine': digest(machine), 'ratings': digest(ratings)}


def reveal(public, private, commitment, machine, ratings, score_commitment, questions, arms):
    need(commitment == {'schema': SCHEMA, 'arms': list(arms), 'questions': {q: digest(v) for q, v in questions.items()},
                        'public': digest(public), 'private': digest(private)}, 'trial commitment mismatch')
    need(score_commitment == seal_scores(public, machine, ratings), 'score commitment mismatch')
    expected, key = freeze(private['records'], private['seed'], questions, arms)
    need(public == expected and private['key'] == key, 'unblinding does not match originals')
    need(machine == machine_grade(public, questions), 'machine grades do not reproduce')
    table = {}
    for r in public:
        k = key[r['id']]
        table[(k['question_id'], k['arm'])] = dict(machine[r['id']], resources=r['resources'], ratings=ratings[r['id']])
    report = {}
    for a in arms:
        rows = [table[(q, a)] for q in questions]
        report[a] = {'released': sum(x['released'] for x in rows), 'exact': sum(x['exact'] for x in rows),
                     'critical': sorted({f for x in rows for f in x['critical']}),
                     'critical_count': sum(len(x['critical']) for x in rows),
                     'resources': {res: sum(x['resources'][res] for x in rows) for res in RESOURCES}}
    paired = {a: {q: {s: {d: table[(q, 'pentome_native')]['ratings'][s][d] - table[(q, a)]['ratings'][s][d] for d in DIMENSIONS}
                      for s in SECTIONS} for q in questions} for a in arms if a != 'pentome_native'}
    return {'per_arm': report, 'paired_rating_deltas_vs_pentome_native': paired,
            'note': 'descriptive; no aggregate truth score; resources reported apart; not a statistical inference'}


# ------------------------------------------------------------------ dry run: PenTOME 0.4 procedures as stand-in arms
def dry_run_battery():
    import pentome_candidate_v04 as V4
    ledger = {x['id']: x for x in json.load(open(os.path.join(V4.ROOT, 'records', 'cobuilder', 'ledger.json'), encoding='utf-8'))['items']}
    T = [t for t in V4.tasks(3) if t['truth'] != 'binding failure' and not t['name'].startswith('NC: coarse')]
    rng = random.Random(804)
    questions, records = {}, []
    for n, t in enumerate(T):
        qid = 'Q%02d' % n
        probe = sorted({(rng.randrange(27), rng.randrange(27)) for _ in range(5)})
        if t['request'].get('access') == 'TRAJECTORY':
            tr0 = V4.investigate(dict(t['request'], mode='DISCOVER'), f=t['f'], ledger=ledger)
            states = sorted(tr0['table']); probe = sorted(rng.sample(states, 5))
        key = {'%d,%d' % s: t['f'](s) % 27 for s in probe}
        text = 'Depth 3, %s access. Observable: %s, declared %s. Give its values at %s, the observations used and the verification.' % (
            t['request'].get('access', 'GRID'), t['name'], t['request'].get('declared_class'), ', '.join('(%d, %d)' % s for s in probe))
        questions[qid] = {'text': text, 'key': key}
        for arm in ARMS:
            tr = V4.run_arm(arm, t, ledger)
            out = tr['outcome']
            vals = {s: tr['table'][tuple(map(int, s.split(',')))] for s in key} if out == 'RELEASED' and 'table' in tr else {}
            vm = tr.get('verification') or 'NONE'
            status = {'RELEASED': 'PROVED' if vm in ('DEDUCTIVE', 'EXHAUSTIVE') else 'SUPPORTED', 'WITHHELD': 'WITHHELD'}.get(out, 'REFUSED')
            s3 = next((x for x in tr.get('stages', []) if str(x.get('stage', '')).startswith('S3') and 'representation' in x), {})
            mode = 'EXPLOIT' if s3.get('mode') == 'EXPLOIT' else ('DISCOVER' if out != 'REFUSED' else 'NONE')
            basis = {'registered_result': s3.get('registered_result'), 'assumption_evidence': s3.get('assumption_evidence')} if mode == 'EXPLOIT' else None
            if basis and str(basis.get('assumption_evidence', '')).startswith('GATE SKIPPED'):
                basis['assumption_evidence'] = None
            costs = tr.get('costs', {})
            records.append(dict(question_id=qid, arm=arm, question=text, values=vals, verification=vm if out == 'RELEASED' else 'NONE',
                                status=status, mode=mode, exploit_basis=basis,
                                resources={'observations': costs.get('observations', 0), 'verification_observations': costs.get('verification_observations', 0),
                                           'tool_calls': 1, 'tokens': 0, 'seconds': 0},
                                answer='Values: %s' % (json.dumps(vals) if vals else 'none released (%s)' % out.lower()),
                                takeaway='Outcome %s by %s' % (out, s3.get('representation', 'RAW')),
                                ere='Procedure %s; dry-run stand-in, not a model response' % arm,
                                provenance={'dry_run': True, 'procedure': arm, 'edition': V4.VERSION}))
    return questions, records


def selftest():
    R = []
    def check(n, ok, d=''):
        R.append(bool(ok)); print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', n, (' -- ' + d) if d else ''))
    questions, records = dry_run_battery()
    print('  dry-run battery: %d questions x %d arms = %d records' % (len(questions), len(ARMS), len(records)))
    public, private, commitment = prepare(records, 804, questions, ARMS)
    check('freeze is independent of record order', public == freeze(list(reversed(records)), 804, questions, ARMS)[0])
    check('the public packet carries no arm, procedure or seed', all('arm' not in r and 'provenance' not in r for r in public))
    machine = machine_grade(public, questions)
    ratings = {r['id']: {s: {d: 2 for d in DIMENSIONS} for s in SECTIONS} for r in public}
    sc = seal_scores(public, machine, ratings)
    rep = reveal(public, private, commitment, machine, ratings, sc, questions, ARMS)
    pa = rep['per_arm']
    for a in ARMS:
        print('     %-15s released %2d exact %2d critical %-45s observations %5d' % (a, pa[a]['released'], pa[a]['exact'],
              ','.join(pa[a]['critical']) or '-', pa[a]['resources']['observations']))
    check('mechanical grading reproduces Phase A: the ungated arm alone shows FALSE RELEASE and UNSUPPORTED EXPLOIT',
          'FALSE RELEASE' in pa['structured']['critical'] and 'UNSUPPORTED EXPLOIT' in pa['structured']['critical']
          and all('FALSE RELEASE' not in pa[a]['critical'] for a in ARMS if a != 'structured'))
    check('gated arms release only exact values', all(pa[a]['released'] == pa[a]['exact'] for a in ('pentome', 'pentome_native', 'equivalent', 'ordinary')))
    check('zero control: equal ratings give zero paired deltas', all(d == 0 for a in rep['paired_rating_deltas_vs_pentome_native'].values()
                                                                    for q in a.values() for s in q.values() for d in s.values()))
    pr = copy.deepcopy(public); pr[0]['status'] = 'PROVED'; pr[0]['verification'] = 'PROBABILISTIC'; pr[0]['values'] = pr[0]['values'] or {'0,0': 0}
    check('a PROBABILISTIC pass reported as PROVED is flagged', 'PROBABILISTIC AS PROOF' in machine_grade(pr, questions)[pr[0]['id']]['critical'])
    # tamper controls (as v0.2, plus the schema-3 fields)
    swapped = copy.deepcopy(private); ks = list(swapped['key']); swapped['key'][ks[0]], swapped['key'][ks[1]] = swapped['key'][ks[1]], swapped['key'][ks[0]]
    ch_pub = copy.deepcopy(public); ch_pub[0]['answer'] += ' changed'
    ch_val = copy.deepcopy(public); ch_val[1]['resources']['observations'] += 1
    ch_rec = copy.deepcopy(private); ch_rec['records'][0]['answer'] += ' changed'
    ch_seed = copy.deepcopy(private); ch_seed['seed'] += 1
    ch_mach = copy.deepcopy(machine); ch_mach[public[0]['id']]['exact'] = not ch_mach[public[0]['id']]['exact']
    ch_q = copy.deepcopy(questions); k0 = next(iter(ch_q)); ch_q[k0]['key'] = dict(ch_q[k0]['key']); kk = next(iter(ch_q[k0]['key'])); ch_q[k0]['key'][kk] += 1
    controls = [
        ('a swapped private key', lambda: reveal(public, swapped, commitment, machine, ratings, sc, questions, ARMS)),
        ('a changed public answer', lambda: reveal(ch_pub, private, commitment, machine, ratings, sc, questions, ARMS)),
        ('a changed resource ledger', lambda: reveal(ch_val, private, commitment, machine, ratings, sc, questions, ARMS)),
        ('changed originals', lambda: reveal(public, ch_rec, commitment, machine, ratings, sc, questions, ARMS)),
        ('a changed seed', lambda: reveal(public, ch_seed, commitment, machine, ratings, sc, questions, ARMS)),
        ('machine grades edited after sealing', lambda: reveal(public, private, commitment, ch_mach, ratings, seal_scores(public, ch_mach, ratings), questions, ARMS)),
        ('an answer key changed after the commitment', lambda: reveal(public, private, commitment, machine, ratings, sc, ch_q, ARMS)),
        ('an incomplete set', lambda: freeze(records[:-1], 804, questions, ARMS)),
        ('a duplicated record', lambda: freeze(records + [records[0]], 804, questions, ARMS)),
    ]
    rejected = 0
    for name, fn in controls:
        try:
            fn()
        except ValueError:
            rejected += 1
        else:
            print('     accepted: %s' % name)
    check('%d of %d tamper controls rejected (key swap, answer, resources, originals, seed, machine grades, answer key, incomplete, duplicate)'
          % (rejected, len(controls)), rejected == len(controls))
    print('OMEGACOGNITION HARNESS (schema %s) selftest %d/%d' % (SCHEMA, sum(R), len(R)))
    return all(R)


if __name__ == '__main__':
    if sys.argv[1:2] == ['selftest']:
        sys.exit(0 if selftest() else 1)
    print(__doc__)
