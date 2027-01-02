// The relay of P0125 (ChatGPT), as in its offline edition.
(function(){
const get=id=>document.getElementById('relay-'+id);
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
})();
// A link to a paper opens it.
(function(){
 function open(){var d=document.getElementById(location.hash.slice(1));while(d&&d.tagName!=='DETAILS')d=d.parentElement;if(d&&!d.open){d.open=true;d.scrollIntoView();}}
 window.addEventListener('hashchange',open);open();
})();
