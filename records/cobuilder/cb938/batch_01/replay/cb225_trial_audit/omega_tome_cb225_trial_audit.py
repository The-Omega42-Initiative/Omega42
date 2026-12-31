"""CB-225 proposed prospective comparative trial audit; no model execution.
Inputs are independently frozen design and externally scored records, not proof of review.
"""
import hashlib
import json
import re
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

ARMS = ('A', 'B', 'C')
STRATA = ('finite', 'precision', 'network', 'identifiability')


def need(ok, why):
    if not ok:
        raise ValueError(why)


def pin(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(',', ':'),
                                     ensure_ascii=True, allow_nan=False).encode()).hexdigest()


def hexpin(x):
    return isinstance(x, str) and re.fullmatch('[0-9a-f]{64}', x) is not None


def audit(design, expected_pin, rows):
    need(hexpin(expected_pin) and pin(design) == expected_pin, 'design pin')
    need(set(design) == {'models','items','attachments','settings'}, 'design schema')
    models, items = design['models'], design['items']
    need(type(models) is list and 2 <= len(models) <= 10, 'models')
    need(all(set(m)=={'id','family','profile'} and all(type(v) is str and v for v in m.values()) for m in models), 'model schema')
    ids = [m['id'] for m in models]
    need(len(set(ids)) == len(ids) and len({m['family'] for m in models}) >= 2, 'model diversity')
    need(all(m['profile'] in ('text','code') for m in models), 'profile')
    need(type(items) is list and len(items)==24, '24 items required')
    need(all(set(i)=={'id','stratum','prompt_pin','key_pin'} and type(i['id']) is str and i['id'] and hexpin(i['prompt_pin']) and hexpin(i['key_pin']) for i in items), 'item schema')
    ii = [i['id'] for i in items]
    need(len(set(ii))==24 and len({i['prompt_pin'] for i in items})==24, 'duplicate item')
    need(all(sum(i['stratum']==s for i in items)==6 for s in STRATA), 'strata')
    attachments=design['attachments']
    need(set(attachments)==set(ARMS) and attachments['A']==[] and len(attachments['B'])==1 and len(attachments['C'])>1 and attachments['C'][0]==attachments['B'][0], 'attachment arms')
    need(all(type(v) is list and len(v)==len(set(v)) and all(hexpin(h) for h in v) for v in attachments.values()), 'attachment pins')
    settings=design['settings']
    need(set(settings)=={'prompt_contract_pin','max_output_tokens','time_limit_seconds','tool_policy_pin'}, 'settings schema')
    need(hexpin(settings['prompt_contract_pin']) and hexpin(settings['tool_policy_pin']) and all(type(settings[k]) is int and settings[k]>0 for k in ('max_output_tokens','time_limit_seconds')), 'settings')
    expected=set(product(ids,ii,ARMS)); by={}; itemmap={i['id']:i for i in items}
    for r in rows:
        need(set(r)=={'model','item','arm','prompt_pin','attachment_pins','settings_pin','session','status','response_pin','score'}, 'row schema')
        k=(r['model'],r['item'],r['arm'])
        need(k in expected and k not in by, 'unexpected or duplicate row')
        need(r['prompt_pin']==itemmap[k[1]]['prompt_pin'] and r['attachment_pins']==attachments[k[2]] and r['settings_pin']==pin(settings), 'condition drift')
        need(type(r['session']) is str and r['session'], 'session id')
        need(r['status'] in ('complete','blocked','missing'), 'status')
        if r['status']=='complete':
            need(hexpin(r['response_pin']) and type(r['score']) is int and r['score'] in (0,1), 'complete record')
        else:
            need(r['response_pin'] is None and r['score'] is None, 'unrun score')
        by[k]=r
    need(len({r['session'] for r in rows})==len(rows), 'session reuse')
    if set(by)!=expected:
        return {'status':'INCOMPLETE','recorded':len(by),'expected':len(expected),'missing_rows':len(expected-set(by))}
    results={}
    for m in models:
        mid=m['id']; groups={}
        for stratum in ('all',)+STRATA:
            group=[i['id'] for i in items if stratum=='all' or i['stratum']==stratum]
            armstats={}; contrasts={}
            def value(item,arm): return by[mid,item,arm]['score'] or 0
            for a in ARMS:
                rr=[by[mid,i,a] for i in group]
                n=sum(r['status']=='complete' for r in rr); hits=sum(value(i,a) for i in group)
                armstats[a]={'correct':hits,'total':len(group),'complete':n,'accuracy':str(Fraction(hits,len(group))),'completed_accuracy':str(Fraction(hits,n)) if n else None}
            for low,high in (('A','B'),('B','C')):
                d=[value(i,high)-value(i,low) for i in group]
                contrasts[high+'-'+low]={'win':d.count(1),'loss':d.count(-1),'tie':d.count(0),'difference':str(Fraction(sum(d),len(group)))}
            groups[stratum]={'arms':armstats,'contrasts':contrasts}
        results[mid]={'profile':m['profile'],'groups':groups}
    return {'status':'RECORDED','models':results}


def selftest():
    d={'models':[{'id':x,'family':x,'profile':'code'} for x in ('synthetic-1','synthetic-2')],
       'items':[dict(id=f'{s}-{i}',stratum=s,prompt_pin=pin([s,i,'prompt']),key_pin=pin([s,i,'key'])) for s in STRATA for i in range(6)],
       'attachments':{'A':[],'B':[pin('tome')],'C':[pin('tome'),pin('ard')]},
       'settings':dict(prompt_contract_pin=pin('contract'),max_output_tokens=2000,time_limit_seconds=300,tool_policy_pin=pin('tools'))}
    rows=[]
    for m,i,a in product(d['models'],d['items'],ARMS):
        k=[m['id'],i['id'],a]; score=int(a!='A'); status='complete'
        if i['id']=='finite-0' and a=='C': status='blocked'; score=None
        rows.append(dict(model=k[0],item=k[1],arm=a,prompt_pin=i['prompt_pin'],attachment_pins=d['attachments'][a],settings_pin=pin(d['settings']),session=pin(k),status=status,response_pin=pin(k+['response']) if status=='complete' else None,score=score))
    count=0
    def check(ok):
        nonlocal count
        need(ok,'control'); count+=1
    def reject(f):
        nonlocal count
        try: f()
        except ValueError: count+=1
        else: raise RuntimeError('invalid accepted')
    p=pin(d); r=audit(d,p,rows); g=r['models']['synthetic-1']['groups']['all']
    check(r['status']=='RECORDED' and len(rows)==144)
    check(g['arms']['C']==dict(correct=23,total=24,complete=23,accuracy='23/24',completed_accuracy='1'))
    check(g['contrasts']['B-A']==dict(win=24,loss=0,tie=0,difference='1'))
    check(g['contrasts']['C-B']==dict(win=0,loss=1,tie=23,difference='-1/24'))
    check(audit(d,p,list(reversed(rows)))==r)
    check(audit(d,p,rows[:-1])==dict(status='INCOMPLETE',recorded=143,expected=144,missing_rows=1))
    check(audit(d,p,[])['status']=='INCOMPLETE')
    reject(lambda:audit(d,p,rows+[rows[0]]))
    reject(lambda:audit(d,'0'*64,rows))
    for change in (dict(prompt_pin='0'*64),dict(attachment_pins=[pin('wrong')]),dict(settings_pin='0'*64),dict(score=True),dict(status='blocked'),dict(session=rows[1]['session']),dict(model='unknown')):
        reject(lambda:audit(d,p,[dict(rows[0],**change)]+rows[1:]))
    print(f'CB225 TRIAL AUDIT PASS {count} controls; 144 synthetic records; no model trials')


if __name__=='__main__':
    if sys.argv[1:]==['--selftest']: selftest()
    elif len(sys.argv)==4:
        print(json.dumps(audit(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2],json.loads(Path(sys.argv[3]).read_text())),indent=2))
    else: raise SystemExit('usage: --selftest or DESIGN.json EXPECTED_PIN ROWS.json')
