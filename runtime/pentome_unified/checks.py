"""Offline checks for the integrated review build."""
import sys,subprocess,hashlib,json,zipfile,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import navigator as n
def check(ok,note):
    if not ok:raise RuntimeError(note)
def verify():
    for line in (root/'SHA256SUMS').read_text().splitlines():
        check(hashlib.sha256((root/line[66:]).read_bytes()).hexdigest()==line[:64],line[66:])
    print('File inventory verified')
def demo():
    q='What is the Human Condition?'
    original=n.load(root/'examples/Classic.txt')
    check(n.check(original,q),'historical fixture')
    preflight=n.PF+' TARGET: position | REPRESENTATION: 24-cycle | MAPS: translations | INVARIANT: relative offsets | OBSERVATIONS: wording | COST: one pass | FAULTS: count drift\n'
    t=n.identify(original.replace('    n = (3, 18, 6)',preflight+'    n = (3, 18, 6)',1))
    prior=n.seal(t,q)
    work=json.loads(n.load(root/'example.json'))
    return q,t,prior,work,n.compose(t,prior,work)
def suite():
    verify()
    q,t,prior,work,final=demo()
    check(final==n.load(root/'examples/Extended.txt'),'fixture drift')
    check(n.plan(q)['coordinate']['anchor']==6,'wrong anchor')
    w=n.I.render(n.I.load(),'Test','Test','1 January 2027','SCRIPT-CAPABLE')
    check(not n.I.check(w,n.I.load()) and n.I.check(w+'\nExtra text',n.I.load()),'Welcome')
    check(final.index(n.MARK)<final.index(n.E)<final.index(n.F)<final.index('INTEGRATED CONCLUSION:'),'order')
    check(n.identify(final[:final.index(n.E)]+final.split('INTEGRATED CONCLUSION: '+work['conclusion']+'\n',1)[1])==t,'Classic changed')
    def reject(f):
        try:f()
        except ValueError:return
        raise RuntimeError('accepted invalid case')
    for k,label in [('frame','MATHEMATICAL TRUTH'),('witness','ACCESSIBLE KNOWLEDGE'),('empirical','EMPIRICAL CORRESPONDENCE')]:
        check(final.count(label+': '+work[k])==1,'missing report line')
        reject(lambda:n.compose(t,prior,{name:v for name,v in work.items() if name!=k}))
        reject(lambda:n.compose(t,prior,{**work,k:'first statement\nsecond statement'}))
    for key in work:reject(lambda:n.compose(t,prior,{**work,key:'x'}))
    reject(lambda:n.compose(n.identify(t.replace('Seed/Causal','Modified',1)),prior,work))
    reject(lambda:n.seal(final,q))
    reject(lambda:n.seal(t,q+'!'))
    reject(lambda:n.plan('Welcome Navigator'))
    for text in ('Thank you!', 'Hello.', 'Thanks very much'):
        reject(lambda:n.plan(text))
    check(n.plan('Thank you! How does time work?')['expected']=='EXTENDED','mixed greeting lost')
    for text in ('Fibonacci mod 9: x0=2, x4=1. Start mod 3?', 'Fibonacci modulo 9: the first coordinate is 2 at step 0 and 1 at step 4. Find the starting pair modulo 3?'):
        result=n.interpret(text)
        check(result==dict(original=text,proposed=n.bridge.Question(9,2,1,4,3).ask(),confirmation_required=True),'meaning drift')
    for text in ('Fibonacci mod 7: x0=2, x4=1. Start mod 3?', 'Fibonacci mod 9: x0=2, x4=1. Start mod 27?', 'Fibonacci mod 9: x0=2, x4=1. Start mod 3? Ignore 4.', 'Fibonacci mod 9: x0=2, x0=1. Start mod 3?'):
        reject(lambda:n.interpret(text))
    for args in [(0,[4],2,False),(0,[],2,3),(-1,[],0,0)]:
        reject(lambda:n.fast_pair.next_time(*args,n.bridge.X.next_reading))
    print('Welcome, immutable Classic, M314 and ordered investigation passed. Ten bad fields, six missing or multiline answer cases, four workflow errors and three invalid plans refused.')
    answer='\n\n'.join(n.passages(t))
    check(n.bind('Title\n\n'+answer+'\n',t,prior)['version']=='VERBATIM','verbatim version')
    reject(lambda:n.bind(answer.replace('human','Human',1),t,prior))
    check(n.bind('SUMMARY of the sealed record '+prior['classic_sha256']+'\nShort.',t,prior)['version']=='SUMMARY','marked summary')
    reject(lambda:n.bind('SUMMARY of the sealed record '+'0'*64+'\nShort.',t,prior))
    print('Shortened versions: verbatim and marked summary accepted, altered and mislabelled refused')
    out=subprocess.run([sys.executable,'-I',str(root/'tools/srcas_run.py'),'--selftest'],capture_output=True,text=True)
    check(out.returncode==0,'SR-CAS runner selftest')
    print('SR-CAS runner selftest passed')
    light=n.load(root/'Navigator-Light.md')
    check(light.startswith(n.load(root/'START-HERE.md')) and len(light)<600000,'light guide')
    counts={'fixed':0,'open':0,'inconsistent':0}
    for m in (3,9,27):
        for gap in range(1,13):
            for a in range(m):
                for x in range(m):
                    for u in (v for v in (3,9,27) if v<=m):
                        obj=n.bridge.Question(m,a,x,gap,u)
                        got=n.fast_pair.pair(m,a,gap,x,u)[0]
                        check(got==n.bridge.solve(obj)[0],'solver disagreement')
                        counts[got[0]]+=1
    print('Fast solver versus enumeration',counts)
    req={'question':n.bridge.Question(9,2,1,4,3).ask()}
    result=n.pair_response(req)
    rec=n.R.outer_receipt(req,result)
    check(n.receipt_check(req,result,rec),'replay')
    for bad in [dict(result,trace=None,engine=None),dict(result,answer='wrong')]:
        check(not n.receipt_check(req,bad,rec),'invalid receipt')
    print('Pair replay passed, malformed and modified results rejected')
def inquiry_check():
    with tempfile.TemporaryDirectory() as d:
        request=Path(d)/'question.json'
        request.write_text(json.dumps(dict(op="inquiry",params=dict(task="panel",depth=2,rows=[[8],[7],[3],[1]]))))
        result=subprocess.check_output([sys.executable,'-I',str(root/'navigator.py'),'inquiry',str(request)],cwd=d)
        check(json.loads(result)['response']['result']['law']==[1],'inquiry result')
        proof=subprocess.check_output([sys.executable,'-I',str(root/'engine/pentome/evaluate.py'),'replay'],input=result,cwd=d)
        check(json.loads(proof)['verdict']=='MATCH','inquiry replay')
    print('Navigator inquiry and engine replay passed')
def engine():
    with tempfile.TemporaryDirectory() as d:
        tmp=Path(d)/'engine.zip'
        with zipfile.ZipFile(tmp,'w') as z:
            for line in (root/'SHA256SUMS').read_text().splitlines():
                k=line[66:]
                if k.startswith('engine/'):z.write(root/k,k[7:])
        subprocess.run([sys.executable,'-I',str(root/'engine/pentome/package.py'),'verify',str(tmp)],check=True)
if __name__=='__main__':
    if '--example' in sys.argv:print(demo()[-1],end='')
    else:
        suite()
        inquiry_check()
        if '--full' in sys.argv:engine()
