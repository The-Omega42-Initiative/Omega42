# Census of the historical archive branch (read-only git show / ls-tree) for CB-438/439.
import json, subprocess, collections
B="origin/proposal/historical-research-archive"
g=lambda *a: subprocess.run(["git",*a],capture_output=True,text=True,check=True).stdout
d=json.loads(g("show",f"{B}:archive/historical-research/manifest.json")); r=d['records']
print("manifest records",len(r),"providers",dict(collections.Counter(x['provider'] for x in r)),"topics",dict(collections.Counter(x['path'].split('/')[2] for x in r)))
b1=[x for x in r if x['path'].split('/')[2] in ('consciousness','energy','time')]
print("batch001",len(b1),"bytes",sum(x['bytes'] for x in b1),dict(collections.Counter(x['provider'] for x in b1)))
tree=g("ls-tree","-r","-l",B,"--","archive/historical-research/consciousness","archive/historical-research/energy","archive/historical-research/time").split("\n")
print("tree batch001 files",len([t for t in tree if t]),"bytes",sum(int(t.split()[3]) for t in tree if t))
for c in ("532ca3f11d1d622077ecdf807ccf8efd54bab6f3","006b29e3c7948c1b366dc2abd825b51cedf51990"): print(c[:7],g("cat-file","-t",c).strip())
