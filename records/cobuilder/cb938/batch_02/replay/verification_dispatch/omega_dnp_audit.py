"""DNP research pilot: frozen claim records and explicit evidence audit.
Not natural-language verification or canonical M310.
"""
import hashlib
import json
from collections import Counter


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)


def freeze(record):
    return hashlib.sha256(canonical(record).encode('utf-8')).hexdigest()


def arithmetic(n):
    if len(n)!=3 or any(type(x) is not int or x<0 for x in n):
        raise ValueError('invalid substrate counts')
    r=[(5*x-1)%9+1 for x in n]
    a,freq=Counter(r).most_common(1)[0]
    if freq==1: a=r[0]
    arms=[(a+k)%24 for k in (5,18,8,12)]
    return {'roots':r,'anchor':a,'arms':arms}


def index(record, digest):
    if freeze(record)!=digest: raise ValueError('record changed after freeze')
    if not isinstance(record['question'],str) or not record['question']:
        raise ValueError('empty question')
    out={}
    for c in record['claims']:
        i=c['id']
        if not isinstance(i,str) or not i or i in out: raise ValueError('invalid claim ID')
        if not isinstance(c['basis'],dict) or not c['basis']: raise ValueError('missing basis')
        out[i]=c
    return out


def warrant(claim):
    if claim is None: return 'MISSING'
    if claim['kind']!='canonical-arithmetic': return 'UNTESTED'
    b=claim['basis']
    if b.get('representation')!='canonical-counts' or 'counts' not in b:
        return 'UNTESTED'
    expected=arithmetic(b['counts'])
    return 'PASS' if canonical(claim['value'])==canonical(expected) else 'FAIL'


def compare(core, core_hash, tome, tome_hash):
    a=index(core,core_hash); b=index(tome,tome_hash)
    if core['question']!=tome['question']: raise ValueError('question mismatch')
    rows=[]
    for i in sorted(a.keys()|b.keys()):
        x,y=a.get(i),b.get(i)
        if x is None or y is None: agreement='MISSING'
        elif x['kind']!=y['kind'] or canonical(x['basis'])!=canonical(y['basis']): agreement='INCOMPARABLE'
        else: agreement='AGREE' if canonical(x['value'])==canonical(y['value']) else 'DIFFER'
        rows.append({'id':i,'agreement':agreement,'core_check':warrant(x),'tome_check':warrant(y)})
    return {'question_sha256':hashlib.sha256(core['question'].encode()).hexdigest(),
            'claims':rows,'independence':'UNESTABLISHED','resonance':'NOT_COMPUTED',
            'scope':'arithmetic conditional on supplied counts; no semantic certification'}


def selftest():
    import copy
    checks=0
    # Exhaustively compare the post-extraction arithmetic against a separate majority rule.
    from itertools import product
    for n in product(range(19),repeat=3):
        r=[(5*x)%9 or 9 for x in n]
        a=r[1] if r[1]==r[2] else r[0]
        expected={'roots':r,'anchor':a,'arms':[(a+k)%24 for k in (5,18,8,12)]}
        if arithmetic(n)!=expected: raise RuntimeError('arithmetic discrepancy')
        checks+=1
    def claim(i,v,basis=None,kind='canonical-arithmetic'):
        return dict(id=i,kind=kind,basis=basis or {'representation':'canonical-counts','counts':[2,5,8]},value=v)
    good=arithmetic([2,5,8]); bad=dict(good,anchor=99)
    c={'question':'Test question?', 'claims':[claim('agree-error',bad),claim('disagree',good),claim('missing',good),claim('different-basis',good),claim('interpretation','meaning',{'representation':'prose'},'interpretive'),claim('valid',good)]}
    t={'question':c['question'],'claims':[claim('agree-error',bad),claim('disagree',bad),claim('different-basis',good,{'representation':'canonical-counts','counts':[3,5,8]}),claim('interpretation','meaning',{'representation':'prose'},'interpretive'),claim('valid',good)]}
    d={x['id']:x for x in compare(c,freeze(c),t,freeze(t))['claims']}
    expected={'agree-error':('AGREE','FAIL','FAIL'),'disagree':('DIFFER','PASS','FAIL'),'missing':('MISSING','PASS','MISSING'),'different-basis':('INCOMPARABLE','PASS','FAIL'),'interpretation':('AGREE','UNTESTED','UNTESTED'),'valid':('AGREE','PASS','PASS')}
    for i,(a,b,e) in expected.items():
        if (d[i]['agreement'],d[i]['core_check'],d[i]['tome_check'])!=(a,b,e): raise RuntimeError(i)
    for mode in ('question','tamper','duplicate'):
        v=copy.deepcopy(t); digest=freeze(v)
        if mode=='question': v['question']+='!';digest=freeze(v)
        elif mode=='tamper': v['claims'][0]['value']=good
        else: v['claims'].append(v['claims'][0]);digest=freeze(v)
        try: compare(c,freeze(c),v,digest)
        except ValueError: continue
        raise RuntimeError('accepted '+mode)
    print('DNP AUDIT PASS',checks,'arithmetic cases; 6 claim cases; 3 rejection controls')


if __name__=='__main__': selftest()
