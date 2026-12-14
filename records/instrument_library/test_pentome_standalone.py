"""CB-503 isolated standalone parity and malformed-input qualification."""
import tempfile, shutil, subprocess, json, sys
from pathlib import Path
import pentome_candidate_v03 as V
from build_pentome import build
ROOT=Path(__file__).resolve().parent
REQS=[('population',{'depth':100}),('retrieve',{'depth':100,'index':0}),('locate',{'depth':4,'point':[0,0]}),('infer',{'depth1':['1/2','1/2'],'depth2':['1/4','1/4','1/4','1/8','1/8']}),('inquire',{'codes':['01','10']}),('residual',{'depth':2,'values':[[0,1],[4,-1]]}),('weighted_inquire',{'depth':4,'multi':True,'horizon':11}),('graph',{'vertices':3,'modulus':3,'edges':[[0,1,1],[1,2,1],[0,2,0]],'repair':True}),('cyclotomic_retrieve',{'depth':100,'index':0}),('cyclotomic_orders',{'depth':100}),('registry',{})]
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'standalone.py'
    build(ROOT,p)
    for op,params in REQS:
        q={'op':op,'params':params}
        out=json.loads(subprocess.check_output([sys.executable,'-I',str(p)],input=json.dumps(q).encode(),cwd=d))
        assert out==V.execute(q),(op,out)
    for raw in [b'{',b'null',b'[]',b' '*100001]:
        out=json.loads(subprocess.check_output([sys.executable,'-I',str(p)],input=raw,cwd=d))
        assert out['execution']=='NOT COMPUTED'
print('11 isolated parity checks and 4 rejection checks passed')
