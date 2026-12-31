"""Run after site_checks.py with repository root and optional original workbook."""
import sys,json,re,hashlib,zipfile
from lxml import html
from pathlib import Path
from xml.etree import ElementTree as ET
a,b=[json.loads((Path(sys.argv[1])/'records'/p).read_text()) for p in ['construct/seed_offsets.json','instruments/preservation/primordial_actual_seed_offsets_cb602.json']]
rows={}
for t in html.fromstring(Path('web/companion-part-231.html').read_text()).xpath('//main//p'):
 s=' '.join(t.text_content().split())
 m=re.match(r'^(\w+): source MP!(\w+):(\w+); offset \(([^)]+)\)',s)
 if m:rows[m[1]]=(m[2],m[3],list(map(int,m[4].replace('−','-').split(','))))
print('companion',len(rows),'matches A',sum(x[2]==a[k] for k,x in rows.items()),'matches B',sum(x[2]==b[k] for k,x in rows.items()))
assert set(rows)==set(b)
if len(sys.argv)>2:
 p=Path(sys.argv[2]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='2a96dd63fc475e02095b8ebcc7d3b47eaf073de1039da7153567421d0369b77a'
 z=zipfile.ZipFile(p)
 rel={x.get('Id'):x.get('Target') for x in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
 def read(x):
  f=rel[next(v for k,v in x.attrib.items() if k.endswith('}id'))]
  return {c.get('r'):(c.findtext('{*}f'),c.findtext('{*}v')) for c in ET.fromstring(z.read('xl/'+f)).findall('.//{*}c')}
 sheets={x.get('name'):x for x in ET.fromstring(z.read('xl/workbook.xml')).find('{*}sheets')}
 mp=read(sheets['MP']);same=0
 for k,(start,end,v) in rows.items():
  r=read(sheets[k])
  addr=[r[c+'6'][0].split('!')[-1] for c in 'JKLMNO']
  if (addr[0],addr[-1])==(start,end):same+=1
  else:print('address discrepancy',k,start,end,addr[0],addr[-1])
  assert [int(mp[d][1])-int(mp[c+'6'][1]) for d,c in zip(addr,'JKLMNO')]==b[k]
 print('matching worksheet source range endpoints',same)
