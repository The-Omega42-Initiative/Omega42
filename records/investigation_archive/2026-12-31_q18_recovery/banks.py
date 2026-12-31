"""Optional private workbook argument. Run from the repository root. No workbook is written."""
import json,sys,hashlib,zipfile,math
from pathlib import Path
from xml.etree import ElementTree as ET
from sympy import Matrix,ZZ
from sympy.matrices.normalforms import smith_normal_form
from collections import Counter
A=json.loads(Path('records/construct/seed_offsets.json').read_text())
B=json.loads(Path('records/instruments/preservation/primordial_actual_seed_offsets_cb602.json').read_text())
assert A.keys()==B.keys() and len(A)==26
if len(sys.argv)>1:
 p=Path(sys.argv[1])
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='2a96dd63fc475e02095b8ebcc7d3b47eaf073de1039da7153567421d0369b77a'
 z=zipfile.ZipFile(p)
 s=ET.fromstring(z.read('xl/workbook.xml')).find('{*}sheets')
 rel={x.get('Id'):x.get('Target') for x in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
 assert len(s)==29 and s[0].get('state')=='hidden'
 def read(x):
  f=rel[next(v for k,v in x.attrib.items() if k.endswith('}id'))]
  tree=ET.fromstring(z.read('xl/'+f))
  return {c.get('r'):(c.findtext('{*}f'),c.findtext('{*}v')) for c in tree.findall('.//{*}c')}
 mp=read(s[2])
 assert mp['I14'][0]=='+$J$6+$S$3' and mp['AJ14'][0]=='+$J$6+$BD$11' and 'MOD(' in mp['P14'][0]
 for t in s[3:]:
  cells=read(t);label=t.get('name')
  for i,col in enumerate('JKLMNO'):
   key=col+'6';formula,val=cells[key]
   assert formula.startswith('MP!') and val==mp[formula[3:]][1]
   assert int(val)-int(mp[key][1])==B[label][i]
 print('workbook digest, 29 sheets, MP formula controls, 156 links and cached offsets passed')
for bank in [A,B]:
 print('mod9 fibres',Counter(Counter(tuple(i%9 for i in v) for v in bank.values()).values()))
print('label matches',sum(A[k]==B[k] for k in A))
for name,rows in [('A',list(A.values())),('B',list(B.values())),('combined',list(A.values())+list(B.values()))]:
 ds=[abs(int(v)) for v in smith_normal_form(Matrix(rows),domain=ZZ).diagonal() if v]
 sizes=[math.prod(q//math.gcd(q,d) for d in ds) for q in [3,9,27,81,243]]
 print(name,ds,sizes)
if len(sys.argv)>1:
 for start in (14,25):
  def block(cols):
   return [[int(mp['A'+c+str(i)][1])-int(mp[y+'6'][1]) for c,y in zip(cols,'JKLMNO')] for i in range(start,start+6)]
  a=block('ABCDEF');b=block('JKLMNO')
  assert b==a[3:]+a[:3]
  assert (b==[[-v for v in row] for row in a])==(start==25)
  print('MP offset block',start,'shift three, sign reversal',start==25)
