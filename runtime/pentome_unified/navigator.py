"""Offline Navigator review companion. The host supplies the Classic reading and investigation."""
from pathlib import Path
import sys,json,hashlib,re
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT/k) for k in ('.','tools','scripts','engine/pentome','engine/pentome/instruments')]

import conformance as C, intro_output as I, output_id as O
import receipt as R, bridge, fast_pair
E='======= PENTOME ENRICHMENT (L-565) ======='
Z='======= END PENTOME ENRICHMENT ======='
F='======= ΩREFLEX CHECK (L-565) ======='
G='======= END ΩREFLEX CHECK ======='
MARK="======= END NAVIGATOR'S REASONING ======="
PF='GEOMETRY PREFLIGHT (L-566):'
def need(ok,msg):
    if not ok:raise ValueError(msg)
def load(f):return Path(f).read_text(encoding='utf-8')
def identify(t):
    need(len(re.findall(r'^OUTPUT ID:',t,re.M))==1,'need one OUTPUT ID')
    return re.sub(r'^OUTPUT ID: [0-9a-f]{64}', 'OUTPUT ID: '+O.output_id(t),t,flags=re.M)
def check(t,q):
    domain,rows,_,script=C.check_one(t)
    need(domain==q and t.splitlines()[0]=='QUESTION VERBATIM: '+q,'question changed')
    need(script and len(rows)==4 and all(row[1] for row in rows),'M314 or output ID failed: '+str([r[0] for r in rows if not r[1]]))
    return [r[0] for r in rows]
CLASSIC=re.compile(r'^\s*classic navigation\s*[:\-\u2013\u2014]\s*',re.I)
def route(text):
    """Split an explicit form instruction from the question: an instruction to change the form is not part of the verbatim
    question (Core L-565). Returns (form, question)."""
    m=CLASSIC.match(text)
    return ('CLASSIC',text[m.end():]) if m else ('EXTENDED',text)
def plan(q):
    need(type(q)==str and q.strip(),'empty question')
    need(re.sub(r'[\s.!?,;:]+$','',q.strip()).casefold()!='welcome navigator','use the Welcome command for activation')
    need(not re.fullmatch(r'(?:thanks(?: very much)?|thank you(?: very much)?|hello|hi|good (?:morning|afternoon|evening))[.!?, ]*',q.strip(),re.I),'ordinary greeting or thanks, reply conversationally')
    form,question=route(q)
    need(question.strip(),'no question after the form instruction')
    nxt='Host writes Classic with geometry preflight, then seals. Report frame, witness and empirical correspondence separately.' if form=='EXTENDED' else 'Host writes Classic Navigation alone; check it with the classic command.'
    return dict(question=question,expected=form,coordinate=C.expected(question),next=nxt,
                conversation='The host decides whether a message is substantive; plan assumes it is. A greeting or an ordinary exchange stays conversational (Core L-549).')
def seal(t,q):
    need(plan(q)['expected']=='EXTENDED' and plan(q)['question']==q,'Classic Navigation was requested, or the question carries a form instruction: nothing to seal for enrichment')
    need(not any(k in t for k in [E,Z,F,G]),'Classic already enriched')
    need(t.count(PF)==1 and t.count(MARK)==1 and t.count('======= END FIRST-DRAFT SEAL =======')==1,'missing or repeated Classic boundaries')
    need(t.index(PF)<t.index('======= END FIRST-DRAFT SEAL =======')<t.index(MARK),'Classic out of order')
    fields=next(l for l in t.splitlines() if l.startswith(PF))
    for key in ('TARGET','REPRESENTATION','MAPS','INVARIANT','OBSERVATIONS','COST','FAULTS'):
        need(re.search(r'\b'+key+r':\s*[^\s|]',fields),'missing preflight field '+key)
    checks=check(t,q)
    return {'question':q,'route':'EXTENDED','classic_sha256':hashlib.sha256(t.encode()).hexdigest(),'checks':checks}
def passages(t):
    """THE ANSWER with its Takeaway, as the sealed Classic prints them."""
    i=t.index('┌─ THE ANSWER ─┐'); k=re.search(r'(?m)^\*{0,2}Takeaway:.*$',t[i:])
    need(k,'no Takeaway in the Classic record')
    body=t[i:i+k.start()].split('\n',1)[1].strip()
    return [p.strip() for p in re.split(r'\n\s*\n',body) if p.strip()]+[k.group(0).strip()]
def bind(version,classic,prior):
    """A shortened version is VERBATIM (every paragraph of THE ANSWER and the Takeaway, in order) or a marked SUMMARY."""
    need(seal(classic,prior['question'])==prior,'retained Classic receipt differs')
    at=0
    for p in passages(classic):
        at=version.find(p,at)
        if at<0:break
        at+=len(p)
    else:return {'version':'VERBATIM','classic_sha256':prior['classic_sha256']}
    need(re.search(r'(?m)^.*SUMMARY of the sealed record:? '+prior['classic_sha256']+r'\b',version),'the version changes THE ANSWER or the Takeaway and is not marked as a SUMMARY of the sealed record with its SHA-256')
    return {'version':'SUMMARY','classic_sha256':prior['classic_sha256']}
def interpret(text):
    """Offer a controlled question for confirmation, without editing the user's words."""
    need(type(text)==str and len(text)<=400,'supply a short pair question')
    try:
        q=bridge.parse(text)
    except ValueError:
        line=' '.join(text.split())
        n=r'([0-9]{1,2})'
        p=r'Fibonacci mod(?:ulo)? '+n+r'[:,] (?:the )?first (?:number|coordinate) (?:is |was )?'+n+r' (?:at (?:step )?0|initially)(?:,? (?:and|then)) '+n+r' at (?:step|tick) '+n+r'[.,] (?:find|recover|what is) (?:the )?(?:starting|initial) pair mod(?:ulo)? '+n+r'[?.]?'
        short=r'Fibonacci mod(?:ulo)? '+n+r'[:,] x0 *= *'+n+r', x'+n+r' *= *'+n+r'[.,] (?:start|pair) mod(?:ulo)? '+n+r'[?.]?'
        match=re.fullmatch(p,line,re.I)
        if match:
            q=bridge.Question(*map(int,match.groups()))
        else:
            match=re.fullmatch(short,line,re.I)
            need(match,'clarify the rule, first coordinate, step zero, later step and target modulus')
            m,a,t,x,target=map(int,match.groups())
            q=bridge.Question(m,a,x,t,target)
    return dict(original=text,proposed=q.ask(),confirmation_required=True)
def pair_response(req):
    q=bridge.parse(req['question'])
    c,proof=fast_pair.pair(q.m,q.a,q.time,q.reading,q.target)
    answer=bridge.render(q,c)
    need(bridge.reverse(answer)==(q,c),'reverse translation failed')
    return dict(answer=answer,evidence=proof,state=c[0])
def receipt_check(req,out,rec):
    try:return R.check(req,out,rec,rerun=pair_response)['verdict']=='MATCH'
    except (AttributeError,KeyError,TypeError,ValueError):return False
def compose(t,prior,work):
    q=prior['question']
    need(seal(t,q)==prior,'retained Classic receipt differs')
    if work.get('status')=='PAIR':
        work=dict(work)
        out=pair_response({'question':q})
        work.setdefault('investigation',out['answer'])
        work.setdefault('trace','T(a,b)=(b,a+b) modulo m. Exact first-coordinate pair solver. '+json.dumps(out['evidence'],sort_keys=True))
    keys=['investigation','frame','witness','empirical','comparison','difference','discovery','trace','conclusion']
    for name in keys:
        v=work.get(name)
        need(type(v)==str and v==v.strip() and len(v)>10 and len(v.splitlines())==1 and '=======' not in v and not v.startswith(('OUTPUT ID:', 'CAS-YY')),'missing or malformed '+name)
    need(work.get('status') in ['DERIVED','NO JUSTIFIED MAPPING','PAIR'],'unsupported investigation status')
    case=work['status']
    if case=='PAIR':
        out=pair_response({'question':q})
        need(work['investigation']==out['answer'],'wrong mathematical result')
        need(bridge.verify(q,out['answer']),'independent pair check failed')
    if case=='NO JUSTIFIED MAPPING':
        need(work['trace'].startswith('NULL '),'declare NULL and give reason')
    lines=[E,'INVESTIGATION: '+case+' | '+work['investigation'],'MATHEMATICAL TRUTH: '+work['frame'],'ACCESSIBLE KNOWLEDGE: '+work['witness'],'EMPIRICAL CORRESPONDENCE: '+work['empirical'],'COMPARISON: '+work['comparison'],'CONTRADICTIONS OR LIMITS: '+work['difference'],'DISCOVERY: '+work['discovery'],'MATHEMATICAL TRACE: '+work['trace'],Z,F,'FORM: NAVIGATION | A1 anchor: PASS | A2 arms: PASS | A3 format: PASS | A4 layer 1: PASS',G,'INTEGRATED CONCLUSION: '+work['conclusion']]
    # This draft is returned only if its final M314 check also succeeds.
    final=identify(t.replace(MARK,MARK+'\n'+'\n'.join(lines),1))
    need(all(final.count(x)==1 for x in (E,Z,F,G)),'duplicate boundary')
    check(final,q)
    original=final[:final.index(E)]+final.split('INTEGRATED CONCLUSION: '+work['conclusion']+'\n',1)[1]
    need(identify(original)==t,'seal reconstruction failed')
    return final
def main(a):
    op,*args=a
    if op=='welcome':
        name,org,date=args
        w=I.render(I.load(),name,org,date,'SCRIPT-CAPABLE')
        need(not I.check(w,I.load()),'Welcome check failed')
        print(w);return
    if op=='plan':result=plan(*args)
    elif op=='classic':
        q,file=args
        t=load(file)
        need(E not in t and F not in t,'expected Classic only')
        result={'route':'explicit Classic only','checks':check(t,q)}
    elif op=='interpret':
        text,=args
        result=interpret(text)
    elif op=='inquiry':
        import evaluate
        file,=args
        req=json.loads(load(file))
        need(type(req) is dict and req.get('op')=='inquiry','inquiry request required')
        need(evaluate.pins_ok(),'engine integrity failure')
        out=evaluate.dispatch(req)
        result={'request':req,'response':out,'receipt':R.outer_receipt(req,out)}
    elif op=='pair':
        req={'question':args[0]}
        out=pair_response(req)
        rec=R.outer_receipt(req,out)
        need(receipt_check(req,out,rec),'receipt mismatch')
        result={'request':req,'result':out,'receipt':rec,'scope':'pair investigation only'}
    elif op=='seal':
        q,file=args
        result=seal(load(file),q)
    elif op=='bind':
        version,classic,prior=args
        result=bind(load(version),load(classic),json.loads(load(prior)))
    elif op=='finish':
        classic,prior,work=args
        print(compose(load(classic),json.loads(load(prior)),json.loads(load(work))),end='');return
    else:raise ValueError('read START-HERE.md for commands')
    print(json.dumps(result,indent=2,ensure_ascii=False))
if __name__=='__main__':
    try:main(sys.argv[1:])
    except (ValueError,TypeError,IndexError,KeyError,OSError,AttributeError) as exc:
        print('INCOMPLETE',str(exc),file=sys.stderr);sys.exit(1)
