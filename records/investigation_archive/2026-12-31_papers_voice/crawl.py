import subprocess,concurrent.futures as cf,json,re,sys
from lxml import html
from pathlib import Path
from urllib.parse import urljoin,urlsplit,unquote
base='https://the-omega42-initiative.github.io/Omega42/'
def links(k,x):
 for l in x.xpath('//a[@href]/@href'):
  u=urlsplit(urljoin(base+k,l))
  if u.hostname==urlsplit(base).hostname and u.path.startswith('/Omega42/'):
   t=u.path[9:] or 'index.html'
   if re.fullmatch(r'[\w./-]+\.html',t) and '..' not in t:yield t,unquote(u.fragment)
def get(k):
 p=Path('web')/k;p.parent.mkdir(exist_ok=True,parents=True)
 if not p.exists():
  r=subprocess.run(['curl','-fsSL','--retry','1','--max-time','22',base+k,'-o',str(p)],capture_output=True)
  if r.returncode:return k,None
 try:
  x=html.fromstring(p.read_bytes().decode('utf8'))
  if not x.xpath('//title'):return k,None
  return k,dict(links=list(links(k,x)),ids=x.xpath('//@id'))
 except Exception:return k,None
if __name__=='__main__':
 seen={};todo={'index.html'}
 with cf.ThreadPoolExecutor(10) as pool:
  while todo:
   for k,v in pool.map(get,sorted(todo)):seen[k]=v
   todo={l for v in seen.values() if v for l,f in v['links']}-seen.keys()
   print(len(seen),len(todo),sum(not x for x in seen.values()),flush=True)
   Path('crawl.json').write_text(json.dumps(seen))
