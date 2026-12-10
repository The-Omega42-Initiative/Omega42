// CB-314 — joint-state symmetry, rank exchange and observation
function hidden(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const pairs=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)pairs.push([i,j]);const edge=(a,b)=>1<<pairs.findIndex(([i,j])=>i===Math.min(a,b)&&j===Math.max(a,b));const G=pairs.reduce((g,[i,j])=>g|(i<3&&j>=3?edge(i,j):0),0);
const cubic=[];for(let g=0;g<32768;g++){let d=Array(6).fill(0);pairs.forEach(([i,j],k)=>{if(g>>k&1){d[i]++;d[j]++}});if(d.every(x=>x===3))cubic.push(g)}
const relabel=(g,p)=>pairs.reduce((h,[i,j],k)=>h|(g>>k&1?edge(p[i],p[j]):0),0);
let perms=[];function gen(a,b){if(!b.length){perms.push(a);return}for(let i=0;i<b.length;i++)gen([...a,b[i]],b.filter((_,j)=>j!==i))}gen([],Array.from({length:6},(_,i)=>i));
const aut=perms.filter(p=>relabel(G,p)===G),tri=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)tri.push({v:[i,j,k],mask:edge(i,j)|edge(i,k)|edge(j,k)});
const prisms=cubic.filter(g=>tri.some(t=>(g&t.mask)===t.mask)),prismSet=new Set(prisms);
ck(aut.length===72&&prisms.length===60,"graph census");
const enc=(a,b)=>(a%9+9)%9+9*((b%9+9)%9),mul=(x,y)=>{let a=x%9,b=x/9|0,c=y%9,d=y/9|0;return enc(a*c+b*d,a*d+b*c+b*d)},norm=x=>((x%9*x%9+(x%9)*(x/9|0)-(x/9|0)**2)%3+3)%3;
const phi=x=>mul(x,9),inv=x=>mul(x,17),charge=x=>+(norm(x)===2),tag=x=>charge(x)?inv(x):x;
const lifts=[9,12,15,36,39,42,63,66,69];
const partition=new Map();for(let g of cubic){if(prismSet.has(g)){let a=tri.filter(t=>(g&t.mask)===t.mask).map(t=>t.v);ck(a.length===2,"prism triangles");partition.set(g,a)}else{let b=pairs.filter(([i,j])=>i===0&&(g&edge(i,j))).map(p=>p[1]);partition.set(g,[[0,1,2,3,4,5].filter(i=>!b.includes(i)),b])}}
function gate(g,x){if(x.some(v=>norm(v)===0))return [g,x];let [a,b]=partition.get(g).map(v=>v.slice().sort((i,j)=>tag(x[i])-tag(x[j])));if([a,b].some(v=>new Set(v.map(i=>tag(x[i]))).size!==3))return [g,x];let bip=0,prism=0;for(let i=0;i<3;i++){for(let j=0;j<3;j++)bip|=edge(a[i],b[j]);for(let j=i+1;j<3;j++)prism|=edge(a[i],a[j])|edge(b[i],b[j]);prism|=edge(a[i],b[i])}if(g!==bip&&g!==prism)return [g,x];let d=g===bip?1:0;if(![a[0],b[0]].every(i=>charge(x[i])===d))return [g,x];let y=x.slice();for(let i of [a[0],b[0]])y[i]=d?inv(y[i]):phi(y[i]);return [d?prism:bip,y]}
let cache=new Map(),rows=Array.from({length:7},(_,d)=>({d,states:0,possible:0,allDistinct:0})),witness=null,switched=0,outputs=new Map();
const T=g=>prismSet.has(g)?2:0;
for(let s=0;s<9**6;s++){let x=Array.from({length:6},(_,i)=>Math.floor(s/9**i)%9),u=[...new Set(x)],key=x.map(a=>u.indexOf(a)).join("");let h=cache.get(key);if(!h){let stab=aut.filter(p=>p.every((j,i)=>x[i]===x[j])),fixed=prisms.filter(g=>stab.every(p=>relabel(g,p)===g));h={stab:stab.length,fixed};cache.set(key,h)}let possible=h.fixed.length>0,within=new Set(x.slice(0,3)).size===3&&new Set(x.slice(3)).size===3;ck(possible===within,"criterion");let r=rows[u.length];r.states++;r.possible+=+possible;r.allDistinct+=+(u.length===6);
let v=x.map(i=>lifts[i]),[g,y]=gate(G,v),[j,z]=gate(g,y);ck(j===G&&z.every((a,i)=>a===v[i]),"inverse");ck(T(g)+y.reduce((a,b)=>a+charge(b),0)===6,"conservation");ck(y.every((a,i)=>tag(a)===tag(v[i])),"tag");ck((g!==G)===possible,"realization");switched+=+(g!==G);
let obs=g+":"+y.map(charge).join("");outputs.set(obs,(outputs.get(obs)||0)+1);
if(possible&&u.length===3&&!witness)witness={x,v,y,g,stabilizer:h.stab,fixedPrisms:h.fixed};
if(s%101===0){let p=perms[(s/101|0)%720],w=[];v.forEach((a,i)=>w[p[i]]=a);let [k,t]=gate(relabel(G,p),w),yy=[];y.forEach((a,i)=>yy[p[i]]=a);ck(k===relabel(g,p)&&t.every((a,i)=>a===yy[i]),"covariance")}}
let H=0;for(let n of outputs.values()){let p=n/9**6;H-=p*Math.log2(p)}return {checks,rows,patterns:cache.size,witness,possible:rows.reduce((s,x)=>s+x.possible,0),switched,outputCount:outputs.size,outputHistogram:[...outputs].map(([output,count])=>({output,count})),priorBits:Math.log2(9**6),observableInformationBits:H,residualBits:Math.log2(9**6)-H};
}
console.log(JSON.stringify(hidden(),null,2));
