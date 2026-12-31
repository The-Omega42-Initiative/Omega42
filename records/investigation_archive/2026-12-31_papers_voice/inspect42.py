from pathlib import Path
from lxml import html
import re,json,collections,hashlib,csv
def words(e):return ' '.join(e.text_content().split())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
hedge=r'\b(?:may|might|could|appears?|perhaps|seems?|tentative|possibly|probably|arguably|suggests?|apparently|potentially|presumably)\b'
defense=r'\b(?:not (?:a|an|the|evidence|yet|proof|claim|established|empirical)|does not|do not|no claim|cannot|caution|only a|no evidence|doesn.t)\b'
def run():
 out=[];pages=[];reg=json.load(open('records/papers/register.json'))['papers']
 rows=[]
 for r in reg:
  p=Path('records/papers',r['path']);s=p.read_text()
  rows.append([r['id'],r['version'],r['status'],r['path'],sha(p),len(s),r['title']])
 with open('papers.csv','w') as f:
  w=csv.writer(f);w.writerow(['id','version','status','source','sha256','characters','title']);w.writerows(rows)
 for p in sorted(Path('web').rglob('*.html')):
  x=html.fromstring(p.read_text())
  for t in x.xpath('//script|//style|//nav|//footer|//template|//noscript'):t.drop_tree()
  root=(x.xpath('//main') or x.xpath('//body') or [x])[0];s=words(root)
  k=p.relative_to('web').as_posix();z=collections.Counter()
  for t in root.xpath('.//p|.//li[not(.//p)]|.//td[not(.//p)]|.//h2|.//h3|.//dd[not(.//p)]'):
   for line in re.split(r'(?<=[.?!])\s+(?=[A-ZΩ0-9])',words(t)):
    a,b=[int(bool(re.search(pat,line,re.I))) for pat in (hedge,defense)]
    if a or b:z['h']+=a;z['d']+=b
    out.append((k,a,b,line))
  pages.append([k,sha(p),len(s),z['h'],z['d'],' | '.join(words(e) for e in x.xpath('//h1'))[:160]])
 with open('pages.csv','w') as f:
  w=csv.writer(f);w.writerow(['path','sha256','main_characters','modal_flags','qualification_flags','h1']);w.writerows(pages)
 json.dump(out,open('lines.json','w'))
 print(len(rows),len(pages),len(out),sum(x[1] for x in out),sum(x[2] for x in out))
if __name__=='__main__':run()
