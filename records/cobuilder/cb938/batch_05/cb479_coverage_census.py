# Recount of records/cobuilder/verification/coverage-baseline-2026-12-13.json (CB-479).
import json, collections, re
d=json.load(open('records/cobuilder/verification/coverage-baseline-2026-12-13.json'))
e=d['entries']
st=collections.Counter(x['ledger_status'] for x in e)
docs=[p for x in e for p in x['documents']]
paths=[p if isinstance(p,str) else (p.get('path') or str(p)) for p in docs]
unres=[x['id'] for x in e if not x['documents']]
recent=[x for x in e if re.match(r'CB-(\d+)',x['id']) and 401<=int(re.match(r'CB-(\d+)',x['id']).group(1))<=478]
print("entries",len(e),"status",dict(st))
print("file associations",len(docs),"unique paths",len(set(paths)),"entries with no documents",len(unres))
print("CB401-478 entries",len(recent),"associations",sum(len(x['documents']) for x in recent),"unresolved",[x['id'] for x in recent if not x['documents']])
print("additional documents",len(d['additional_documents']))
