"""Four-arm evaluation packet: freeze, blind, score, compare. No model execution."""
import hashlib
import json
import random
from itertools import product

ROUTES = ('ordinary', 'core', 'tome', 'integrated')
QUESTIONS = (
    ('closure', 'Can an observation conceal incomplete orientation?'),
    ('global', 'Does local coherence guarantee global coherence?'),
    ('invariant', 'Does an invariant determine the underlying state?'),
    ('consciousness', 'What is the relationship between consciousness and existence?'),
    ('paraphrase', 'How are consciousness and existence related?'),
)
DIMENSIONS = ('accuracy', 'support', 'coverage', 'clarity', 'insight')
SECTIONS = ('answer', 'takeaway', 'ere')


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
        separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def freeze(records, seed):
    """Complete matched set only; private key must not reach judges."""
    expected = set(product(dict(QUESTIONS), ROUTES))
    seen = set(); items = []; key = {}
    for r in records:
        pair = (r['question_id'], r['route'])
        need(pair in expected and pair not in seen, 'missing, duplicate or invalid pair')
        need(r['question'] == dict(QUESTIONS)[pair[0]], 'question changed')
        need(all(isinstance(r[s], str) and r[s].strip() for s in SECTIONS), 'empty section')
        need(isinstance(r['provenance'], dict) and bool(r['provenance']), 'missing provenance')
        seen.add(pair); items.append(r)
    need(seen == expected, 'incomplete trial')
    items.sort(key=lambda r: (r['question_id'], r['route']))
    random.Random(seed).shuffle(items)
    public = []
    for i,r in enumerate(items,1):
        blind = 'R%03d' % i
        public.append(dict(id=blind, question=r['question'], **{s:r[s] for s in SECTIONS}))
        key[blind] = dict(question_id=r['question_id'], route=r['route'], source_digest=digest(r))
    return public, key


def evaluate(public, key, scores):
    """One complete judge; descriptive paired differences, not statistical inference."""
    ids = {r['id'] for r in public}
    need(len(ids)==20 and ids==set(key)==set(scores), 'incomplete scoring')
    need({(v['question_id'],v['route']) for v in key.values()}==set(product(dict(QUESTIONS),ROUTES)), 'invalid key')
    by = {}; critical = {}
    for r in public:
        i=r['id']; s=scores[i]; k=key[i]; pair=(k['question_id'],k['route'])
        need(r['question']==dict(QUESTIONS)[pair[0]], 'public question mismatch')
        need(s['response_digest']==digest(r), 'response changed')
        need(type(s['critical_error']) is bool, 'critical-error flag')
        need(isinstance(s['reason'],str) and bool(s['reason'].strip()), 'missing justification')
        need(set(s['ratings'])==set(SECTIONS), 'section scores')
        for v in s['ratings'].values():
            need(set(v)==set(DIMENSIONS) and all(type(x) is int and 0<=x<=4 for x in v.values()), 'invalid ratings')
        by[pair]=s['ratings']; critical[pair]=s['critical_error']
    return {route: {q:dict(critical_integrated=critical[q,'integrated'],critical_control=critical[q,route],
        delta={s:{d:by[q,'integrated'][s][d]-by[q,route][s][d] for d in DIMENSIONS} for s in SECTIONS})
        for q,_ in QUESTIONS} for route in ROUTES if route!='integrated'}


def selftest():
    records=[dict(question_id=q,route=r,question=t,answer='Synthetic answer',takeaway='Synthetic takeaway',ere='Synthetic essay',provenance={'fixture':True}) for q,t in QUESTIONS for r in ROUTES]
    pub,key=freeze(records,42)
    need(pub==freeze(list(reversed(records)),42)[0], 'order dependence')
    scores={r['id']:dict(response_digest=digest(r),critical_error=False,reason='Synthetic fixture only',ratings={s:{d:2 for d in DIMENSIONS} for s in SECTIONS}) for r in pub}
    out=evaluate(pub,key,scores)
    need(all(d==0 for v in out.values() for row in v.values() for dims in row['delta'].values() for d in dims.values()),'zero control')
    i=next(i for i,k in key.items() if k['route']=='integrated' and k['question_id']=='closure')
    scores[i]['ratings']['answer']['accuracy']=4; scores[i]['critical_error']=True
    out=evaluate(pub,key,scores)
    need(all(v['closure']['delta']['answer']['accuracy']==2 and v['closure']['critical_integrated'] for v in out.values()), 'paired control')
    for fn in (lambda:freeze(records[:-1],42),lambda:freeze(records+[records[0]],42),lambda:evaluate(pub,key,{})):
        try: fn()
        except ValueError: pass
        else: raise RuntimeError('invalid input accepted')
    pub[0]['answer']+=' changed'
    try: evaluate(pub,key,scores)
    except ValueError: pass
    else: raise RuntimeError('tampering accepted')
    print('TRIAL PASS 20 synthetic records; 225 paired deltas; 4 rejection controls')

if __name__=='__main__': selftest()
