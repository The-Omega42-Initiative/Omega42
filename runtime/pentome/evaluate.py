"""Scoped external evaluation entry point. Python 3, standard library."""
import json,sys,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))  # works under python -I and from any working directory (CB-914)
def pins_ok():
 """Fail fast before any execution: every pinned engine file still has its Git blob identity (ChatGPT's review, CB-923)."""
 import hashlib
 try: m=json.loads((ROOT/"MANIFEST.json").read_text(encoding="utf-8"))
 except (OSError,ValueError): return False
 for e in m["entries"]:
  try: data=(ROOT/e["path"]).read_bytes()
  except OSError: return False
  if hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()!=e["blob"]: return False
 return True
def dispatch(request):
 """One request to the operation it names (0.5.8): recover, transfer, witness (0.5.9), otherwise the strict investigation gateway."""
 op=request.get("op") if type(request) is dict else None
 if op=="recover": from recover import execute
 elif op=="transfer": from transfer import execute
 elif op=="inquiry": from inquiry import execute
 elif op=="witness": from witness import execute
 else: from strict_gateway import execute
 return execute(request)
def main():
 if len(sys.argv)==2 and sys.argv[1] in ("investigate","adinkra","recover","transfer","witness","inquiry","receipt","replay") and not pins_ok():
  print(json.dumps({"execution":"NOT COMPUTED","error":"integrity failure: a pinned file differs from MANIFEST.json; run selftest"}));return
 if len(sys.argv)==2 and sys.argv[1]=="selftest":
  for p in ("verify_and_test.py","actual_engine_test.py","strict_gateway_test.py","inquiry_test.py"):
   subprocess.run([sys.executable,str(ROOT/p)],check=True)
  print("READY_SCOPED_EXTERNAL_EVALUATION")
 elif len(sys.argv)==2 and sys.argv[1]=="adinkra":
  from adinkra_geometry import execute
  subprocess.run([sys.executable,str(ROOT/"adinkra_geometry_test.py")],check=True,stdout=sys.stderr)
  try: request=json.load(sys.stdin)
  except ValueError: request=None
  print(json.dumps(execute(request)))
 elif len(sys.argv)==2 and sys.argv[1] in ("recover","transfer","witness","inquiry"):
  try: request=json.load(sys.stdin)
  except ValueError as e:
   print(json.dumps({"execution":"NOT COMPUTED","error":str(e)}));return
  if type(request) is not dict or request.get("op")!=sys.argv[1]:
   print(json.dumps({"execution":"NOT COMPUTED","error":sys.argv[1]+" request required"}));return
  print(json.dumps(dispatch(request)))
 elif len(sys.argv)==2 and sys.argv[1]=="investigate":
  from strict_gateway import execute
  try: request=json.load(sys.stdin)
  except ValueError as e:
   print(json.dumps({"execution":"NOT COMPUTED","error":str(e)}));return
  print(json.dumps(execute(request)))
 elif len(sys.argv)==2 and sys.argv[1] in ("receipt","replay"):
  # 0.5.7: the detached outer receipt over the submitted request, the entire returned JSON and VERSION.json (receipt.py)
  execute=dispatch
  import receipt as R
  try: data=json.load(sys.stdin)
  except ValueError as e:
   print(json.dumps({"execution":"NOT COMPUTED","error":str(e)}));return
  if sys.argv[1]=="receipt":
   # stdin: a request, or {"request": ..., "wording": "plain-language text shown with the result"}
   wording=None
   if type(data) is dict and set(data)=={"request","wording"}:
    data,wording=data["request"],data["wording"]
    if type(wording) is not str:
     print(json.dumps({"execution":"NOT COMPUTED","error":"wording must be text"}));return
   response=execute(data)
   print(json.dumps({"response":response,"receipt":R.outer_receipt(data,response,wording=wording)}))
  else:
   if type(data) is not dict or not {"request","response","receipt"}<=set(data)<={"request","response","receipt","wording"}:
    print(json.dumps({"execution":"NOT COMPUTED","error":"replay needs {request, response, receipt[, wording]}"}));return
   res=R.check(data["request"],data["response"],data["receipt"],rerun=execute,wording=data.get("wording"))
   print(json.dumps(res))
   if res["verdict"]!="MATCH": raise SystemExit(1)
 else: raise SystemExit("Usage: python evaluate.py selftest | investigate < request.json | adinkra < request.json\n"
                        "       | recover < request.json (answers from your readings) | transfer < request.json\n"
                        "       | inquiry < request.json | witness < request.json (what a record of readings settles)\n"
                        "       | receipt < request.json (result with its outer receipt) | replay < {request, response, receipt}")
if __name__=="__main__":main()
