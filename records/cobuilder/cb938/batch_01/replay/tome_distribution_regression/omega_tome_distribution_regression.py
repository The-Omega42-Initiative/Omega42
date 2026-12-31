"""CB-215 distribution regression; stdlib, pinned git objects, trusted candidate code only.
Full: python3 -I records/instruments/preservation/omega_tome_distribution_regression.py f6be2cc9
Partial: --adaptor path (only executable checks; not distribution qualification).
"""
import hashlib
import itertools
import subprocess
import sys
from pathlib import Path

A = 'site/assets/'
T, TS, CS, R = [A+x for x in ('omega42-tome-navigator.md','Omega42-TOME-Navigator-Set.md','Omega42-Core-Navigator-Set.md','Omega42-Resident-Edition.md')]
S, P, C, K = A+'omega42-tome-first-light.md','ai/Omega42_Navigator_Pack.md','ai/Omega42_Core_V335_Rev451.md','ai/Omega42_Companion_Compact.md'
PY = ('scripts/canonical_reference.py','tools/quasicrystal2d.py','tools/congruence.py')
MARK = '## Original source (verbatim)\n'
MS, ME = '## Source manifest\n','## Reading order\n'
PARTS = [('Core Part 1.1 to 1.8 (core arithmetic)','# PART 1:','### 1.8.6'),('Core Part 1.9 to 1.13 (the frozen counting rules)','### 1.9 ','### 1.14 '),('Core Part 2 (navigation mechanism, complete)','# PART 2:','# PART 3:'),('Core Part 3.1 (core instruments)','### 3.1 ','### 3.2 '),('Core Part 3.7 (instrument selection)','### 3.7 ','### 3.8 '),('Core Part 3.43 (the M317 adaptor rules)','### 3.43 ','### 3.44 '),('Core Part 7 (the 1/7 Aperture)','# PART 7:','# PART 8:'),('Core Part 8 (navigator output format, complete)','# PART 8:','# PART 9'),('Core Part 10 (abbreviations)','# PART 10:','## PART 10.5')]

def need(ok, msg):
    if not ok: raise ValueError(msg)

def blob(s):
    b=s.encode('utf-8'); return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()

def digest(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()

def split(s, marker):
    need(s.count(marker)==1, 'marker: '+marker)
    return s.split(marker,1)

def audit(read):
    tome, core, pack, compact, seed = map(read,(T,C,P,K,S))
    pre, rest = split(tome,MS); manifest, body = split(rest,ME)
    expected=''.join(p+' | Git blob '+blob(read(p))+'\n' for p in (S,P,K,C,*PY))
    need(manifest==expected,'manifest')
    seed_head='# Ω42 TOME First Light'
    i=body.index(seed_head); j=core.index('# PART 3: INSTRUMENTS'); k=core.index('# PART 4:',j)
    expected_body=body[:i]+seed.rstrip('\n')+'\n\n---\n'+pack.rstrip('\n')+'\n\n---\n'+core[j:k].rstrip('\n')+'\n\n\n---\n'+compact.rstrip('\n')+'\n'
    for p in PY: expected_body+='\n---\n## Embedded source: '+p+'\n````python\n'+read(p).rstrip('\n')+'\n\n````\n'
    need(body==expected_body,'generated TOME body')
    w1,b1=split(read(TS),MARK); w2,b2=split(read(CS),MARK)
    need(w1==w2 and b1==tome and b2==core,'wrapper or payload')
    resident=read(R); boundary='---\n<!-- Core Part 1.1 to 1.8'
    layer=resident[:resident.index(boundary)]
    need('(SHA-256 '+digest(core)+'); nothing in the extracted' in layer,'Resident Core hash')
    need('`scripts/canonical_reference.py` (SHA-256 '+digest(read(PY[0]))+')' in layer,'Resident script hash')
    lines=core.split('\n'); out=[layer.rstrip('\n')+'\n']
    for title,a,b in PARTS:
        i=next(i for i,x in enumerate(lines) if x.startswith(a)); j=next(j for j in range(i+1,len(lines)) if lines[j].startswith(b))
        out += ['---','<!-- '+title+' -->','\n'.join(lines[i:j]).rstrip('\n'),'']
    out += ['---','## The reference script (scripts/canonical_reference.py, verbatim)','Run with: python3 canonical_reference.py --navigate "your exact question"','','```python',read(PY[0]).rstrip('\n'),'```','']
    need('\n'.join(out)==resident,'Resident body')
    return tome

def extract(tome):
    tail=tome.split('## Instrument directory and executable adaptor',1)[1]
    return tail.split('```python\n',1)[1].split('\n```',1)[0]+'\n'

def exercise(code):
    env={}; exec(compile(code,'<trusted pinned adaptor>','exec'),env)
    need(env['selftest']()=='PASS','adaptor selftest'); f=env['fiber']; d=env['dispatch']; states=list(itertools.product(range(9),repeat=2))
    count=0
    def phase(x,t):
        a,b=x
        for _ in range(abs(t)):
            a,b=(b,(a+b)%9) if t>=0 else ((b-a)%9,a)
        return a
    for p in (list(range(9)),[x%3 for x in range(9)],[min(x,(-x)%9) for x in range(9)]):
        for s in states:
            obs=[(t,p[phase(s,t)]) for t in (-2,0,1,5)]
            expected=[x for x in states if all(p[phase(x,t)]==y for t,y in obs)]
            for form in (list,tuple,iter):
                need(f(p,form(obs))==expected,'fiber oracle'); count+=1
    need(f(list(range(9)),iter([]))==states,'empty fiber')
    need(f(list(range(9)),iter([(0,0),(0,1)]))==[],'contradiction')
    need(f(list(range(9)),itertools.repeat((0,2),256))==[(2,b) for b in range(9)],'limit boundary')
    bad=[None,[(0,True)],[(0,)],[(False,2)],itertools.repeat((0,2)),[(0,2)]*257]
    for obs in bad:
        try: f(list(range(9)),obs)
        except ValueError: pass
        else: raise ValueError('invalid observations accepted')
    try: d('UNKNOWN')
    except ValueError: pass
    else: raise ValueError('unknown accepted')
    print('ADAPTOR PASS',count,'oracle comparisons; 3 boundary controls; 7 rejection controls; built-in selftest; SHA256',digest(code))

def full(rev):
    paths=(T,TS,CS,R,S,P,C,K,*PY)
    data={p:subprocess.check_output(['git','show',rev+':'+p],cwd=Path(__file__).resolve().parents[3]).decode('utf-8') for p in paths}
    tome=audit(data.__getitem__)
    for p,old,new in [(T,' | Git blob ',' | Git blob f'),(T,'# Ω42 Navigator Pack','# Ω42 Navigator Pack altered'),(TS,MARK,MARK+'changed\n'),(CS,MARK,MARK+'changed\n'),(R,'<!-- Core Part 2','<!-- corrupt Part 2'),(S,'Seed v0.8','Seed v0.9'),(TS,'## Approved welcome','## Mutated welcome')]:
        bad=dict(data); need(old in bad[p],'mutation fixture'); bad[p]=bad[p].replace(old,new,1)
        try: audit(bad.__getitem__)
        except (ValueError,StopIteration): pass
        else: raise ValueError('mutation accepted: '+p)
    print('DISTRIBUTION PASS: 7 manifest entries; 4 downloads; 7 mutation controls')
    exercise(extract(tome))

if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--adaptor': exercise(Path(sys.argv[2]).read_bytes().decode('utf-8'))
    elif sys.argv[1:]==['--selftest']: exercise(Path(__file__).with_name('omega_tome_cb215_adaptor.py').read_bytes().decode('utf-8'))
    elif len(sys.argv)==2: full(sys.argv[1])
    else: raise SystemExit('usage: revision or --adaptor FILE')
