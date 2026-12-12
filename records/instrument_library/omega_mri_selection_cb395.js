// CB-395 weighted selection and alternating sign symmetry. Run with Node.
function run(){
const mod=(x,m)=>((x%m)+m)%m, perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const poly=v=>[v[0],mod(v[2]-v[1],3),mod(2*(v[1]+v[2]-2*v[0]),3)];
const laws=[];for(let p of perms)for(let q of perms)for(let r of perms){let cols=[p,q,r],B=poly(cols.map(c=>c[0])),A=poly(cols.map(c=>mod(c[1]-c[0],3))),coef=[...B,...A],terms=coef.filter(Boolean).length,degree=Math.max(...coef.map((v,i)=>v?i%3+Math.floor(i/3):0)),seen=new Set(),cyc=[];for(let i=0;i<9;i++)if(!seen.has(i)){let x=i,n=0;while(!seen.has(x)){seen.add(x);let a=Math.floor(x/3),b=x%3;x=3*b+cols[b][a];n++}cyc.push(n)}laws.push({coef,terms,degree,max:Math.max(...cyc),cycles:cyc.sort((a,b)=>a-b)})}
const front=laws.filter(x=>!laws.some(y=>y.terms<=x.terms&&y.degree<=x.degree&&y.max>=x.max&&(y.terms<x.terms||y.degree<x.degree||y.max>x.max)));
let weights=[];for(let lambda of [0,.1,.25,.5,1,2,3,4,5]){let scores=laws.map(x=>x.max-lambda*(x.terms+x.degree)),best=Math.max(...scores);weights.push({lambda,best,models:laws.filter((x,i)=>Math.abs(scores[i]-best)<1e-9).map(x=>x.coef)})}
let depth=[],checks=0;for(let k=1;k<=5;k++){let m=3**k,periods=[];for(let s of [1,-1]){let a=1,b=0,t=0;do{[a,b]=[b,mod(a+s*b,m)];t++;if(t>8*3**(k-1))throw Error("period")}while(a!==1||b!==0);periods.push(t)}if(periods[0]!==periods[1]||periods[0]!==8*3**(k-1))throw Error("depth");checks++;depth.push({k,m,periods})}
let conjugacy=0;for(let a=0;a<81;a++)for(let b=0;b<81;b++){let x=a,y=b,u=a,v=mod(-b,81);for(let t=0;t<24;t++){if(u!==mod((-1)**t*x,81)||v!==mod((-1)**(t+1)*y,81))throw Error("alternating sign");conjugacy++;[x,y]=[y,mod(x+y,81)];[u,v]=[v,mod(u-v,81)]}}
return {front,weights,depth,checks,conjugacy};
}
console.log(JSON.stringify(run(),null,2));
