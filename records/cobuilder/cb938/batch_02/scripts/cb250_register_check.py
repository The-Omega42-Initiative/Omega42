# Independent audit of the frontier register vs research area slugs at pinned main 7d9806c6 (read via git show).
import json, subprocess
def show(p): return subprocess.run(['git','-C','/home/claude/omega42','show','7d9806c6:'+p],capture_output=True,text=True).stdout
areas=json.loads(show('research/areas.json'))
items=areas if isinstance(areas,list) else areas.get('areas',areas)
slugs=[a['slug'] if isinstance(a,dict) else a for a in (items if isinstance(items,list) else list(items.keys()))]
reg=json.loads(show('records/frontier/register.json'))
entries=reg if isinstance(reg,list) else reg.get('entries',reg.get('discoveries',[]))
print('area slugs',len(slugs))
print('register entries',len(entries),[(e.get('id'),e.get('date'),e.get('areas')) for e in entries])
labels=sorted({a for e in entries for a in e.get('areas',[])}); print('labels',labels)
print('exact area/slug matches',sum(any(a in slugs for a in e.get('areas',[])) for e in entries),'entries dated 2026-12-09',sum(str(e.get('date')).startswith('2026-12-09') for e in entries))
