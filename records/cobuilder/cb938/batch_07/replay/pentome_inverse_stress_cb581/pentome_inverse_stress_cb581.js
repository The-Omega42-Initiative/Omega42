// CB581: corrupted, decimated inverse problem; compare full and quotient search.
const q=27,L=36,e=5,mod=x=>(x%q+q)%q;
const obs=[2,null,4,24,26,16,null,20,5,17,19,11,20,null,13,20,7,16,25,null,23,7,1,8,11,7,22,null,8,16,7,26,14,7,null,11];
function seq(a,b,u,d,n){let x=[];for(let i=0;i<n;i++){x.push(a);[a,b]=[b,mod(u*a+d*b)]}return x}
function score(a,c,p,v){let err=0;for(let i=0;i<L;i++){if(obs[i]!==null&&a!==obs[i])err++;if(err>e)return err;[a,c]=[c,mod(p*c+v*a)]}return err}
let groups=new Map(),full=[],tested=0;
for(let u=1;u<q;u++)if(u%3)for(let d=0;d<q;d++)for(let a=0;a<q;a++)for(let b=0;b<q;b++){
 let p=mod(2*u+d*d),v=mod(-u*u),c=mod(u*a+d*b),key=((p*q+v)*q+a)*q+c;
 let g=groups.get(key);if(!g){g={p,v,a,c,items:[]};groups.set(key,g)}g.items.push([a,b,u,d]);
 tested++;if(score(a,c,p,v)<=e)full.push([a,b,u,d].join(","));
}
let reduced=[];for(const g of groups.values())if(score(g.a,g.c,g.p,g.v)<=e)for(const h of g.items)reduced.push(h.join(","));
if(full.sort().join(";")!==reduced.sort().join(";")||full.length!==2)throw Error("candidate mismatch");
let candidates=full.map(z=>z.split(",").map(Number));
let predictions=candidates.map(h=>seq(...h,2*L+8));
let differingOdd=[];for(let t=1;t<2*L;t+=2)if(predictions[0][t]!==predictions[1][t])differingOdd.push(t);
let filtered=candidates.filter((h,i)=>predictions[i][1]===5);
if(filtered.length!==1||filtered[0].join(",")!=="2,5,7,4")throw Error("odd control");
let future=seq(...filtered[0],2*L+8).slice(2*L);
if(future.join(",")!=="2,5,7,9,4,25,20,12")throw Error("holdout");
console.log({tested,groups:groups.size,candidates,differingOdd,filtered,future});
