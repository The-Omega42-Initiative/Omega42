from pathlib import Path
import json
K=json.load(open('keys.json'))
for f in sorted(Path().glob('session[123]')):
 rows={}
 for l in f.read_text().splitlines():
    q,n,v,p=l.split()
    assert q in K and q not in rows and 0<=float(p)<=1
    rows[q]=([int(n),v]==K[q],v==K[q][1],float(p))
 print(f,len(rows),sum(x for x,y,p in rows.values()),sum(y for x,y,p in rows.values()),sum(not x and p>=0.8 for x,y,p in rows.values()),round(sum((x-p)**2 for x,y,p in rows.values())/len(rows),5),[q for q,(x,y,p) in rows.items() if not x])
