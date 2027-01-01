"""Recount public cross references, validate routes. Python 3.9+.
Usage: python3 atlas_check.py /path/to/Omega42-at-f72fc615
Place this script beside rows.json, outside the checkout if necessary.
"""
from pathlib import Path
import re,sys,json,hashlib
rows=json.loads(Path(__file__).with_name('rows.json').read_text(encoding='utf8'))
papers=Path(sys.argv[1])/'records/papers'
registry=json.loads((papers/'register.json').read_text(encoding='utf8'))['papers']
ids={int(x['id'][-4:]):x for x in registry}
index={x['i']:x for x in rows}
assert len(index)==len(rows)==len(ids)==113 and set(index)==set(ids)
for i,row in index.items():
    assert row['path']==ids[i]['path']
    raw=(papers/row['path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==row['blob']
    hits={int(h) for h in re.findall(r'\bP0(\d{3})\b',raw.decode('utf8'),re.I|re.ASCII)}
    assert sorted((hits & ids.keys())-{i})==row['refs']
    path=set()
    while i!=17:
        assert i not in path
        path.add(i);i=index[i]['parent']
assert index[17]['parent']==0
assert sum(bool(x['refs']) for x in rows)==38
assert sum(x['parent'] in x['refs'] for x in rows)==12
for skip in (0,29):
    links={(x['i'],y) for x in rows for y in x['refs'] if skip not in (x['i'],y)}
    component={17}
    while True:
        before=len(component)
        for a,b in links:
            if a in component or b in component:component.update([a,b])
        if before==len(component):break
    assert (len(links),len(component))==((229,112) if not skip else (121,42))
    print('omit',skip,'directed mentions',len(links),'anchor component',len(component))
print('PASS 113 pinned texts and routes')
