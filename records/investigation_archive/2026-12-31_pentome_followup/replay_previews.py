import json,hashlib,zipfile,sys,subprocess,tempfile,os,concurrent.futures
from pathlib import Path
def run(z):
 with tempfile.TemporaryDirectory() as d:
  with zipfile.ZipFile(z) as f:f.extractall(d)
  p=Path(d)
  def check():
   return all(hashlib.sha256((p/name).read_bytes()).hexdigest()==h for h,name in [l.split() for l in (p/'SHA256SUMS').read_text().splitlines()])
  assert check()
  tests=[['runtime.py' if (p/'runtime.py').exists() else 'pentome.py','--selftest'],['regression.py']]+[[f.name] for f in sorted(p.glob('*_test.py'))]
  rr=[]
  for args in tests:
   try:
    r=subprocess.run([sys.executable,'-B',*args],cwd=d,capture_output=True,text=True,env=dict(PATH=os.environ['PATH'],HOME=d,PYTHONHASHSEED='0'),timeout=150)
    rr.append([args,r.returncode,r.stdout,r.stderr])
   except subprocess.TimeoutExpired:rr.append([args,124,'','timeout'])
   assert check()
  print(z.name,len(rr),[r[0] for r in rr if r[1]],flush=True)
  return [z.name,dict(sha256=hashlib.sha256(z.read_bytes()).hexdigest(),tests=rr)]
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(5) as pool:
  results=dict(pool.map(run,sorted(Path('preview').glob('*Preview.zip'))))
 Path('preview-log.json').write_text(json.dumps(dict(python=sys.version,results=results),indent=1))
