"""Materialize the preserved research ZIPs locally, checking each against the replay log."""
from pathlib import Path
import hashlib,json,base64,zipfile,io
d=Path('preview');d.mkdir(exist_ok=True)
log=json.load(open('preview-log.json'))['results']
files=json.load(open('prototype-bytes.json'))
assert files.keys()==log.keys()
for name,s in files.items():
 assert Path(name).name==name and name.endswith('.zip')
 b=base64.b64decode(s,validate=True)
 assert hashlib.sha256(b).hexdigest()==log[name]['sha256']
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  assert all(Path(k).name==k for k in z.namelist())
  for line in z.read('SHA256SUMS').decode().splitlines():
   digest,k=line.split()
   assert hashlib.sha256(z.read(k)).hexdigest()==digest
 t=d/name
 if t.exists():assert t.read_bytes()==b
 else:t.write_bytes(b)
 print(name,len(b))
