"""Replay from the evidence directory after restoring previews and unpacking the public ZIP to served."""
import hashlib, json, subprocess, sys, zipfile
from pathlib import Path
import tempfile
with tempfile.TemporaryDirectory() as d:
 with zipfile.ZipFile(next(Path('preview').glob('PenTOME_12*.zip'))) as z:
  z.extract('cb802_bridge.py',d)
 sys.path.insert(0,d)
 import cb802_bridge as B
calls=[]
def call(x):
 r=subprocess.run([sys.executable,'-I','served/pentome/evaluate.py','investigate'],input=json.dumps(x),capture_output=True,text=True,check=True,timeout=120)
 y=json.loads(r.stdout)
 calls.append({'request':x,'receipt':y})
 return y
p={'mode':'DISCOVER','access':'GRID','observable':{'poly':[[1,0,1]]},'depth':2}
for k in (1,2,3,4):
 for cfg in ({},{'access':'TRAJECTORY','start':[2,1]}):
  r=B.dispatch(dict(p,depth=k,**cfg),call)
  print(k,cfg,r.get('outcome'),r.get('error'))
  assert r['execution']=='EXECUTED' and r['outcome']=='RELEASED'
  st=r['engine_receipt']['stages'][1]
  assert st['states_in_scope']==(9**k if not cfg else 8*3**(k-1))
for patch in ({'depth':True},{'depth':5},{'access':'TRAJECTORY'},{'observable':{'poly':[[1,0,True]]}},{'verification':{'mode':'EXPLORATORY'}},{'mode':'EXPLOIT'}):
 assert B.dispatch(dict(p,**patch),call)['execution']=='NOT_COMPUTED'
assert len(calls)==8
print('8 real requests + 6 refusals before dispatch')
Path('bridge-receipts.json').write_text(json.dumps(calls,indent=1))
