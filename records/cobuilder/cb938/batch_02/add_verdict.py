"""Merge one verdict object (JSON file argument) into verdicts_02.json, keeping batch order."""
import json,sys,os
root='records/cobuilder/cb938/'
batch=json.load(open(root+'batch_02.json'))
path=root+'verdicts_02.json'
cur={v['investigation']:v for v in json.load(open(path))} if os.path.exists(path) else {}
for a in sys.argv[1:]:
    for v in json.load(open(a)):
        b=next(x for x in batch if x['investigation']==v['investigation'])
        v.setdefault('files',b['files']); v.setdefault('commits',b['commits'])
        for k,d in [('recomputed',[]),('not_recomputed',[]),('scripts',[]),('prior',''),('superseded_by',''),('note','')]: v.setdefault(k,d)
        cur[v['investigation']]=v
out=[cur[x['investigation']] for x in batch if x['investigation'] in cur]
json.dump(out,open(path,'w'),indent=1,ensure_ascii=False)
print(len(out),'verdicts written')
