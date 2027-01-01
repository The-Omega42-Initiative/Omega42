"""Build a review bundle from two pinned GitHub source archives.
Usage: python build.py MAIN_TREE MAILBOX_TREE OUTPUT.zip
Supply extracted trees without their GitHub top-level directory."""
import sys,hashlib,subprocess,zipfile,json
from pathlib import Path
main,src,out=map(lambda x:Path(x).resolve(),sys.argv[1:])
here=Path(__file__).resolve().parent
MAIN='43594eb14970c00acd574ac7c8614b3ad49a230a'
SOURCE='522cd336750b8eb5dc5ae32bbee5fb0bf572f0eb'
sys.path.insert(0,str(src/'runtime/pentome'))
import package as p
def read_archive(op,arg):
    if op=='rev-parse' and arg in ('HEAD',MAIN):return (SOURCE if arg=='HEAD' else MAIN).encode()
    if op!='show' or not arg.startswith(MAIN+':'):raise ValueError(arg)
    return (main/arg.split(':',1)[1]).read_bytes()
p.DOC_COMMIT_REF=MAIN
p.git=read_archive
_,engine=p.contents()
def sums(files):
    return ''.join(hashlib.sha256(files[k]).hexdigest()+'  '+k+'\n' for k in sorted(files)).encode()
def data(name):
    return (here/name).read_bytes()
def load(name):return engine['navigator/Omega42-Unified-'+name+'.md'].decode()
core,pen=load('Core'),load('PenTOME')
assert hashlib.sha256(core.encode()).hexdigest()=='7f7ac39569cfc7b1f179162cba8e168d3adc18367b4f579ea0cb7863c8d39f31'
assert hashlib.sha256(pen.encode()).hexdigest()=='82fe4bb6f59f1856d1400a1014cffb58ab10923894cc1eee75d8f08b5cd5c865'
classic=subprocess.check_output([sys.executable,str(main/'tools/core_sample.py')],text=True).strip()
start='======= BEGIN SAMPLE NAVIGATION ======='
end='======= END SAMPLE NAVIGATION ======='
left,rest=core.split(start)
_,right=rest.split(end)
left=left.split('### 8.5 Sample Navigation')[0]
core=left+'### 8.5 Historical Classic fixture only\n\nUse the extended sequence in START HERE for current substantive questions. This older exposed example is preserved for conformance testing only.\n\n~~~~~~~~text\n'+start+'\n'+classic+'\n'+end+'\n~~~~~~~~\n'+right
guide=data('START-HERE.md')+b'\n\n---\n\n'+core.encode()+b'\n\n---\n\n'+pen.encode()
files={'Navigator.md':guide,'examples/Classic.txt':(classic+'\n').encode()}
for f in ['START-HERE.md','navigator.py','checks.py','benchmark.py','fast_pair.py','example.json']:
    files[f]=data(f)
for t in 'adaptor_rules adaptors aperture_audit bashar_lens conformance congruence consciousness format_check frame_audit intro_output manifestation output_id'.split():
    k='tools/'+t+'.py'
    files[k]=(main/k).read_bytes()
for s in 'canonical_reference crc60_and_m267 m193_m225'.split():
    k='scripts/'+s+'.py'
    files[k]=(main/k).read_bytes()
k='records/introduction/introduction.json'
files[k]=(main/k).read_bytes()
files['bridge.py']=(src/'records/investigation_archive/2027-01-01_navigator_bridge/bridge.py').read_bytes() if (src/'records/investigation_archive/2027-01-01_navigator_bridge/bridge.py').exists() else data('bridge.py')
assert hashlib.sha256(files['bridge.py']).hexdigest()=='bdda84d6c13bd1b5721e344cc4152d12e6ba928c9a01ddda79e28c8228040cf1'
demo=subprocess.check_output([sys.executable,'-I',str(here/'demo_build.py'),str(main),str(src)],text=True)
files['examples/Extended.txt']=demo.encode()
files.update({'engine/'+k:v for k,v in engine.items()})
files['BUILD.json']=json.dumps(dict(core=MAIN,runtime=SOURCE,bridge='aeb7c9d9ec623dea9ccd2f47739a4a3fe99018e3',profile='Unified review 1',status='source archive build, internal candidate'),indent=2).encode()
files['SHA256SUMS']=sums(files)
with zipfile.ZipFile(out,'w') as z:
    for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k,(2027,1,1,0,0,0)),v)
print(len(files),out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
