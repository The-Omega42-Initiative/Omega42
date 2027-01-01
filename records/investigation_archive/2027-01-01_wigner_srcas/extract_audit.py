"""Run with Navigator tree, ChatGPT Extended, original Qwen and Claude in that order."""
from pathlib import Path
import sys,re,difflib,hashlib
sys.path.insert(0,str(Path(sys.argv[1])/'scripts'))
import canonical_reference as c
def counts(w):return c.compute_encodings(w)
for name,path in zip(['ChatGPT','Qwen','Claude'],sys.argv[2:]):
 raw=Path(path).read_bytes()
 lines=raw.decode('utf-8-sig').splitlines()
 if name=='Qwen':lines=lines[196:]
 u=next(t.split(': ',1)[1].strip() for t in lines if t.startswith('QUESTION VERBATIM:'))
 a=next(t.split(': ',1)[1].strip().split(' * ') for t in lines if t.strip().startswith('LOCKED SUBSTRATE'))
 w=c.extract_content_words(c.spnp(u))
 print(name,'source',hashlib.sha256(raw).hexdigest())
 print('question',c.domain_sha256(u),counts(w),c.substrate_sha256(w))
 print('printed',counts(a),c.substrate_sha256(a))
 print('edits',[(i,j,k,l,w[i:i+3],a[k:k+3]) for t,i,j,k,l in difflib.SequenceMatcher(None,w,a,autojunk=False).get_opcodes() if t!='equal'][:6])
 if name=='ChatGPT':continue
 rows=[]
 for line in lines[244:300] if name=='Qwen' else lines[242:464]:
  for s in line.split('|') if name=='Qwen' else [line.replace('|',' ')]:
   if s.strip():
    i,t,l,v=s.split()
    rows.append((int(i),t,int(l),int(v)))
 print('table',len(rows),sum(x[2] for x in rows),sum(x[3] for x in rows),'missing',sorted(set(range(1,225 if name=='Qwen' else 223))-set(x[0] for x in rows))[:20])
