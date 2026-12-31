// CB-295: independent finite reversible geometry census. Run node omega_geometry_interaction_cb295.js
function experiment(){
let checks=0;const ck=(v,m)=>{if(!v)throw Error(m);checks++};
const ring=m=>{const q=m*m;return {q,add:(x,y)=>((x%m+y%m)%m)+m*((Math.floor(x/m)+Math.floor(y/m))%m),mul:(x,y)=>{let a=x%m,b=Math.floor(x/m),c=y%m,d=Math.floor(y/m);return (a*c+b*d)%m+m*((a*d+b*c+b*d)%m)}}};
function census(m,n,slots,mode="native",seed=0){
 const {q,add,mul}=ring(m), Q=q**n,total=Q*Q; const powers=Array.from({length:n},(_,i)=>q**i);
 const d=Array.from({length:Q},(_,v)=>powers.map(p=>Math.floor(v/p)%q));const tab=Array.from({length:q},()=>new Uint16Array(q));
 let s=seed;for(let i=0;i<q;i++)for(let j=i;j<q;j++){s=(Math.imul(1664525,s)+1013904223)>>>0;tab[i][j]=tab[j][i]=s%q}
 const force=d.map(v=>v.map((x,i)=>{if(mode==="quad")return mul(x,x);if(mode==="linear")return x;if(mode==="cube")return mul(mul(x,x),x);if(mode==="none")return x;let [j,k]=slots[i];return add(x,mode==="random"?tab[v[j]][v[k]]:mul(v[j],v[k]));}));
 const next=new Int32Array(total), seen=new Uint8Array(total);
 for(let p=0;p<Q;p++)for(let c=0;c<Q;c++){let z=0;for(let i=0;i<n;i++)z+=powers[i]*add(d[p][i],force[c][i]);let j=c*Q+z;next[p*Q+c]=j;seen[j]++}
 ck(seen.every(x=>x===1),"bijection");seen.fill(0);let hist={},cy=0,long=0,mass=0;for(let i=0;i<total;i++){if(seen[i])continue;let j=i,k=0;do{ck(!seen[j],"cycle");seen[j]=1;j=next[j];k++}while(j!==i);hist[k]=(hist[k]||0)+1;cy++;long=Math.max(long,k);mass+=k}
 ck(mass===total,"coverage");return {states:total,cycles:cy,longest:long,period42:hist[42]||0,hist};
}
let out={};for(let m of [3,9,27])out["quad"+m]=census(m,1,null,"quad");
out.linear9=census(9,1,null,"linear");out.cube9=census(9,1,null,"cube");
out.uncoupled2=census(3,2,null,"none");out.ring2=census(3,2,[[1,1],[0,0]]);
const triangle=[[1,2],[0,2],[0,1]],path=[[1,1],[0,2],[1,1]],directed=[[1,1],[2,2],[0,0]];
out.triangle=census(3,3,triangle);out.path=census(3,3,path);out.directed=census(3,3,directed);
for(let seed of [1,2,3])out["null"+seed]=census(3,3,triangle,"random",seed);
ck(out.quad3.longest===18&&out.quad9.cycles===291&&out.quad9.longest===54&&out.quad27.longest===126,"Claude quadratic");
ck(out.ring2.longest===2096&&out.ring2.cycles===33&&out.triangle.longest===13722&&out.triangle.cycles===411,"Claude ring");
ck(out.linear9.longest===24&&out.cube9.longest===8&&out.uncoupled2.longest===8,"controls");
let R=ring(9);let N=x=>{let a=x%9,b=Math.floor(x/9);return ((a*a+a*b-b*b)%9+9)%9};let charge=x=>N(x)**2%9;let witness=null;for(let x=0;x<81&&!witness;x++)for(let y=0;y<81&&!witness;y++){let z=R.add(x,R.mul(y,y));if(charge(x)&&charge(y)&&charge(z)&&charge(x)*charge(y)%9!==charge(y)*charge(z)%9)witness={x:[x%9,Math.floor(x/9)],y:[y%9,Math.floor(y/9)],z:[z%9,Math.floor(z/9)],before:charge(x)*charge(y)%9,after:charge(y)*charge(z)%9};}ck(witness!==null,"charge counterexample");
return {checks,out,witness};
}
console.log(JSON.stringify(experiment(),null,2));
