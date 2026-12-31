import json,sys,os
B='records/cobuilder/cb938/batch_09.json'; V='records/cobuilder/cb938/verdicts_09.json'
batch=json.load(open(B))
if os.path.exists(V): cur={x['investigation']:x for x in json.load(open(V))}
else: cur={}
upd=json.load(sys.stdin)
if isinstance(upd,dict): upd=[upd]
for u in upd: cur.setdefault(u['investigation'],{}).update(u)
out=[]
for b in batch:
    e=cur.get(b['investigation'],{})
    d={"investigation":b['investigation'],"files":b['files'],"commits":b['commits'],"verdict":"NOT YET RECOMPUTED","recomputed":[],"not_recomputed":[{"statement":"all","reason":"not reached in this pass"}],"scripts":[],"prior":"","contribution":"","superseded_by":"","significance":"","destination":"","note":""}
    d.update(e); d['files']=b['files']; d['commits']=b['commits']
    out.append(d)
json.dump(out,open(V,'w'),indent=1,ensure_ascii=False)
json.load(open(V))
from collections import Counter
print(Counter(x['verdict'] for x in out))
