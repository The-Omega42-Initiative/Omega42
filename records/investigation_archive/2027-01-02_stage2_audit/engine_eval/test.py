from pathlib import Path
import sys,os,json,collections,importlib
root=Path(__file__).resolve().parent
os.chdir(sys.argv[1]);sys.path.insert(0,os.getcwd())
import solution
K=json.loads((root/'keys.json').read_text())
rows=[]
for i,x in enumerate(json.loads((root/'inputs.json').read_text()),1):
 try:
    ans=solution.solve(*x)
    ok=type(ans)==tuple and type(ans[0])==int and list(ans)==K['Q%02d'%i]
 except Exception as e:ans=repr(e);ok=False
 rows.append([i,x[0],ok,ans])
print(collections.Counter((r[1],r[2]) for r in rows))
(root/('output'+sys.argv[1][-1]+'.json')).write_text(json.dumps(rows))
