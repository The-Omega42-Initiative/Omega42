"""Controlled English and exact two-reading Fibonacci claims. Research only.
Use only the adjacent engine. No free-form language inference."""
import os, sys, re, math, json
from pathlib import Path
from dataclasses import dataclass, asdict
from collections import Counter
root=Path(__file__).resolve().parent
engine=root/'engine/pentome' if (root/'engine').is_dir() else root.parent/'pentome'
sys.path[:0]=[str(engine),str(engine/'instruments')]
import receipt, omegacompletion_ext as X

@dataclass(frozen=True)
class Question:
    m:int
    a:int
    reading:int
    time:int
    target:int
    def __post_init__(self):
        if any(type(v)!=int for v in asdict(self).values()) or self.m not in (3,9,27,81) or self.target not in (3,9,27,81) or self.target>self.m or not 0<=self.a<self.m or not 0<=self.reading<self.m or not 1<=self.time<=96:
            raise ValueError('outside the bounded model')
    def prefix(self):
        return f'Under the Fibonacci rule modulo {self.m}, the first number is {self.a} at step 0 and {self.reading} at step {self.time}. '
    def ask(self):
        return self.prefix()+f'What was the starting pair modulo {self.target}?'

prefix=r'Under the Fibonacci rule modulo ([0-9]{1,2}), the first number is ([0-9]{1,2}) at step 0 and ([0-9]{1,2}) at step ([0-9]{1,2})\. '
def parse(text):
    r=re.fullmatch(prefix+r'What was the starting pair modulo ([0-9]{1,2})\?',text)
    if not r:
        alt=re.fullmatch(r'We are using the Fibonacci rule modulo ([0-9]{1,2})\. At step ([0-9]{1,2}) I read ([0-9]{1,2}) in the first position\. At the start I read ([0-9]{1,2}) there\. Which starting pairs are possible modulo ([0-9]{1,2})\?',text)
        if not alt: raise ValueError('clarify rule, times, readings and target')
        m,t,x,a,u=map(int,alt.groups())
        return Question(m,a,x,t,u)
    return Question(*map(int,r.groups()))

def solve(q):
    k=(3,9,27,81).index(q.m)+1
    j=(3,9,27,81).index(q.target)+1
    plan=X.fibonacci_pair(0,q.time,k,j)
    f=X.fibonacci_value(q.time)%q.m
    rhs=(q.reading-X.fibonacci_value(q.time-1)*q.a)%q.m
    g=math.gcd(f,q.m)
    assert plan['survivors']==g
    bs=[b for b in range(q.m) if f*b%q.m==rhs]
    if not bs:return ('inconsistent',0,()),(f,rhs,g),bs
    values=tuple(sorted({(q.a%q.target,b%q.target) for b in bs}))
    assert len(bs)==g and (len(values)==1)==plan['determines_mod_3^j']
    return ('fixed' if len(values)==1 else 'open',g,values),(f,rhs,g),bs

def render(q,c):
    status,num,pairs=c
    stem=q.prefix()+f'For the starting pair modulo {q.target}, '
    if status=='inconsistent':return stem+'no starting state fits the readings.'
    verb='the only answer is' if status=='fixed' else 'the possible answers are exactly'
    return stem+('1 full state fits. ' if num==1 else f'{num} full states fit. ')+verb.capitalize()+' '+' or '.join(f'({a}, {b})' for a,b in pairs)+'.'

def reverse(s):
    r=re.fullmatch(prefix+r'For the starting pair modulo ([0-9]{1,2}), (.+)',s)
    if not r:raise ValueError('unrecognized scope')
    q=Question(*map(int,r.groups()[:5]))
    tail=r[6]
    if tail=='no starting state fits the readings.':return q,('inconsistent',0,())
    r=re.fullmatch(r'([0-9]{1,2}) full (?:state fits|states fit)\. (The only answer is|The possible answers are exactly) (.+)\.',tail)
    if not r:raise ValueError('unrecognized assertion')
    pairs=[]
    for item in r[3].split(' or '):
        z=re.fullmatch(r'\(([0-9]{1,2}), ([0-9]{1,2})\)',item)
        if not z:raise ValueError('invalid pair')
        pairs.append(tuple(map(int,z.groups())))
    return q,('fixed' if r[2]=='The only answer is' else 'open',int(r[1]),tuple(sorted(pairs)))

def verify(question,answer):
    try:
        q=parse(question)
        back,c=reverse(answer)
        return q==back and c==solve(q)[0]
    except ValueError:return False

def respond(req):
    try:q=parse(req['question'])
    except ValueError:return {'status':'UNRESOLVED','content':None,'action':'Ask for explicit rule, times, readings and target. Do not infer an external claim.'}
    claim,(f,rhs,g),bs=solve(q)
    text=render(q,claim)
    if not verify(req['question'],text):raise RuntimeError('failed reconstruction')
    return dict(frame='T(a,b)=(b,a+b) mod m; exact first-coordinate readings',inputs=asdict(q),equation=dict(coefficient=f,residual=rhs,gcd=g),second_coordinates=bs,answer=text,status=claim[0])

def census():
    counts=Counter()
    for m in (3,9,27):
        for t in range(1,13):
            evidence={}
            for a in range(m):
                for b in range(m):
                    x,y=a,b
                    for _ in range(t):x,y=y,(x+y)%m
                    evidence.setdefault((a,x),[]).append(b)
            for (a,x) in ((a,x) for a in range(m) for x in range(m)):
                candidates=evidence.get((a,x),[])
                for target in (u for u in (3,9,27) if u<=m):
                    q=Question(m,a,x,t,target)
                    c,_,bs=solve(q)
                    assert bs==candidates and c[2]==tuple(sorted({(a%target,b%target) for b in candidates}))
                    assert parse(q.ask())==q and reverse(render(q,c))==(q,c)
                    alt=f'We are using the Fibonacci rule modulo {m}. At step {t} I read {x} in the first position. At the start I read {a} there. Which starting pairs are possible modulo {target}?'
                    assert parse(alt)==q and verify(alt,render(q,c))
                    counts[c[0]]+=1
    print('Independent iteration, two question forms and answer round trip',dict(counts),sum(counts.values()))
    q=Question(9,2,1,4,3)
    req=dict(question=q.ask())
    out=respond(req)
    print(json.dumps(out))
    rec=receipt.outer_receipt(req,out)
    assert receipt.check(req,out,rec,rerun=respond)['verdict']=='MATCH'
    text=out['answer']
    changes=[('modulo 9','modulo 27'),('modulo 3','modulo 9'),('step 4','step 5'),('3 full','1 full'),('only answer is','possible answers are exactly'),('(2, 2)','(2, 5)'),('is 2 at','is 5 at')]
    altered=[text.replace(a,b) for a,b in changes]+[text+' This proves a law of nature.']
    for bad in altered:
        assert not verify(q.ask(),bad)
        assert receipt.check(req,dict(out,answer=bad),rec,rerun=respond)['verdict']=='MISMATCH'
    other=Question(9,2,1,4,9)
    c=solve(other)[0]
    assert not verify(other.ask(),render(other,(c[0],c[1],c[2][:-1])))
    print('Mutations rejected 8/8 plus missing alternative. Receipt replay MATCH.')
    for q in (other,Question(9,2,2,4,3)):
        print(respond({'question':q.ask()})['answer'])
    for s in ('Is the answer two?',req['question'].replace('is','might be'),'Does this establish a physical law?',req['question'].replace('modulo 3','modulo 6')):
        assert respond(dict(question=s))['content'] is None
    print('Unsupported or incomplete inputs withheld 4/4')
if __name__=='__main__':
    if len(sys.argv)==1:census()
    else:
        request=dict(question=sys.argv[1])
        response=respond(request)
        print(json.dumps(dict(request=request,response=response,receipt=receipt.outer_receipt(request,response)),indent=2))
