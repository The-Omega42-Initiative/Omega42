import subprocess,json,csv
from pathlib import Path
def md(f):
 return subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none',f],text=True).replace('<table','<div class="wide"><table').replace('</table>','</table></div>')
css="""*{box-sizing:border-box}body{margin:0;background:#f8f6ed;color:#152f42;font:18px/1.6 Georgia,serif}main,header{max-width:950px;margin:auto;padding:2em 5%}header{font:700 13px system-ui;letter-spacing:.15em;border-bottom:2px solid #b68122;display:flex;justify-content:space-between}a{color:#00695e}h1{font:normal clamp(2.5rem,6vw,4.6rem)/1.05 Georgia;letter-spacing:-.05em;margin:.2em 0 .6em}h2{font:650 1.42em/1.25 system-ui;margin-top:2em;color:#0b6960}blockquote{border-left:4px solid #b68122;margin:1em 0;padding:.4em 1.2em;background:#fffdf6}table{border-collapse:collapse;width:100%;font:15px/1.45 system-ui}.wide{overflow:auto}td,th{padding:10px;border-bottom:1px solid #c0cfc6;min-width:87px;vertical-align:top}th{color:white;background:#103849}tr:nth-child(even){background:#fffdf5}input,select,button{max-width:100%;background:white;border:1px solid #7899a0;font:16px system-ui;border-radius:6px;margin:4px 0;padding:.6em}button{background:#114356;color:white;cursor:pointer}article{border-top:1px solid #bfd3cb;padding:1em 0}article p{margin:.4em 0}small,summary,nav{font:14px/1.45 system-ui}summary{cursor:pointer;color:#09625a}small{color:#4c626b}nav{display:flex;gap:1em;flex-wrap:wrap;margin-bottom:2em}#count{display:block;padding:1em 0}#filters{position:sticky;top:0;background:#f8f6ed;padding:5px 0}details{overflow-wrap:anywhere}@media print{#inventory,nav,header a{display:none}body{font-size:11pt}h2{break-after:avoid}th{color:black}main{padding:0}}"""
def save(n,title,text):
 Path('/mnt/data/Omega42-'+n+'.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+css+'</style><header>Ω42 · '+title.upper()+' <span>02 JAN 2027</span></header><main>'+text+'</main></html>')
save('One-Mark','Philosophy',md('philosophy.md'))
data=list(csv.reader(open('inventory.csv')))[1:]
data.sort(key=lambda r:(r[5]!='Manual note',r[0],r[3]))
extra="""<section id="inventory"><h2>Search the article inventory</h2><p>Start with the editorial notes or choose all records. A text signal is a lead for inspection. A matched excerpt may already contain an appropriate qualification.</p>
<div id="filters"><input id="q" placeholder="Title, topic or paper ID" aria-label="Search"><select id="group" aria-label="Group"><option value="">All groups</option><option>Page</option><option>Companion</option><option>Paper</option><option>Library</option><option>Download</option></select> <select id="mode" aria-label="Review type"><option>Manual note</option><option value="">All records</option><option>Screen</option></select> <button id="reset">Show all</button></div><strong id="count" aria-live="polite"></strong><div id="list"></div><button id="more">Show more</button></section>
<script>
const data=REPLACE,el=id=>document.getElementById(id);
let limit=30;
function add(tag,txt,parent){let n=document.createElement(tag);n.textContent=txt;parent.append(n);return n}
function draw(){
 const hits=data.filter(r=>(!el('group').value||r[0]===el('group').value)&&(!el('mode').value||r[5]===el('mode').value)&&r.join(' ').toLowerCase().includes(el('q').value.toLowerCase()));
 el('count').textContent=hits.length+' matches · '+Math.min(limit,hits.length)+' shown';
 el('list').replaceChildren();
 for(const r of hits.slice(0,limit)){
 let a=add('article','',el('list'));add('small',[r[0],r[1],r[4],r[5]].filter(Boolean).join(' · '),a);let h=add('p','',a);
 let link=add('a',r[2]||r[3],h);link.href=(r[0]==='Library'?'https://github.com/The-Omega42-Initiative/Omega42/blob/24bd1942a22f704c19829b86d79d7a347726510a/':'https://the-omega42-initiative.github.io/Omega42/')+r[3].split('/').map(encodeURIComponent).join('/');
 add('p',r[8],a);let d=add('details','',a);add('summary','Source and screening evidence',d);add('small',r[3]+' · '+r[7],d);add('p',r[9],d);add('small','SHA-256 '+r[11],d);
 }
 el('more').hidden=hits.length<=limit;
}
for(const k of ['q','group','mode'])el(k).oninput=()=>{limit=30;draw()};
el('more').onclick=()=>{limit+=30;draw()};el('reset').onclick=()=>{for(const k of ['q','group','mode'])el(k).value='';limit=30;draw()};draw();
</script>""".replace('REPLACE',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))
s=md('Report.md').replace('<h2 id="stage-two-','<span id="trial"></span><h2 id="stage-two-')
save('Audit-and-Trial','Audit and trial','<nav><a href="#trial">Trial results</a><a href="#inventory">Search 1,076 records</a></nav>'+s+extra)
