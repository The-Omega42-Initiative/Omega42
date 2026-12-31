// CB599 ChatGPT. Run node records/instruments/preservation/omega_fusion_cb599.js from repository root.
const o=require(require('path').resolve('records/construct/seed_offsets.json'));
const mod=x=>(x%9+9)%9,key=v=>v.join(","),add=(a,b)=>a.map((x,i)=>mod(x+b[i])),scale=(a,n)=>a.map(x=>mod(n*x));
let M=new Map([[key([0,0,0,0,0,0]),[0,0,0,0,0,0]]]);
for(let v of Object.values(o)){let next=new Map;for(let a of M.values())for(let n=0;n<9;n++){let b=add(a,scale(v,n));next.set(key(b),b)}M=next}
const H=new Map([...M.values()].map(v=>[key(scale(v,3)),scale(v,3)]));
const cos=v=>[...H.values()].map(h=>key(add(v,h))).sort()[0];
const Q=new Map([...M.values()].map(v=>[cos(v),v]));
const zero=cos([0,0,0,0,0,0]),lines=new Map;
for(let v of Q.values()){if(cos(v)===zero)continue;let l=[zero,cos(v),cos(scale(v,2))].sort().join(";");lines.set(l,v)}
let hist={};for(let v of lines.values()){const qkey=a=>[0,1,2].map(n=>cos(add(a,scale(v,n)))).sort()[0];let distinct=new Set(Object.values(o).map(qkey)).size;hist[distinct]=(hist[distinct]||0)+1}
const lift={};for(let m of [3,9,18,19,27]){let v=Object.values(o).map(a=>a.map(x=>(x%m+m)%m).join(","));lift[m]=new Set(v).size}
console.log({M:M.size,H:H.size,Q:Q.size,lines:lines.size,hist,lift,offsetQ:new Set(Object.values(o).map(cos)).size});
if(M.size!==729||H.size!==9||Q.size!==81||lines.size!==40||hist[7]!==4||hist[9]!==16||hist[11]!==20||lift[27]!==26)throw Error('regression');
