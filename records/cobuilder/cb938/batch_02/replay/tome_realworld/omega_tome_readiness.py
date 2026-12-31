"""TOME release-gate candidate: source provenance + typed resident adaptor.
Not canonical navigation, cross-model certification, or an automatic publisher.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
from itertools import product, islice

TOME = 'site/assets/omega42-tome-navigator.md'
TOME_SET = 'site/assets/Omega42-TOME-Navigator-Set.md'
CORE_SET = 'site/assets/Omega42-Core-Navigator-Set.md'
SEED = 'site/assets/omega42-tome-first-light.md'
PACK = 'ai/Omega42_Navigator_Pack.md'
COMPACT = 'ai/Omega42_Companion_Compact.md'
CORE = 'ai/Omega42_Core_V335_Rev451.md'
SOURCES = ('scripts/canonical_reference.py','tools/quasicrystal2d.py','tools/congruence.py')
MANIFEST = (SEED, PACK, COMPACT, CORE, *SOURCES)
START = '## Source manifest\n'
END = '## Reading order\n'
MARK = '## Original source (verbatim)\n'
PACK_MARK = '# Ω42 Navigator Pack'
SEED_MARK = '# Ω42 TOME First Light'
MAX_OBS = 256


def need(ok, msg):
    if not ok: raise ValueError(msg)


def git_blob(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def split_once(text, marker):
    need(text.count(marker)==1, 'missing or duplicate marker: '+marker.strip())
    return text.split(marker,1)


def source_rows(text):
    _, rest=split_once(text,START)
    block,_=split_once(rest,END)
    rows={}
    for line in block.strip().splitlines():
        m=re.fullmatch(r'([^|]+) \| Git blob ([0-9a-f]{40})',line)
        need(m is not None,'malformed manifest row')
        p,h=m.groups();need(p not in rows,'duplicate manifest path')
        rows[p]=h
    need(set(rows)==set(MANIFEST),'wrong manifest source set')
    return rows


def expected_body(read):
    core=read(CORE).decode();pack=read(PACK).decode();compact=read(COMPACT).decode()
    p3=core[core.index('# PART 3: INSTRUMENTS'):core.index('# PART 4')].rstrip('\n')
    body=pack.rstrip('\n')+'\n\n---\n'+p3+'\n\n\n---\n'+compact.rstrip('\n')+'\n'
    for p in SOURCES:
        body+='\n---\n## Embedded source: %s\n````python\n%s\n````\n'%(p,read(p).decode().rstrip('\n')+'\n')
    return body


def audit(read):
    t=read(TOME).decode();declared=source_rows(t)
    stale=[p for p in MANIFEST if declared[p]!=git_blob(read(p))]
    layer,body=split_once(t,PACK_MARK)
    seed=read(SEED).decode().rstrip('\n')
    # Current builder embeds the seed at the end of the leading layer.
    seed_ok=layer.endswith(seed+'\n\n---\n')
    return {'stale':stale,'seed_current':seed_ok,
            'body_current':PACK_MARK+body==expected_body(read),
            'tome_wrapper_current':split_once(read(TOME_SET).decode(),MARK)[1]==t,
            'core_wrapper_current':split_once(read(CORE_SET).decode(),MARK)[1]==read(CORE).decode()}


def gate(result):
    return not result['stale'] and all(v for k,v in result.items() if k!='stale')


def refresh(read):
    """Candidate pure builder; returns proposed TOME and wrappers, writes nothing."""
    t=read(TOME).decode();source_rows(t)
    layer,_=split_once(t,PACK_MARK)
    pre,rest=split_once(layer,START);_,post=split_once(rest,END)
    rows=''.join(p+' | Git blob '+git_blob(read(p))+'\n' for p in MANIFEST)
    layer=pre+START+rows+END+post
    # Marker is a heading at line start, not a mention in the prose.
    parts=re.split(r'(?m)^'+re.escape(SEED_MARK),layer)
    need(len(parts)==2,'missing or duplicate seed heading')
    need(parts[1].endswith('\n\n---\n'),'unexpected seed layer ending')
    layer=parts[0]+read(SEED).decode().rstrip('\n')+'\n\n---\n'
    t=layer+expected_body(read)
    return {TOME:t.encode(),TOME_SET:(split_once(read(TOME_SET).decode(),MARK)[0]+MARK+t).encode(),
            CORE_SET:(split_once(read(CORE_SET).decode(),MARK)[0]+MARK+read(CORE).decode()).encode()}


# Five resident operations, type-checked. Explicitly not the canonical strike engine.
def residues(x):
    need(isinstance(x,(tuple,list)) and len(x)==2 and all(type(v)==int and 0<=v<9 for v in x),'two residues')
    return tuple(x)


def step(x):
    a,b=residues(x);return b,(a+b)%9


def advance(x,n):
    x=residues(x);need(type(n)==int,'integer phase')
    for _ in range(n%24):x=step(x)
    return x


def norm2(x):
    a,b=residues(x);return (a*a+a*b-b*b)**2%9


def counts(t,s,n):
    need(all(type(v)==int and v>=0 for v in (t,s,n)) and n<=10000,'bounded nonnegative counts')
    for _ in range(n):t,s=2*t+s,t+s
    return t,s


def fiber(p,observations):
    need(isinstance(p,(tuple,list)) and len(p)==9 and all(type(v)==int for v in p),'nine integer channel labels')
    # Materialize once, with a bound. No silent loss of single-pass observations.
    try: obs=tuple(islice(iter(observations),MAX_OBS+1))
    except TypeError as exc: raise ValueError('observations must be iterable') from exc
    need(len(obs)<=MAX_OBS,'observation limit')
    need(all(isinstance(o,(list,tuple)) and len(o)==2 and all(type(v)==int for v in o) for o in obs),'integer phase and channel pairs')
    return [(a,b) for a,b in product(range(9),repeat=2) if all(p[advance((a,b),t)[0]]==y for t,y in obs)]


OPS={'STATE.STEP':step,'STATE.ADVANCE':advance,'STATE.NORM2':norm2,'PENROSE.COUNTS':counts,'APERTURE.FIBER':fiber}


def dispatch(name,*args):
    need(type(name)==str and name in OPS,'unsupported operation')
    return OPS[name](*args)


def legacy_fiber(p,observations):
    # Verbatim algorithm of the released resident function (used only as control).
    if len(p)!=9 or any(type(v)!=int for v in p): raise ValueError('nine integer channel labels')
    if any(type(t)!=int or type(y)!=int for t,y in observations): raise ValueError('integer phase and channel')
    return [(a,b) for a in range(9) for b in range(9) if all(p[advance((a,b),t)[0]]==y for t,y in observations)]


def reject(fn):
    try:fn()
    except ValueError:return
    raise RuntimeError('negative control accepted')


def fixtures():
    f={p:('source '+p+'\n').encode() for p in MANIFEST}
    f[SEED]=(SEED_MARK+' — Seed\nexample\n').encode()
    f[PACK]=(PACK_MARK+' test\npack\n').encode()
    f[CORE]=b'# PART 3: INSTRUMENTS\nexample\n# PART 4\nexample\n'
    f[TOME]=('header\n'+START+''.join(p+' | Git blob '+'0'*40+'\n' for p in MANIFEST)+END+'reading\n---\n'+f[SEED].decode().rstrip('\n')+'\n\n---\n'+expected_body(f.__getitem__)).encode()
    f[TOME_SET]=b'wrapper\n'+MARK.encode()+f[TOME]
    f[CORE_SET]=b'wrapper\n'+MARK.encode()+f[CORE]
    return f


def selftest():
    f=fixtures();r=audit(f.__getitem__)
    need(len(r['stale'])==7 and all(v for k,v in r.items() if k!='stale'),'manifest-only regression')
    f.update(refresh(f.__getitem__));need(gate(audit(f.__getitem__)),'refresh gate')
    need(refresh(f.__getitem__)=={p:f[p] for p in (TOME,TOME_SET,CORE_SET)},'idempotence')
    for p in MANIFEST:
        changed=dict(f);changed[p]+=b'changed\n'
        need(audit(changed.__getitem__)['stale']==[p],'stale mutation '+p)
        changed.update(refresh(changed.__getitem__));need(gate(audit(changed.__getitem__)),'mutation repair '+p)
    bad=dict(f);bad[TOME]=bad[TOME].replace(END.encode(),(SEED+' | Git blob '+'0'*40+'\n'+END).encode(),1)
    reject(lambda:audit(bad.__getitem__))
    for p in (TOME_SET,CORE_SET):
        bad=dict(f);bad[p]+=b'changed\n';need(not gate(audit(bad.__getitem__)),'wrapper mutation')
    p=list(range(9));obs=[(0,2),(1,5)]
    need(len(legacy_fiber(p,iter(obs)))==81,'legacy iterator defect')
    need(dispatch('APERTURE.FIBER',p,iter(obs))==[(2,5)],'iterator repair')
    for x in product(range(9),repeat=2):
        need(dispatch('STATE.ADVANCE',x,24)==x,'closure')
        need(dispatch('STATE.ADVANCE',x,12)==tuple(-a%9 for a in x),'antipode')
        need(dispatch('STATE.NORM2',x)==dispatch('STATE.NORM2',dispatch('STATE.STEP',x)),'invariant')
        obs=[(0,x[0]),(1,x[1])]
        need(dispatch('APERTURE.FIBER',p,obs)==dispatch('APERTURE.FIBER',p,iter(obs))==[x],'all exact fibers')
    need(dispatch('PENROSE.COUNTS',1,0,3)==(13,8),'population')
    need(dispatch('APERTURE.FIBER',p,[(0,2),(0,3)])==[],'contradiction')
    need(len(dispatch('APERTURE.FIBER',p,[]))==81,'empty observations')
    for fn in (lambda:dispatch('UNKNOWN'),lambda:dispatch('STATE.STEP',(True,2)),lambda:dispatch('STATE.ADVANCE',(2,5),True),lambda:dispatch('PENROSE.COUNTS',1,0,10001),lambda:fiber(p,[(0,)]),lambda:fiber(p,[(0,True)]),lambda:fiber(p,[(0,2)]*(MAX_OBS+1))):reject(fn)
    print('TOME READINESS PASS 7 source mutations; 2 wrapper controls; 81 states/fibers; iterator and rejection controls')


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path);args=ap.parse_args()
    if args.repo:
        r=audit(lambda p:(args.repo/p).read_bytes());print(json.dumps(r,indent=2));raise SystemExit(0 if gate(r) else 1)
    selftest()
