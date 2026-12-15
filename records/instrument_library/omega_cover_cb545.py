"""Audit a frozen document inventory against explicit reviewer receipts. Python 3 stdlib."""
import argparse,json,re,subprocess
from pathlib import Path

def audit(documents, receipts, reviewer, unresolved=()):
    index={}
    for d in documents:
        p,b=d['path'],d['blob']
        if not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}',b): raise ValueError('invalid blob: '+p)
        if p in index and index[p]!=b: raise ValueError('conflicting inventory: '+p)
        index[p]=b
    rows=[]
    for p,b in sorted(index.items()):
        rs=[r for r in receipts if r.get('path')==p and r.get('reviewer')==reviewer]
        exact=[r for r in rs if r.get('blob')==b]
        valid=[r for r in exact if all(isinstance(r.get(f),str) and r[f].strip() for f in ('specific_summary','anchor','math_status','integration_status','remaining')) and r.get('read_status')=='READ_FULL']
        status='READ_FULL_RECEIPT' if valid else 'INCOMPLETE_RECEIPT' if exact else 'CHANGED' if rs else 'UNREVIEWED'
        rows.append(dict(path=p,blob=b,status=status))
    return dict(reviewer=reviewer,total=len(rows),full_receipts=sum(r['status']=='READ_FULL_RECEIPT' for r in rows),unresolved=list(unresolved),reading_gate=bool(rows) and not unresolved and all(r['status']=='READ_FULL_RECEIPT' for r in rows),rows=rows,verification_gate='NOT_ASSESSED')

def snapshot(root,ref,baseline):
    raw=subprocess.check_output(['git','-C',root,'ls-tree','-r','-z',ref])
    tree={}
    for line in raw.split(b'\0'):
        if line:
            meta,path=line.split(b'\t',1); mode,kind,blob=meta.decode().split()
            if kind=='blob': tree[path.decode()]=blob
    ledger=json.loads(subprocess.check_output(['git','-C',root,'show',ref+':records/cobuilder/ledger.json']))
    paths=set(); unresolved=[]
    for entry in baseline['entries']:
        paths.update(d['path'] for d in entry['documents'])
    paths.update(d['path'] for d in baseline['additional_documents'])
    for e in ledger['items']:
        evidence=e.get('evidence',''); matches={p for p in tree if re.search(r'(?i)(?:^|[_/.-])cb[-_]?0*'+re.escape(e['id'].split('-')[-1])+r'(?:[_/.-]|$)',p)}
        if isinstance(evidence,str) and evidence in tree: matches.add(evidence)
        # preserve baseline associations even when no filename match
        matches.update(d['path'] for x in baseline['entries'] if x['id']==e['id'] for d in x['documents'])
        if not matches: unresolved.append(e['id'])
        paths.update(matches)
    paths.update(p for p in tree if p.startswith(('records/cobuilder/','records/papers/drafts/','records/instrument_library/')) and not p.startswith('records/cobuilder/verification/'))
    missing=sorted(paths-tree.keys()); unresolved.extend('missing:'+p for p in missing)
    return dict(documents=[dict(path=p,blob=tree[p]) for p in sorted(paths&tree.keys())],unresolved=unresolved)

def selftest():
    a,b='a'*40,'b'*40
    docs=[dict(path='a',blob=a),dict(path='b',blob=b)]
    r=dict(path='a',blob=a,reviewer='Claude',read_status='READ_FULL',specific_summary='specific',anchor='section 2',math_status='NOT_TESTED',integration_status='PENDING',remaining='proof')
    assert audit(docs,[r],'Claude')['full_receipts']==1
    assert not audit(docs,[r],'Claude')['reading_gate']
    assert audit(docs,[r],'Other')['full_receipts']==0
    assert audit([dict(path='a',blob=b)],[r],'Claude')['rows'][0]['status']=='CHANGED'
    assert audit(docs,[r,r],'Claude')['full_receipts']==1
    assert audit(docs,[dict(r,anchor='')],'Claude')['full_receipts']==0
    assert audit(docs,[r,dict(r,path='b',blob=b)],'Claude')['reading_gate']
    assert not audit(docs,[r,dict(r,path='b',blob=b)],'Claude',['missing'])['reading_gate']
    assert not audit([],[],'Claude')['reading_gate']
    print('PASS: 9 coverage controls')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--selftest',action='store_true'); p.add_argument('--snapshot',action='store_true'); p.add_argument('--root',default='.'); p.add_argument('--ref',default='HEAD'); p.add_argument('--baseline'); p.add_argument('--inventory'); p.add_argument('--receipts'); p.add_argument('--reviewer',default='Claude'); a=p.parse_args()
    if a.selftest: selftest()
    elif a.snapshot: print(json.dumps(snapshot(a.root,a.ref,json.loads(Path(a.baseline).read_text())),indent=2))
    else:
        i=json.loads(Path(a.inventory).read_text()); r=json.loads(Path(a.receipts).read_text()); print(json.dumps(audit(i['documents'],r,a.reviewer,i.get('unresolved',[])),indent=2))
