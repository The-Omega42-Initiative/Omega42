import subprocess,pathlib
from pathlib import Path
s=subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none','Paper.md'],text=True)
page="""<!doctype html><html lang="en"><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>The bit between us · Ω42</title>
<style>
body{margin:0;color:#142f45;background:#faf8f0;font:19px/1.6 Georgia,serif}
main{max-width:760px;margin:auto;padding:32px 5vw 90px}header{border-bottom:2px solid #bd8429;color:#166058;font:700 13px system-ui;letter-spacing:.16em;padding-bottom:14px}
h1{font-size:clamp(40px,8vw,78px);letter-spacing:-.05em;line-height:1;margin:.7em 0 .18em}
h1+p{font-size:1.4em;color:#18695e;margin-top:0}
h2{font:650 1.5em/1.2 system-ui;letter-spacing:-.03em;margin:1.8em 0 .6em}
blockquote{border-left:4px solid #c49937;padding:1px 20px;background:#f3eddc;margin:1em 0}
table{border-collapse:collapse;width:100%;font:15px/1.45 system-ui}th,td{padding:9px;border-bottom:1px solid #b4c9c7}th{background:#133749;color:white}tr:nth-child(even){background:#e9f1eb}
section{background:#0a2d40;color:#fff;padding:24px;border-radius:14px;margin:32px 0;font:16px/1.5 system-ui}button{font:inherit;color:inherit;border:1px solid #9bd0c4;border-radius:8px;background:transparent;padding:9px 14px;margin:5px 4px 6px 0;cursor:pointer}button[aria-pressed=true]{background:#ffdb90;color:#102f40}output{display:block;min-height:3em;margin-top:12px}section b{color:#ffdb90}.scroll{overflow:auto} @media print{section{display:none}body{font-size:11pt}main{padding:0}h2{break-after:avoid}table{break-inside:avoid}th{color:#123}}@media(max-width:550px){td,th{padding:5px;font-size:13px}body{font-size:17px}}
</style><main><header>Ω42 &nbsp; / &nbsp; OBSERVERS &nbsp; · &nbsp; 03</header>"""
demo="""<section><b>Try the relay with the first row</b><p>Choose a viewpoint. Then reveal the relay’s answer. The display counts only the four rows above.</p><button id="even">Even shutter</button><button id="odd">Odd shutter</button><button id="none">Relay alone</button><br><button id="bit">Reveal the bit</button><output id="out" aria-live="polite"></output></section>
<script>
const get=id=>document.getElementById(id);
let view=0,show=false;
const rows=[[2,5,1],[2,5,8],[7,4,8],[7,4,1]].map(([a,b,u])=>{
 let tracks=['',''],start='('+a+', '+b+'), u = '+u;
 for(let t=0;t<8;t++){tracks[t%2]+=a;[a,b]=[u*b%9,u*(a+b)%9]}
 const sign=s=>s>[...s].map(i=>(9-i)%9).join('');
 return {tracks,start,bit:sign(tracks[0])^sign(tracks[1])};
});
const ids=['even','odd','none'];
function draw(){
 ids.forEach((x,i)=>get(x).setAttribute('aria-pressed',String(i===view)));
 get('bit').textContent=show?'Hide the bit':'Reveal the bit';
 const valid=rows.filter(r=>(view===2||r.tracks[view]===rows[0].tracks[view])&&(!show||r.bit===rows[0].bit));
 get('out').textContent=(view===2?'No private report':rows[0].tracks[view].split('').join('  '))+(show?' · Bit 1, opposite':'')+' · '+valid.length+' possible '+(valid.length===1?'row':'rows')+' — '+valid.map(r=>r.start).join(' or ');
}
ids.forEach((x,i)=>get(x).onclick=()=>{view=i;show=false;draw()});
get('bit').onclick=()=>{show=!show;draw()};draw();
</script>"""
s=s.replace('<table','<div class="scroll"><table').replace('</table>','</table></div>')
i=s.index('<h2',s.index('</table>'))
Path('Omega42-The-Bit-Between-Us.html').write_text(page+s[:i]+demo+s[i:]+'</main></html>')
