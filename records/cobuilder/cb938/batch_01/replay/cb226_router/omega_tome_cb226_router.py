"""CB-226 bounded English command bridge for pinned resident TOME adaptor.
Not general natural-language interpretation or canonical navigation.
"""
import hashlib
import json
import re
from pathlib import Path

PIN='c218361cc8a76743ff3246f8ad95e6d2fa77fbffa5f560ff10e2c9620f5a3647'
RULES=(('STATE.STEP',r'step state \(([0-8]),\s*([0-8])\) modulo 9'),
       ('STATE.ADVANCE',r'advance state \(([0-8]),\s*([0-8])\) by (-?[0-9]{1,6}) steps modulo 9'),
       ('STATE.NORM2',r'compute squared norm of state \(([0-8]),\s*([0-8])\) modulo 9'),
       ('PENROSE.COUNTS',r'penrose population from \(([0-9]{1,4}),\s*([0-9]{1,4})\) after ([0-9]{1,3}) rounds'),
       ('APERTURE.FIBER',r'reconstruct states from (identity|mod3) channel observations (\[[0-9,\s\[\]-]*\])'))


def plan(question):
    if type(question) is not str or len(question)>4096:
        raise ValueError('question type or length')
    q=question.strip().lower()
    for op,pat in RULES:
        m=re.fullmatch(pat,q)
        if not m: continue
        if op=='APERTURE.FIBER':
            p=list(range(9)) if m[1]=='identity' else [i%3 for i in range(9)]
            try: obs=json.loads(m[2])
            except (ValueError,RecursionError): return None
            if type(obs) is not list or len(obs)>256 or any(type(o) is not list or len(o)!=2 or any(type(v) is not int or abs(v)>1000000 for v in o) for o in obs): return None
            if any(y not in p for t,y in obs): return None
            args=[p,obs]
        else:
            v=list(map(int,m.groups()))
            args=v if op=='PENROSE.COUNTS' else [v[:2],*v[2:]]
        return {'operation':op,'arguments':args}
    return None


def route(question,execute=False,source=None):
    result={'question':question,'profile':'bounded-english-v1','status':'UNRESOLVED','source_sha256':None}
    p=plan(question)
    if p is None: return result
    result.update(p)
    result['status']='PLANNED_NOT_RUN'
    if not execute: return result
    path=Path(source) if source is not None else Path(__file__).with_name('omega_tome_cb215_adaptor.py')
    try: raw=path.read_bytes()
    except OSError: return dict(result,status='SOURCE_UNAVAILABLE')
    if hashlib.sha256(raw).hexdigest()!=PIN: return dict(result,status='SOURCE_MISMATCH')
    env={};exec(compile(raw,'<pinned resident adaptor>','exec'),env)
    result['result']=env['dispatch'](p['operation'],*p['arguments'])
    result['source_sha256']=PIN
    result['status']='EXECUTED'
    if p['operation']=='APERTURE.FIBER':
        n=len(result['result'])
        result['reconstruction']='UNIQUE' if n==1 else 'AMBIGUOUS' if n else 'INCONSISTENT'
    return result


def selftest():
    import tempfile
    count=0
    def check(ok):
        nonlocal count
        if not ok: raise RuntimeError('control '+str(count+1))
        count+=1
    for a in range(9):
        for b in range(9):
            check(route(f'step state ({a},{b}) modulo 9',True)['result']==(b,(a+b)%9))
            check(route(f'compute squared norm of state ({a},{b}) modulo 9',True)['result']==(a*a+a*b-b*b)**2%9)
            check(route(f'advance state ({a},{b}) by -1 steps modulo 9',True)['result']==((b-a)%9,a))
            r=route(f'reconstruct states from identity channel observations [[0,{a}],[1,{b}]]',True)
            check(r['result']==[(a,b)] and r['reconstruction']=='UNIQUE')
    r=route('reconstruct states from mod3 channel observations [[0,1],[1,2]]',True)
    check(r['reconstruction']=='AMBIGUOUS' and len(r['result'])==9)
    check(route('reconstruct states from identity channel observations [[0,1],[0,2]]',True)['reconstruction']=='INCONSISTENT')
    check(route('penrose population from (2,3) after 2 rounds',True)['result']==(19,12))
    q='advance state (4,1) by 12 steps modulo 9'
    check(route(q,True)['result']==(5,8))
    check(route(q)['status']=='PLANNED_NOT_RUN' and 'result' not in route(q))
    for q2 in ('Does Penrose prove spacetime is a quasicrystal?', 'step state (1,2) modulo 7', 'step state (9,2) modulo 9', 'step state (1,2) modulo 9 and explain why', 'advance state (1,2) by steps modulo 9', 'reconstruct states from identity channel observations [[0,9]]', 'reconstruct states from mod3 channel observations [[1]]', 'penrose population from (1,0) after 1000 rounds'):
        check(route(q2,True)['status']=='UNRESOLVED')
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'missing.py'
        check(route(q,True,p)['status']=='SOURCE_UNAVAILABLE')
        p.write_text('raise RuntimeError("must not execute")')
        check(route(q,True,p)['status']=='SOURCE_MISMATCH')
    print(f'CB226 ROUTER PASS {count} controls; bounded English only')


if __name__=='__main__': selftest()
