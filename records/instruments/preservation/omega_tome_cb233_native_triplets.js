// CB-233: native observation-sector complex structure and Z3 gauge frustration.
function native(){
 let checks=0;function ck(x){if(!x)throw Error("native "+(checks+1))}
 function check(x){ck(x);checks++}
 const mod=(x,q=3)=>(x%q+q)%q,dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),sum=a=>a.reduce((s,x)=>s+x,0),S=(u,a=1)=>u.map((_,i)=>u[mod(i-a,u.length)]),J=u=>S(u).map((v,i)=>(v-S(u,-1)[i])/Math.sqrt(3)),N=u=>u.map((_,i)=>u[mod(-i,u.length)]);
 const layers=[];
 for(let h=1;h<=4;h++){let q=3**h,step=q/3,apply=u=>S(u,step).map((v,i)=>(v-S(u,-step)[i])/Math.sqrt(3));let max=0;
 for(let j=0;j<q;j++){let u=Array.from({length:q},(_,i)=>+(i===j)-(i%step===j%step?1/3:0)),v=apply(u),w=apply(v),z=apply(N(u)),n=N(v);for(let i=0;i<q;i++){max=Math.max(max,Math.abs(w[i]+u[i]),Math.abs(z[i]+n[i]));check(Math.abs(w[i]+u[i])<1e-12&&Math.abs(z[i]+n[i])<1e-12)}check(Math.abs(dot(u,v))<1e-12&&Math.abs(dot(u,u)-dot(v,v))<1e-12)}
 layers.push({h,q,realRank:2*step,complexRank:step,maxError:max})}
 // native A on 9 states, mean-zero eigenspace +1 and -1 exactly dimension 1 each; constant and alternating on 8 cycle
 let X=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]),perm=X.map(([a,b])=>3*b+mod(a+b)),orbit=[],i=1;do{orbit.push(i);i=perm[i]}while(i!==1&&orbit.length<9);check(orbit.length===8&&perm[0]===0);
 let plus=X.map((_,i)=>i===0?-8:1),minus=Array(9).fill(0);orbit.forEach((v,j)=>minus[v]=(-1)**j);check(sum(plus)===0&&sum(minus)===0&&perm.every((v,i)=>plus[v]===plus[i]&&minus[v]===-minus[i]));
 // enumerate exact triplet interactions
 let vec=[];for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){let c=-a-b;if(Math.abs(c)<=2&&(a||b))vec.push([a,b,c])}
 const cost=(u,v,a)=>{let w=S(u,a);return dot(v.map((x,i)=>x-w[i]),v.map((x,i)=>x-w[i]))/2}
 function best(u,v){let cs=[0,1,2].map(a=>cost(u,v,a));let m=Math.min(...cs);return cs.map((c,i)=>c===m?i:-1).filter(i=>i>=0)}
 let candidates=0,example=null;outer:for(let a of vec)for(let b of vec)for(let c of vec)for(let d of vec){let vs=[a,b,c,d],bs=vs.map((u,i)=>best(u,vs[(i+1)%4]));if(bs.every(x=>x.length===1)){candidates++;let f=mod(sum(bs.map(x=>x[0])));if(f){example={vs,bs:bs.map(x=>x[0]),flux:f};break outer}}}
 check(example!==null);
 const {vs,bs,flux}=example;let results=[];
 for(let penalty=0;penalty<=10;penalty++){let min=Infinity,sol=[];for(let i=0;i<81;i++){let a=Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3),f=mod(sum(a)),energy=sum(a.map((v,j)=>cost(vs[j],vs[(j+1)%4],v)))+(f===0?0:penalty);if(energy<min){min=energy;sol=[]}if(energy===min)sol.push({a,f})}
 results.push({penalty,min,fluxes:[...new Set(sol.map(x=>x.f))],degeneracy:sol.length});}
 // all local gauge transforms of vertex triplets and link angles, all link configs
 for(let i=0;i<81;i++){let t=Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3),w=vs.map((v,j)=>S(v,t[j]));for(let k=0;k<81;k++){let a=Array.from({length:4},(_,j)=>Math.floor(k/3**j)%3),b=a.map((v,j)=>mod(v+t[(j+1)%4]-t[j]));check(mod(sum(a))===mod(sum(b)));check(a.every((v,j)=>cost(vs[j],vs[(j+1)%4],v)===cost(w[j],w[(j+1)%4],b[j])))}}
 // exact reciprocal response at fixed geometry: minimize v for one bond, two different angles; all states finite
 const u=vs[0];const minimizers=[0,1,2].map(a=>{let cs=vec.map(v=>cost(u,v,a)),m=Math.min(...cs);return vec.filter((v,j)=>cs[j]===m)});check(minimizers.every((v,a)=>v.length===1&&v[0].join()==S(u,a).join()));
 // pure single native orbit fields always admit zero link mismatch and flux
 const orbitVs=[0,1,2,1].map(a=>S(u,a)),a0=[0,1,2,1].map((a,j)=>mod([0,1,2,1][(j+1)%4]-a));check(mod(sum(a0))===0&&a0.every((a,j)=>cost(orbitVs[j],orbitVs[(j+1)%4],a)===0));
 return {checks,layers,orbit,example,edgeCosts:vs.map((v,i)=>[0,1,2].map(a=>cost(v,vs[(i+1)%4],a))),results,minimizers,candidatesBeforeWitness:candidates}
}
console.log(JSON.stringify(native(),null,2));
