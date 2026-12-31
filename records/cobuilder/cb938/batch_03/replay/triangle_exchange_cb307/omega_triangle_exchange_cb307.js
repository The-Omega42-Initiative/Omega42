// CB-307 — triangle exchange verification
const {core}=require("./omega_universal_core_cb307.js");
function research(core){
 let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
 for(let m of [3,9,27,81]){let r=core(m);for(let x=0;x<r.q;x++){ck(r.inversePhi(r.phi(x))===x,"native inverse");ck(r.norm(r.phi(x))===(m-r.norm(x))%m,"norm sign");ck(r.charge(r.phi(r.phi(x)))===r.charge(x),"charge")}}
 const r=core(3),pairs=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)pairs.push([i,j]);const edge=(i,j)=>1<<pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
 let graphs=new Map(),proposals=[],tris=[];
 for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++){tris.push(edge(i,j)|edge(i,k)|edge(j,k));for(let l=k+1;l<6;l++){let match=[edge(i,j)|edge(k,l),edge(i,k)|edge(j,l),edge(i,l)|edge(j,k)];for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)proposals.push({a:match[a],b:match[b],donors:[i,j]})}}
 const countT=g=>tris.filter(t=>(g&t)===t).length;
 for(let g=0;g<32768;g++){let deg=Array(6).fill(0);pairs.forEach(([i,j],k)=>{if(g>>k&1){deg[i]++;deg[j]++}});if(deg.every(x=>x===3))graphs.set(g,countT(g))}
 let graphCounts={};for(let T of graphs.values())graphCounts[T]=(graphCounts[T]||0)+1;ck(graphCounts[0]===10&&graphCounts[2]===60&&graphs.size===70,"graph census");
 function proposal(g,p){let a=g&p.a,b=g&p.b;return (a===p.a&&b===0)||(b===p.b&&a===0)?g^p.a^p.b:g}
 function gate(g,v,p){let h=proposal(g,p);if(g===h)return [g,v];let d=graphs.get(h)-graphs.get(g);if(d===0)return [h,v];let c=d>0?1:0;if(!p.donors.every(i=>r.unit(v[i])&&r.charge(v[i])===c))return [g,v];let w=v.slice();for(let i of p.donors)w[i]=d>0?r.inversePhi(w[i]):r.phi(w[i]);return [h,w]}
 const E=(g,v)=>graphs.get(g)+v.reduce((s,x)=>s+r.charge(x),0);
 let types={},accept={};for(let g of graphs.keys())for(let p of proposals){let h=proposal(g,p),d=graphs.get(h)-graphs.get(g);ck(graphs.has(h)&&proposal(h,p)===g,"graph involution");let delta=tris.filter(t=>t&(p.a|p.b)).reduce((s,t)=>s+ +( (h&t)===t)- +((g&t)===t),0);ck(delta===d,"local triangle difference");if(h!==g)types[d]=(types[d]||0)+1;
 for(let a=0;a<9;a++)for(let b=0;b<9;b++){let v=Array(6).fill(0);v[p.donors[0]]=a;v[p.donors[1]]=b;let [j,w]=gate(g,v,p),[k,u]=gate(j,w,p);ck(k===g&&u.every((x,i)=>x===v[i]),"gate inverse");ck(E(g,v)===E(j,w),"conserved");if(j!==g)accept[d]=(accept[d]||0)+1}}
 const binom=(n,k)=>{if(k<0||k>n)return 0;let v=1;for(let i=1;i<=k;i++)v=v*(n-i+1)/i;return v};
 const sector=Array.from({length:9},(_,e)=>{let f=k=>k<0||k>6?0:binom(6,k)*4**k*5**(6-k),a=10*f(e),b=60*f(e-2);return {e,bipartite:a,prism:b,total:a+b,prismFraction:b/(a+b)}});
 ck(sector.reduce((s,x)=>s+x.total,0)===70*9**6,"state census");
 let seed=307,rnd=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n},gs=[...graphs.keys()],trials=[];
 function step(g,v){let w=v.map(x=>r.phi(r.phi(x)));for(let p of proposals)[g,w]=gate(g,w,p);return [g,w]}
 function back(g,v){let w=v;for(let p of proposals.slice().reverse())[g,w]=gate(g,w,p);return [g,w.map(x=>r.inversePhi(r.inversePhi(x)))]}
 for(let i=0;i<16;i++){let g=gs[rnd(70)],v=Array.from({length:6},()=>rnd(9)),e=E(g,v),changes=0,triangleChanges=0;for(let t=0;t<1000;t++){let [h,w]=step(g,v),[j,u]=back(h,w);ck(j===g&&u.every((x,k)=>x===v[k]),"sweep inverse");ck(E(h,w)===e,"sweep conservation");changes+=+(g!==h);triangleChanges+=+(graphs.get(g)!==graphs.get(h));g=h;v=w}trials.push({e,changes,triangleChanges})}
 return {checks,graphCounts,proposals:proposals.length,types,accept,sector,trials,total:70*9**6};
}
console.log(JSON.stringify(research(core),null,2));
