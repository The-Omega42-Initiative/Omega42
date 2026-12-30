"""Scoped external evaluation entry point. Python 3, standard library."""
import json,sys,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))  # works under python -I and from any working directory (CB-914)
def main():
 if len(sys.argv)==2 and sys.argv[1]=="selftest":
  for p in ("verify_and_test.py","actual_engine_test.py","strict_gateway_test.py"):
   subprocess.run([sys.executable,str(ROOT/p)],check=True)
  print("READY_SCOPED_EXTERNAL_EVALUATION")
 elif len(sys.argv)==2 and sys.argv[1]=="adinkra":
  from adinkra_geometry import execute
  subprocess.run([sys.executable,str(ROOT/"adinkra_geometry_test.py")],check=True,stdout=sys.stderr)
  try: request=json.load(sys.stdin)
  except ValueError: request=None
  print(json.dumps(execute(request)))
 elif len(sys.argv)==2 and sys.argv[1]=="investigate":
  from strict_gateway import execute
  try: request=json.load(sys.stdin)
  except ValueError as e:
   print(json.dumps({"execution":"NOT COMPUTED","error":str(e)}));return
  print(json.dumps(execute(request)))
 else: raise SystemExit("Usage: python evaluate.py selftest | investigate < request.json | adinkra < request.json")
if __name__=="__main__":main()
