"""Build standalone PenTOME from the four versioned source modules."""
from pathlib import Path
import hashlib, sys
NAMES=('pentome_candidate','pentome_candidate_v02','pentome_cyclotomic','pentome_candidate_v03')
def build(root, dest):
    sources={n:(root/(n+'.py')).read_text(encoding='utf-8') for n in NAMES}
    hashes={n:hashlib.sha256(s.encode()).hexdigest() for n,s in sources.items()}
    header='"""Generated PenTOME standalone candidate; embedded trusted release sources."""\nimport sys, types, json, hashlib\n'
    body='SOURCES = '+repr(sources)+'\nSOURCE_HASHES = '+repr(hashes)+'\n'
    tail='''for name, source in SOURCES.items():
    if hashlib.sha256(source.encode()).hexdigest()!=SOURCE_HASHES[name]:
        raise RuntimeError('embedded source mismatch: '+name)
    module=types.ModuleType(name)
    sys.modules[name]=module
    exec(compile(source,'<embedded '+name+'>','exec'),module.__dict__)
execute=sys.modules['pentome_candidate_v03'].execute
if __name__=='__main__':
    try:
        raw=sys.stdin.buffer.read(100001)
        if len(raw)>100000: raise ValueError('input too large')
        print(json.dumps(execute(json.loads(raw)),allow_nan=False))
    except (ValueError,TypeError,RecursionError) as e:
        print(json.dumps({'execution':'NOT COMPUTED','error':str(e)}))
'''
    dest.write_text(header+body+tail,encoding='utf-8')
if __name__=='__main__':
    build(Path(__file__).resolve().parent,Path(sys.argv[1]) if len(sys.argv)>1 else Path('pentome_standalone.py'))
