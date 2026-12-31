"""CB-215 candidate release-builder patch, standard library only.
Run --selftest or --repo PATH [--apply]. Does not publish anything.
"""
import argparse, hashlib, re
from pathlib import Path

START='## Source manifest\n'; END='## Reading order\n'
PACK='# Ω42 Navigator Pack'; SEED='# Ω42 TOME First Light'
PATHS=('site/assets/omega42-tome-first-light.md','ai/Omega42_Navigator_Pack.md','ai/Omega42_Companion_Compact.md','ai/Omega42_Core_V335_Rev451.md','scripts/canonical_reference.py','tools/quasicrystal2d.py','tools/congruence.py')
BUILDER='tools/build/navigator_downloads.py'
TOME='site/assets/omega42-tome-navigator.md'
OLD='''    if len(p)!=9 or any(type(v)!=int for v in p): raise ValueError("nine integer channel labels")
    if any(type(t)!=int or type(y)!=int for t,y in observations): raise ValueError("integer phase and channel")
    return [(a,b) for a in range(9) for b in range(9) if all(p[advance((a,b),t)[0]]==y for t,y in observations)]'''
NEW='''    from itertools import islice
    if not isinstance(p,(tuple,list)) or len(p)!=9 or any(type(v)!=int for v in p): raise ValueError("nine integer channel labels")
    try: obs=tuple(islice(iter(observations),257))
    except TypeError as exc: raise ValueError("observations must be iterable") from exc
    if len(obs)>256: raise ValueError("observation limit")
    if any(not isinstance(o,(tuple,list)) or len(o)!=2 or any(type(v)!=int for v in o) for o in obs): raise ValueError("integer phase and channel pairs")
    return [(a,b) for a in range(9) for b in range(9) if all(p[advance((a,b),t)[0]]==y for t,y in obs)]'''
ANCHOR="    layer = old[:old.index('# Ω42 Navigator Pack')]\n"
HELPER='''def refresh_tome_layer(layer, read):
    """Regenerate provenance and the Seed, preserving the editorial prefix."""
    paths = (A + 'omega42-tome-first-light.md', 'ai/Omega42_Navigator_Pack.md',
             'ai/Omega42_Companion_Compact.md', CORE, *SOURCES)
    start, end = '## Source manifest\\n', '## Reading order\\n'
    if layer.count(start) != 1 or layer.count(end) != 1:
        raise ValueError('missing or duplicate TOME manifest marker')
    pre, rest = layer.split(start)
    old_rows, post = rest.split(end)
    parsed = [re.fullmatch(r'([^|]+) \\| Git blob ([0-9a-f]{40})', row)
              for row in old_rows.strip().splitlines()]
    if any(m is None for m in parsed) or tuple(m.group(1) for m in parsed) != paths:
        raise ValueError('unexpected TOME manifest sources')
    def blob(text):
        data = text.encode('utf-8')
        return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\\0' + data).hexdigest()
    rows = ''.join(p + ' | Git blob ' + blob(read(p)) + '\\n' for p in paths)
    layer = pre + start + rows + end + post
    marker = '# Ω42 TOME First Light'
    parts = re.split(r'(?m)^' + re.escape(marker), layer)
    seed = read(paths[0]).rstrip('\\n')
    if len(parts) != 2 or not parts[1].endswith('\\n\\n---\\n') or not seed.startswith(marker):
        raise ValueError('unexpected TOME Seed structure')
    return parts[0] + seed + '\\n\\n---\\n'


'''
def need(x,msg):
    if not x: raise ValueError(msg)
def replace_once(s,a,b):
    need(s.count(a)==1,'unexpected patch anchor: '+a[:60]); return s.replace(a,b,1)
def patch(builder,tome):
    if HELPER not in builder:
        builder=replace_once(builder,'def build(read):',HELPER+'def build(read):')
        builder=replace_once(builder,ANCHOR,ANCHOR+'    layer = refresh_tome_layer(layer, read)\n')
    else: need(builder.count(HELPER)==1 and builder.count('    layer = refresh_tome_layer(layer, read)\n')==1,'partial builder patch')
    if NEW not in tome: tome=replace_once(tome,OLD,NEW)
    else: need(tome.count(NEW)==1 and OLD not in tome,'partial fiber patch')
    return builder,tome

def selftest():
    b='import hashlib,re\nA="site/assets/"\nCORE='+repr(PATHS[3])+'\nSOURCES='+repr(PATHS[4:])+'\ndef build(read):\n    old=read("tome")\n'+ANCHOR+'    return layer\n'
    t='prefix\n'+OLD+'\n'+START+''.join(p+' | Git blob '+'0'*40+'\n' for p in PATHS)+END+'reading\n'+SEED+' old\n\n---\n'+PACK+' body'
    b2,t2=patch(b,t);need(patch(b2,t2)==(b2,t2),'patch idempotence')
    ns={};exec(compile(b2,'candidate','exec'),ns)
    data={p:'source '+p+'\n' for p in PATHS};data[PATHS[0]]=SEED+' new\n';data['tome']=t2
    result=ns['build'](data.__getitem__)
    def blob(s):
        x=s.encode();return hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
    for p in PATHS: need(p+' | Git blob '+blob(data[p]) in result,'manifest '+p)
    need(result.endswith(SEED+' new\n\n---\n'),'seed update');data['tome']=result+PACK+' body';need(ns['build'](data.__getitem__)==result,'rebuild idempotence')
    for p in PATHS:
        altered=dict(data);altered[p]+='mutation\n';out=ns['build'](altered.__getitem__);need(p+' | Git blob '+blob(altered[p]) in out and out!=result,'source mutation '+p)
    for bad in [data['tome'].replace(START,START*2),data['tome'].replace(PATHS[1]+' |', 'unknown |'),data['tome'].replace(SEED,'missing')]:
        try: ns['build'](dict(data,tome=bad).__getitem__)
        except ValueError: pass
        else: raise RuntimeError('bad input accepted')
    def advance(x,n):
        for _ in range(n%24): x=(x[1],sum(x)%9)
        return x
    z={'advance':advance};exec('def fiber(p,observations):\n'+NEW,z);fiber=z['fiber'];p=list(range(9))
    for a in p:
        for c in p:
            obs=[(0,a),(1,c)];need(fiber(p,obs)==fiber(p,iter(obs))==[(a,c)],'fiber')
    need(fiber(p,[(0,1),(0,2)])==[],'contradiction');need(len(fiber(p,[]))==81,'empty')
    for obs in [[(0,1)]*257,[(0,True)],[(0,)],None]:
        try:fiber(p,obs)
        except ValueError:pass
        else:raise RuntimeError('invalid observations accepted')
    print('TOME RELEASE PATCH PASS: 7 source mutations; 3 malformed layers; 81 list/iterator fibers; 4 invalid observation controls; idempotence')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--selftest',action='store_true');ap.add_argument('--repo',type=Path);ap.add_argument('--apply',action='store_true');a=ap.parse_args()
    if a.selftest or not a.repo:selftest()
    if a.repo:
        files=[a.repo/BUILDER,a.repo/TOME];old=[p.read_bytes().decode('utf-8') for p in files];new=patch(*old)
        for p,x,y in zip(files,old,new):
            print(p, 'UNCHANGED' if x==y else 'PATCH CANDIDATE')
        if a.apply:
            for p,y in zip(files,new):p.write_bytes(y.encode('utf-8'))
            print('Run patched builder, --check, then full release checks before publication.')
