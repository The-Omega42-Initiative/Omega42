"""Make the 96 sealed tasks, the keys and the 32 session folders. The seeds come from the system's random source and are printed nowhere."""
import json,os,random,subprocess,sys,shutil,hashlib
S1,S2=os.urandom(16).hex(),os.urandom(16).hex(); NB=8; n=2*NB
subprocess.check_call([sys.executable,'build/gen.py',S1,str(n),'build/a.json']); subprocess.check_call([sys.executable,'build/gen2.py',S2,str(n),'build/b.json'])
A=json.load(open('build/a.json')); Bb=json.load(open('build/b.json'))
T=[t for t in A if t['family'] in('record','quantity')]+[t for t in Bb if t['family'] not in('record','quantity')]; assert len(T)==96 and len({t['question'] for t in T})==96
json.dump(dict(seed_gen=S1,seed_gen2=S2,tasks=T),open('build/tasks_with_keys.json','w'),indent=1,ensure_ascii=False)
Z='/home/claude/omega42/site/assets/Omega42-Navigator-Core-PenTOME-edition-1.2.zip'; import zipfile; z=zipfile.ZipFile(Z); guide=z.read('Navigator-Light.md').decode(); card=z.read('START-HERE.md').decode()
L='/usr/share/common-licenses/'; src=[L+x for x in 'GPL-3 LGPL-2.1 MPL-1.1 LGPL-2 GFDL-1.3 GFDL-1.2 GPL-2 MPL-2.0 GPL-1 Apache-2.0 LGPL-3 CC0-1.0 Artistic'.split()]+['/opt/node24/LICENSE','/usr/local/lib/python3.13/dist-packages/pillow-13.0.0.post1.dist-info/licenses/LICENSE','/usr/local/lib/python3.13/dist-packages/scipy-1.18.1.dist-info/LICENSE.txt','/opt/node-tools/node_modules/jszip/LICENSE.markdown']
sham='# Working folder | Guide\n\nThis guide collects the terms under which the documents and tools of a working folder may be used.\n\n'
for s in src: sham+='\n\n---\n\n## %s\n\n'%os.path.basename(os.path.dirname(s) if 'LICENSE' in os.path.basename(s) else s)+open(s,errors='replace').read()
assert len(sham)>=len(guide),(len(sham),len(guide)); sham=sham[:len(guide)]
R=random.Random(os.urandom(16)); fam={}
for t in T: fam.setdefault(t['family'],[]).append(t)
M=[]; shutil.rmtree('t',ignore_errors=True)
for b in range(NB):
    x=[t for f in fam.values() for t in f[2*b:2*b+2]]; R.shuffle(x)
    for a,mat in (('C',None),('D',guide),('S',sham),('E',card)):
        s='%08x'%R.getrandbits(32); os.makedirs('t/%s/material'%s); json.dump([dict(id='q%02d'%(i+1),question=t['question']) for i,t in enumerate(x)],open('t/%s/questions.json'%s,'w'),indent=1,ensure_ascii=False)
        if mat: open('t/%s/material/guide.md'%s,'w').write(mat)
        M.append(dict(session=s,arm=a,batch=b,items={'q%02d'%(i+1):t['id'] for i,t in enumerate(x)}))
R.shuffle(M); json.dump(M,open('build/map.json','w'),indent=1); open('order.txt','w').write('\n'.join(m['session'] for m in M)+'\n')
for f in ('build/tasks_with_keys.json','build/map.json','build/gen.py','build/gen2.py','build/seal.py'): print(hashlib.sha256(open(f,'rb').read()).hexdigest(),os.path.basename(f))
for nme,tx in (('guide (D)',guide),('dummy guide (S)',sham),('short guide (E)',card)): print(hashlib.sha256(tx.encode()).hexdigest(),nme,len(tx),'characters',len(tx.split()),'words')
