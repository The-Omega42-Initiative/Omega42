"""Trial v0.2: commit frozen packets and scores, audit unblinding against originals."""
import argparse
import copy
import json
from pathlib import Path
import secrets
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from omega_trial import ROUTES, QUESTIONS, SECTIONS, DIMENSIONS, freeze, digest, evaluate, need


def prepare(records, seed=None):
    if seed is None:
        seed = secrets.randbits(128)
    need(type(seed) is int and 0 <= seed < 2**128, 'invalid seed')
    public, key = freeze(records, seed)
    private = {'seed': seed, 'key': key, 'records': copy.deepcopy(records)}
    commitment = {'schema': 'omega42-trial-integrity-2',
                  'public': digest(public), 'private': digest(private)}
    return public, private, commitment


def seal_scores(public, scores):
    ids = {r['id'] for r in public}
    need(len(public) == len(ids) == 20 and ids == set(scores), 'incomplete scores')
    for row in public:
        s = scores[row['id']]
        need(s['response_digest'] == digest(row), 'score response mismatch')
        need(type(s['critical_error']) is bool, 'critical flag')
        need(isinstance(s['reason'], str) and bool(s['reason'].strip()), 'missing reason')
        need(set(s['ratings']) == set(SECTIONS), 'sections')
        for ratings in s['ratings'].values():
            need(set(ratings) == set(DIMENSIONS) and all(type(v) is int and 0 <= v <= 4 for v in ratings.values()), 'ratings')
    return {'public': digest(public), 'scores': digest(scores)}


def reveal(public, private, commitment, scores, score_commitment):
    need(commitment == {'schema': 'omega42-trial-integrity-2',
                        'public': digest(public), 'private': digest(private)}, 'trial commitment mismatch')
    need(score_commitment == seal_scores(public, scores), 'score commitment mismatch')
    expected, key = freeze(private['records'], private['seed'])
    need(public == expected and private['key'] == key, 'unblinding does not match originals')
    return evaluate(public, key, scores)


def selftest():
    records = [dict(question_id=q, question=t, route=r, answer='Answer '+r,
                    takeaway='Synthetic', ere='Synthetic', provenance={'fixture': True})
               for q,t in QUESTIONS for r in ROUTES]
    public, private, commitment = prepare(records, 42)
    scores = {row['id']: dict(response_digest=digest(row), critical_error=False,
              reason='Synthetic fixture', ratings={s: {d: 2 for d in DIMENSIONS} for s in SECTIONS}) for row in public}
    score_commitment = seal_scores(public, scores)
    result = reveal(public, private, commitment, scores, score_commitment)
    need(len(result) == 3, 'paired routes')
    pair = [i for i,k in private['key'].items() if k['question_id'] == 'closure' and k['route'] in ('ordinary','integrated')]
    swapped = copy.deepcopy(private)
    swapped['key'][pair[0]], swapped['key'][pair[1]] = swapped['key'][pair[1]], swapped['key'][pair[0]]
    evaluate(public, swapped['key'], scores)  # legacy vulnerability: accepted
    changed_scores = copy.deepcopy(scores)
    changed_scores[public[0]['id']]['ratings']['answer']['accuracy'] = 4
    changed_public = copy.deepcopy(public); changed_public[0]['answer'] += ' changed'
    changed_originals = copy.deepcopy(private); changed_originals['records'][0]['answer'] += ' changed'
    changed_seed = copy.deepcopy(private); changed_seed['seed'] += 1
    forged_commitment = dict(commitment, private=digest(swapped))
    controls = [
        lambda: reveal(public, swapped, commitment, scores, score_commitment),
        lambda: reveal(public, swapped, forged_commitment, scores, score_commitment),
        lambda: reveal(public, private, commitment, changed_scores, score_commitment),
        lambda: reveal(changed_public, private, commitment, scores, score_commitment),
        lambda: reveal(public, changed_originals, commitment, scores, score_commitment),
        lambda: reveal(public, changed_seed, commitment, scores, score_commitment),
        lambda: seal_scores(public+[public[0]], scores),
    ]
    for fn in controls:
        try:
            fn()
        except ValueError:
            continue
        raise RuntimeError('tampering accepted')
    print('TRIAL INTEGRITY PASS 20 records; 7 rejection controls; legacy key swap reproduced')


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write(path, obj):
    with Path(path).open('x', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('selftest')
    a = sub.add_parser('prepare'); a.add_argument('records'); a.add_argument('directory')
    a = sub.add_parser('seal'); a.add_argument('public'); a.add_argument('scores'); a.add_argument('output')
    a = sub.add_parser('reveal')
    for name in ('public','private','commitment','scores','score_commitment','output'):
        a.add_argument(name)
    args = p.parse_args()
    if args.command == 'selftest':
        selftest()
    elif args.command == 'prepare':
        public, private, commitment = prepare(read(args.records))
        dest = Path(args.directory); dest.mkdir(exist_ok=False)
        write(dest/'public.json', public); write(dest/'PRIVATE.json', private)
        write(dest/'commitment.json', commitment)
        template = {r['id']: dict(response_digest=digest(r), critical_error=None, reason='',
                    ratings={s: {d: None for d in DIMENSIONS} for s in SECTIONS}) for r in public}
        write(dest/'scores-template.json', template)
        print('Keep PRIVATE.json secret; publish commitment before evaluation.')
    elif args.command == 'seal':
        write(args.output, seal_scores(read(args.public), read(args.scores)))
    else:
        write(args.output, reveal(read(args.public), read(args.private), read(args.commitment),
                                read(args.scores), read(args.score_commitment)))


if __name__ == '__main__':
    main()
