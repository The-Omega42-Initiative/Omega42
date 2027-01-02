from policy import policies
import json,subprocess
from pathlib import Path
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Ω42 · The Geometry of Knowledge and Ignorance</title>
<style>
*{box-sizing:border-box}body{background:#f7f4eb;color:#162f3b;margin:0;font:19px/1.58 Georgia,serif}article,header{max-width:860px;margin:auto;padding:3vw 5vw}header{padding-top:36px}h1{font-size:clamp(36px,6vw,62px);line-height:1.04;letter-spacing:-.04em}h2{font:650 1.3em system-ui;color:#14645e;margin-top:2em}section{padding:24px;border-radius:18px;background:#102e3c;color:#fbf6e9}small,label,button,select,#status,#count{font:550 15px/1.45 system-ui}small{color:#14645e;letter-spacing:.08em}select,button{border:0;padding:11px;border-radius:7px;background:#e4f4ef;color:#102e3c;margin:5px 4px 5px 0;max-width:100%}button{cursor:pointer;background:#ffd381}button:disabled{opacity:.65}#grid{display:grid;grid-template-columns:repeat(12,1fr);gap:4px;margin:20px 0}.tile{background:#214757;text-align:center;border-radius:5px;padding:5px 0;font:600 23px system-ui}.tile span{display:block;color:#aaced2;font:13px system-ui}.next{outline:2px solid #ffd381}.seen{background:#126d62}#count{color:#a4e8d6;margin:10px 0}table{border-collapse:collapse;width:100%;font:15px/1.5 system-ui}td,th{border-bottom:1px solid #bdd0c8;text-align:left;padding:9px 4px}th{color:#14645e}.wrap{overflow:auto}a{color:#14645e}@media(max-width:620px){#grid{grid-template-columns:repeat(6,1fr)}section{padding:16px}}@media print{header{display:none}body{font-size:11pt}}
</style><header><small>Ω42 &nbsp; / &nbsp; OBSERVER LAB &nbsp; · &nbsp; 02 JAN 2027</small>
<h1>How many looks do you need?</h1>
<p>A hidden Fibonacci history is waiting. Try three ways of reading the same twelve ticks. Each look eliminates every history that disagrees. Change methods to replay the same history.</p>
<section><label for="mode">Choose access</label><br><select id="mode"><option value="2">Watch live · up to 6</option><option value="1">Revisit the archive · up to 5</option><option value="0">Fixed schedule · up to 8</option></select>
<div id="grid"></div><div id="count" aria-live="polite"></div><p id="status"></p><button id="go">Read next mark</button><button id="new">Another history</button><button id="reset">Replay</button></section>
<p>The gold border marks the next observation. Green marks were seen. At the end, the remaining digits follow by deduction. A history can have several underlying explanations.</p><a href="#study">Read the paper and proof ↓</a></header>
<script>
const [words,archive,live]=DATA;
const el=id=>document.getElementById(id), fixed=[0,1,2,3,5,7,9,11];
let id=1351, seen, choices,node,mode,next;
function start(){mode=+el('mode').value;node=[null,archive,live][mode];seen=[];choices=words.map((w,i)=>i);paint()}
function paint(){
 let done=choices.length===1;
 next=done?-1:mode?node[0]:fixed[seen.length];
 el('grid').innerHTML=words[id].map((x,i)=>'<div class="tile '+(seen.includes(i)?'seen':i===next?'next':'')+'"><span>'+i+'</span>'+(seen.includes(i)||done?x:'·')+'</div>').join('');
 el('count').textContent=choices.length.toLocaleString('en')+' of 2,081 histories remain · '+seen.length+' looks';
 el('status').textContent=(done?'History identified. ':'Next tick '+next+'. ')+(seen.length?'Observed ticks in order — '+seen.join(', '):'Tick numbers appear above the marks.');
 el('go').disabled=done;el('go').textContent=done?'Complete':'Read tick '+next
}
function step(){let digit=words[id][next];seen.push(next);choices=choices.filter(i=>words[i][next]===digit);if(mode)node=node[1][digit];paint()}
el('mode').onchange=el('reset').onclick=start;el('go').onclick=step;el('new').onclick=()=>{id=(id+853)%words.length;start()};start();
</script><article id="study">""".replace('DATA',json.dumps(policies(),separators=(',',':')))
s=subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none','Paper.md'],text=True)
Path('/mnt/data/Omega42-Knowledge-and-Ignorance.html').write_text(html+s.replace('<table','<div class="wrap"><table').replace('</table>','</table></div>')+'</article></html>')
