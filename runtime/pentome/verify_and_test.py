"""Verify pinned Git blob identities and run actual CB802 selftest. Not a qualification."""
import hashlib,json,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
if not __debug__: raise SystemExit("Do not use optimized Python")
m=json.loads((root/"MANIFEST.json").read_text(encoding="utf-8"))
for e in m["entries"]:
    data=(root/e["path"]).read_bytes()
    digest=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    if digest!=e["blob"]: raise SystemExit("Integrity failure: "+e["path"])
print("Pinned files verified:",len(m["entries"]),flush=True)
subprocess.run([sys.executable,str(root/"records/instrument_library/pentome_candidate_v04.py"),"selftest"],cwd=root,check=True)
subprocess.run([sys.executable,str(root/"records/instrument_library/pentome_candidate_v05.py"),"selftest"],cwd=root,check=True)
print("CB802 selftest exited successfully; not full qualification")
