const experiment = function experiment(){
const q=9,L=[];for(let u=1;u<9;u++)if(u%3)for(let d=0;d<9;d++)L.push([u,d]);
const rows=[[1,0],[0,1],[1,1],[1,2]],targets=L.map(([u,d])=>rows.map(([a,b])=>(a*u+b*d)%9));
let masks=new Set();for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){let m=0;for(let k=0;k<4;k++)if(targets[i][k]!==targets[j][k])m|=1<<k;masks.add(m)}
let result=[];for(let n=2;n<=24;n++){let best=-1,opts=0,example;for(let a=0;a<=n;a++)for(let b=0;b<=n-a;b++)for(let c=0;c<=n-a-b;c++){let s=[a,b,c,n-a-b-c],d=Math.min(...[...masks].map(m=>s.reduce((v,x,j)=>v+((m>>j)&1)*x,0)));if(d>best){best=d;opts=0;example=s}if(d===best)opts++}result.push({n,best,opts,example})}
let costs=[];for(let e=0;e<=5;e++)for(let init of [0,1,3,6]){let best=Infinity,example;for(let n=2;n<=32;n++)for(let a=0;a<=n;a++)for(let b=0;b<=n-a;b++)for(let c=0;c<=n-a-b;c++){let s=[a,b,c,n-a-b-c],d=Math.min(...[...masks].map(m=>s.reduce((v,x,j)=>v+((m>>j)&1)*x,0)));if(d>=2*e+1){let cost=n+init*s.filter(x=>x>0).length;if(cost<best){best=cost;example={s,d,n}}}}costs.push({e,init,cost:best,...example})}
return {laws:L.length,masks:[...masks].sort((a,b)=>a-b),result,costs}};
console.log(JSON.stringify(experiment(),null,2));
