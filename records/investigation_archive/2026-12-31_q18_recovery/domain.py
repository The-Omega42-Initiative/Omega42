"""Run from repository root with the private source text path. Outputs counts only."""
import sys,re
from pathlib import Path
sys.path.insert(0,str(Path('scripts').resolve()))
from canonical_reference import navigate,domain_sha256,substrate_sha256,count_syllables
s=Path(sys.argv[1]).read_text(encoding='utf-8-sig')
d=re.search(r'^DOMAIN VERBATIM: (.*)$',s,re.M)[1]
rows=re.findall(r'^\| (\d+) \| (\w+) \| (\d+) \| (\d+) \|',s,re.M)
v=navigate(d)
assert domain_sha256(d)=='ca7466cd8127c80aae0b823cdabc2f0d9f9fb8da5d5fed11124cf4ffd0b28786'
assert substrate_sha256(v['content'])=='1eefc91da4616de7593ce23ae2c43cab8fce417b6f1350f59c73cfe26d475891'
assert len(rows)==len(v['content'])==24
assert all(w.lower()==c.lower() and len(w)==int(n) and count_syllables(w)==int(t) for (_,w,n,t),c in zip(rows,v['content']))
print('both hashes, 24 rows match',*[v[k] for k in ['n1','n2','n3','r1','r2','r3','anchor']])
