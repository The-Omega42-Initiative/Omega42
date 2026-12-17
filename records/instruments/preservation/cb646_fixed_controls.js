const experiment = function experiment(){
const X=Array.from({length:81},(_,i)=>[i/9|0,i%9]),m=x=>(x%9+9)%9,sq=([a,b])=>9*m(a*a+b*b)+m(2*a*b+b*b);
const f=[([a,b])=>a,([a,b])=>b,([a,b])=>m(a+b),([a,b])=>m(a+2*b),sq,([a,b])=>sq([m(a+1),b]),([a,b])=>a%3||b%3], P=f.map(g=>X.map(g));
let out=[];for(const [ids,cost] of [[[0,1,2,3],[1,1,1,1,1,1,1]],[[4,5,6],[1,1,1,1,3,3,1]],[[0,1,2,3,4,5,6],[2,2,2,2,2,2,1]]]){
let masks=new Set();for(let i=0;i<81;i++)for(let j=i+1;j<81;j++)masks.add(ids.reduce((s,q,k)=>s+((P[q][i]!==P[q][j])<<k),0));let ms=[...masks].filter(x=>![...masks].some(y=>x!==y&&(x&y)===y));let best=Infinity,opts=[],n=0;function rec(a,c){if(c>12||c>best)return;if(a.length===ids.length){n++;if(ms.every(s=>a.reduce((v,x,k)=>v+x*((s>>k)&1),0)>=3)){if(c<best){best=c;opts=[]}opts.push(a)}return}for(let j=0;c+j*cost[ids[a.length]]<=Math.min(best,12);j++)rec([...a,j],c+j*cost[ids[a.length]])}rec([],0);out.push({ids,best,opts,n,masks:ms})}return out};
console.log(JSON.stringify(experiment(),null,2));
