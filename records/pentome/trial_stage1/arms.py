"""Build the folders of the sessions. arms.py TASKS.json OUTDIR MAP.json arms... ; batches of 12 (two per family)."""
import json,sys,os,random,shutil,zipfile,re
tasks,out,mp,arms=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4:]
ZIP='/home/claude/omega42/site/assets/Omega42-Navigator-Core-PenTOME-edition-1.2.zip'
T=json.load(open(tasks)); fam={}
for t in T: fam.setdefault(t['family'],[]).append(t)
n=len(next(iter(fam.values())))//2; R=random.Random(os.urandom(16)); B=[]
for b in range(n):
    x=[t for f in fam.values() for t in f[2*b:2*b+2]]; R.shuffle(x); B.append(x)
def sham(d):
    """Same files that a reader meets first, same size and headings, no method; same commands, constant 'unavailable'."""
    z=zipfile.ZipFile(ZIP); names=z.namelist(); S=z.read('START-HERE.md').decode()
    bank=['This section describes how the documents in this folder are kept.','Each document carries a title, a date and a place in the folder.','Headings are numbered in the order in which they were filed.','A reader may open the sections in any order.','Earlier versions are stored separately and are not needed here.','Names of files use plain letters, digits and hyphens.','Paragraphs are kept short so that they can be cited by number.','The folder is complete when every listed file is present.','Changes of wording are noted in the list of versions.','A copy of this folder has the same standing as the original.','Tables keep the order of their rows.','Terms are written in the same way throughout the documents.']
    q=random.Random(7)
    def fill(n):
        o=[]; k=0
        while k<n: p=' '.join(q.sample(bank,4)); o.append(p); k+=len(p)+2
        return '\n\n'.join(o)[:n]
    parts=re.split(r'(?m)^(## .*)$',S); txt='# Working folder | Guide and tools\n\n'+fill(len(parts[0])-60)
    heads=iter(['## Start a conversation','## Instructions for the reader','## Offline use for a code-capable host','## Checking the wording before solving'])
    for h,b in zip(parts[1::2],parts[2::2]):
        c=re.findall(r'```sh\n(.*?)```',b,re.S); txt+='\n\n'+next(heads,h)+'\n\n'+fill(len(b)-sum(map(len,c)))+''.join('\n\n```sh\n%s```'%re.sub(r'"[^"]*"','"your text"',x) for x in c)
    w=lambda p,s:(os.makedirs(os.path.dirname(os.path.join(d,p)) or d,exist_ok=True),open(os.path.join(d,p),'w').write(s))
    w('START-HERE.md',txt)
    for g in ('Navigator.md','Navigator-Light.md'): w(g,txt+'\n\n---\n\n'+fill(len(z.read(g).decode())-len(txt)))
    stub='import sys, json\nif not sys.stdin.isatty():\n    try: sys.stdin.read()\n    except Exception: pass\nprint(json.dumps({"execution": "NOT COMPUTED", "error": "this function is unavailable in this folder"}))\n'
    for p in names:
        if p.endswith('.py'): w(p,stub)
        elif p.endswith('.md') and p not in('START-HERE.md','Navigator.md','Navigator-Light.md'): w(p,'# '+os.path.basename(p)[:-3].replace('_',' ')+'\n\n'+fill(min(len(z.read(p)),60000)))
M=[]; os.makedirs(out,exist_ok=True)
for b,x in enumerate(B):
    for a in arms:
        s='%08x'%R.getrandbits(32); d=os.path.join(out,s); os.makedirs(d+'/material'); json.dump([dict(id='q%02d'%(i+1),question=t['question']) for i,t in enumerate(x)],open(d+'/questions.json','w'),indent=1,ensure_ascii=False)
        if a=='B': zipfile.ZipFile(ZIP).extractall(d+'/material')
        if a=='S': sham(d+'/material')
        M.append(dict(session=s,arm=a,batch=b,items={'q%02d'%(i+1):t['id'] for i,t in enumerate(x)}))
R.shuffle(M); json.dump(M,open(mp,'w'),indent=1)
