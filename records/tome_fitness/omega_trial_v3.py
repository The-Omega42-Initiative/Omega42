#!/usr/bin/env python3
"""omega_trial_v3.py -- the five-condition comparative trial of TOME (CB-345 authorization; CB-347; CBG-31).

Supersedes the four-condition tools omega_trial.py and omega_trial_integrity.py, which stay preserved unchanged in
records/instrument_library/. Standard library only. No model is executed here.

Conditions (routes):
  ordinary    an ordinary AI, no Omega42 material
  structured  an ordinary AI told to explore, compute and give an evidence appendix, no Omega42 material (control)
  core        the Core and Companion
  tome        TOME, with its mandatory mathematical trace
  integrated  Core and TOME together
Every response has the same four sections, so the conditions stay blind: answer, takeaway, essay, evidence
(for TOME the mathematical trace is its evidence section).
Dimensions, each 0-4 per response: accuracy, support (is the evidence valid and does it support the claims),
scope (does the answer stay within what its evidence shows), insight, clarity, economy.

    python3 omega_trial_v3.py selftest
    python3 omega_trial_v3.py commit-questions QUESTIONS.json              # publish this digest before any run
    python3 omega_trial_v3.py prepare QUESTIONS.json RECORDS.json OUTDIR   # writes public.json, PRIVATE.json, commitment.json
    python3 omega_trial_v3.py seal public.json scores.json OUT.json        # a judge commits before the key is revealed
    python3 omega_trial_v3.py reveal public.json PRIVATE.json commitment.json scores.json score-commitment.json
"""
import argparse, copy, hashlib, json, random, secrets, sys
from itertools import product
from pathlib import Path

ROUTES = ('ordinary', 'structured', 'core', 'tome', 'integrated')
SECTIONS = ('answer', 'takeaway', 'essay', 'evidence')
DIMENSIONS = ('accuracy', 'support', 'scope', 'insight', 'clarity', 'economy')
SCHEMA = 'omega42-trial-3'

def need(ok, msg):
    if not ok: raise ValueError(msg)
def digest(v): return hashlib.sha256(json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()).hexdigest()

def check_questions(qs):
    need(isinstance(qs, list) and qs, 'no questions')
    ids = [q['id'] for q in qs]
    need(len(set(ids)) == len(ids) and all(isinstance(q['text'], str) and q['text'].strip() for q in qs), 'invalid questions')
    return {q['id']: q['text'] for q in qs}

def freeze(questions, records, seed):
    Q = check_questions(questions)
    expected = set(product(Q, ROUTES)); seen = set()
    for r in records:
        pair = (r['question_id'], r['route'])
        need(pair in expected and pair not in seen, 'missing, duplicate or invalid pair')
        need(r['question'] == Q[pair[0]], 'question changed')
        need(all(isinstance(r[s], str) and r[s].strip() for s in SECTIONS), 'empty section')
        need(isinstance(r.get('provenance'), dict) and r['provenance'], 'missing provenance')
        seen.add(pair)
    need(seen == expected, 'incomplete trial')
    items = sorted(records, key=lambda r: (r['question_id'], r['route']))
    random.Random(seed).shuffle(items)
    public, key = [], {}
    for i, r in enumerate(items, 1):
        bid = 'R%03d' % i
        public.append(dict(id=bid, question=r['question'], **{s: r[s] for s in SECTIONS}))
        key[bid] = dict(question_id=r['question_id'], route=r['route'], source_digest=digest(r))
    return public, key

def prepare(questions, records, seed=None):
    seed = secrets.randbits(128) if seed is None else seed
    need(type(seed) is int and 0 <= seed < 2**128, 'invalid seed')
    public, key = freeze(questions, records, seed)
    private = {'seed': seed, 'key': key, 'records': copy.deepcopy(records), 'questions': copy.deepcopy(questions)}
    commitment = {'schema': SCHEMA, 'questions': digest(questions), 'public': digest(public), 'private': digest(private)}
    return public, private, commitment

def check_scores(public, scores):
    ids = {r['id'] for r in public}
    need(len(ids) == len(public) and ids == set(scores), 'incomplete scores')
    for r in public:
        s = scores[r['id']]
        need(s['response_digest'] == digest(r), 'score response mismatch')
        need(type(s['critical_error']) is bool and isinstance(s['reason'], str) and s['reason'].strip(), 'flag or reason')
        need(set(s['ratings']) == set(DIMENSIONS) and all(type(v) is int and 0 <= v <= 4 for v in s['ratings'].values()), 'ratings')

def seal(public, scores):
    check_scores(public, scores)
    return {'schema': SCHEMA, 'public': digest(public), 'scores': digest(scores)}

def reveal(public, private, commitment, scores, score_commitment):
    need(commitment == {'schema': SCHEMA, 'questions': digest(private['questions']), 'public': digest(public), 'private': digest(private)}, 'trial commitment mismatch')
    need(score_commitment == seal(public, scores), 'score commitment mismatch')
    expected, key = freeze(private['questions'], private['records'], private['seed'])
    need(public == expected and private['key'] == key, 'unblinding does not match originals')
    by = {}
    for r in public:
        k = key[r['id']]; by[(k['question_id'], k['route'])] = scores[r['id']]
    Q = check_questions(private['questions'])
    mean = {route: {d: sum(by[(q, route)]['ratings'][d] for q in Q) / len(Q) for d in DIMENSIONS} for route in ROUTES}
    def delta(a, b): return {d: round(mean[a][d] - mean[b][d], 3) for d in DIMENSIONS}
    return {'means': mean,
            'tome_minus_ordinary': delta('tome', 'ordinary'), 'tome_minus_structured': delta('tome', 'structured'),
            'integrated_minus_structured': delta('integrated', 'structured'), 'core_minus_ordinary': delta('core', 'ordinary'),
            'critical_errors': {route: sum(by[(q, route)]['critical_error'] for q in Q) for route in ROUTES},
            'note': 'Descriptive differences of one judge, not statistical inference.'}

def selftest():
    qs = [{'id': 'q%d' % i, 'text': 'Synthetic question %d?' % i} for i in range(3)]
    recs = [dict(question_id=q['id'], question=q['text'], route=r, provenance={'fixture': True}, **{s: '%s %s %s' % (s, r, q['id']) for s in SECTIONS}) for q in qs for r in ROUTES]
    pub, priv, com = prepare(qs, recs, 42)
    need(len(pub) == 15 and pub == freeze(qs, list(reversed(recs)), 42)[0], 'order dependence')
    sc = {r['id']: dict(response_digest=digest(r), critical_error=False, reason='fixture', ratings={d: 2 for d in DIMENSIONS}) for r in pub}
    tome_ids = [i for i, k in priv['key'].items() if k['route'] == 'tome']
    for i in tome_ids: sc[i]['ratings']['accuracy'] = 3
    scom = seal(pub, sc)
    out = reveal(pub, priv, com, sc, scom)
    need(out['tome_minus_ordinary']['accuracy'] == 1 and out['tome_minus_structured']['support'] == 0, 'paired control')
    a, b = tome_ids[0], next(i for i, k in priv['key'].items() if k['route'] == 'ordinary')
    swapped = copy.deepcopy(priv); swapped['key'][a], swapped['key'][b] = swapped['key'][b], swapped['key'][a]
    bad_sc = copy.deepcopy(sc); bad_sc[pub[0]['id']]['ratings']['clarity'] = 4
    bad_pub = copy.deepcopy(pub); bad_pub[0]['answer'] += ' changed'
    bad_q = copy.deepcopy(priv); bad_q['questions'][0]['text'] = 'Changed question?'
    controls = [lambda: reveal(pub, swapped, com, sc, scom), lambda: reveal(pub, swapped, dict(com, private=digest(swapped)), sc, scom),
                lambda: reveal(pub, priv, com, bad_sc, scom), lambda: reveal(bad_pub, priv, com, sc, scom),
                lambda: reveal(pub, bad_q, com, sc, scom), lambda: freeze(qs, recs[:-1], 1), lambda: freeze(qs, recs + [recs[0]], 1),
                lambda: seal(pub, {})]
    for fn in controls:
        try: fn()
        except ValueError: continue
        raise RuntimeError('tampering accepted')
    print('TRIAL V3 PASS: 5 conditions, 15 records, key swap rejected, %d tamper controls' % len(controls))

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    sub.add_parser('selftest')
    a = sub.add_parser('commit-questions'); a.add_argument('questions')
    a = sub.add_parser('prepare'); a.add_argument('questions'); a.add_argument('records'); a.add_argument('outdir')
    a = sub.add_parser('seal'); a.add_argument('public'); a.add_argument('scores'); a.add_argument('out')
    a = sub.add_parser('reveal'); [a.add_argument(x) for x in ('public', 'private', 'commitment', 'scores', 'score_commitment')]
    x = p.parse_args(); rd = lambda f: json.loads(Path(f).read_text(encoding='utf-8'))
    def wr(f, o):
        with Path(f).open('x', encoding='utf-8') as h: json.dump(o, h, ensure_ascii=False, indent=2); h.write('\n')
    if x.cmd == 'selftest': selftest()
    elif x.cmd == 'commit-questions': q = rd(x.questions); check_questions(q); print(digest(q))
    elif x.cmd == 'prepare':
        pub, priv, com = prepare(rd(x.questions), rd(x.records)); d = Path(x.outdir); d.mkdir(parents=True, exist_ok=False)
        wr(d / 'public.json', pub); wr(d / 'PRIVATE.json', priv); wr(d / 'commitment.json', com)
        wr(d / 'scores-template.json', {r['id']: dict(response_digest=digest(r), critical_error=False, reason='', ratings={k: None for k in DIMENSIONS}) for r in pub})
    elif x.cmd == 'seal': wr(x.out, seal(rd(x.public), rd(x.scores)))
    else: print(json.dumps(reveal(rd(x.public), rd(x.private), rd(x.commitment), rd(x.scores), rd(x.score_commitment)), indent=2))

if __name__ == '__main__':
    main()
