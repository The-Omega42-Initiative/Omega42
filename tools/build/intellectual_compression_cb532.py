"""Read-only exact-line redundancy census. No deletion or semantic compression."""
import json,hashlib,sys
from pathlib import Path
paths=["ai/Omega42_Navigator_Pack.md","ai/Omega42_Companion_Compact.md","ai/Omega42_TOME_Discovery_Research_Pack.md"]
seen=set()
rows=[]
for name in paths:
    data=Path(name).read_bytes()
    s=data.decode("utf-8")
    count=dup=0
    for line in s.split("\n"):
        if len(line.strip())<80: continue
        count+=1
        if line in seen: dup+=len(line)
        seen.add(line)
    rows.append(dict(path=name,sha256=hashlib.sha256(data).hexdigest(),characters=len(s),long_lines=count,duplicate_characters=dup))
print(json.dumps(rows,indent=2))
