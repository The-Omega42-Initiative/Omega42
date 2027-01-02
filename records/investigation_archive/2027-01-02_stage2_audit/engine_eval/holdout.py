import json,subprocess,sys,hashlib
from pathlib import Path
rows=[];k={};seen=set(sum([list(map(str,json.load(open(p)))) for p in ('../inputs.json','../hard/inputs.json')],[]))
for seed in range(952341,952346):
 exec(compile(Path('../hard/make.py').read_text().replace('9321148',str(seed)),'make.py','exec'),{})
 data=json.load(open('inputs.json'))
 keys=json.load(open('keys.json'))
 for x,y in zip(data,keys.values()):
    assert str(x) not in seen
    seen.add(str(x));rows.append(x);k['Q%02d'%len(rows)]=y
Path('inputs.json').write_text(json.dumps(rows));Path('keys.json').write_text(json.dumps(k));Path('items').unlink()
