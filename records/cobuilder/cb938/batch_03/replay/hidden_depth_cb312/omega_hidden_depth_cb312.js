// CB-312 — hidden-depth exchange
function depthTest(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const pairs=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)pairs.push([i,j]);const edge=(a,b)=>1<<pairs.findIndex(([i,j])=>i===Math.min(a,b)&&j===Math.max(a,b));
const G=pairs.reduce((g,[i,j])=>g|(i<3&&j>=3?edge(i,j):0),0);
const enc=(a,b)=>(a%9+9)%9+9*((b%9+9)%9),mul=(x,y)=>{let a=x%9,b=x/9|0,c=y%9,d=y/9|0;return enc(a*c+b*d,a*d+b*c+b*d)},norm=x=>((x%9*x%9+(x%9)*(x/9|0)-(x/9|0)**2)%3+3)%3;
const phi=x=>mul(x,9),inv=x=>mul(x,17),red=x=>x%9%3+3*((x/9|0)%3),charge=x=>+(norm(x)===2),tag=x=>charge(x)?inv(x):x;
const tris=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)tris.push(edge(i,j)|edge(i,k)|edge(j,k));
const T=g=>tris.filter(t=>(g&t)===t).length;
function gate(g,x){if(x.some(v=>norm(v)===0))return [g,x];let tags=x.map(tag);if(new Set(tags).size!==6)return [g,x];let [a,b,c,d]=Array.from({length:6},(_,i)=>i).sort((i,j)=>tags[i]-tags[j]);let A=edge(a,b)|edge(c,d),B=edge(a,c)|edge(b,d),v=g&A,w=g&B;if(!((v===A&&w===0)||(w===B&&v===0)))return [g,x];let h=g^A^B,delta=T(h)-T(g);if(delta!==0&&delta!==2&&delta!==-2)throw Error("delta");if(delta===0)return [h,x];if(![a,b].every(i=>charge(x[i])===(delta>0?1:0)))return [g,x];let y=x.slice();for(let i of [a,b])y[i]=delta>0?inv(y[i]):phi(y[i]);return [h,y]}
const lifts=Array.from({length:81},(_,i)=>i).filter(x=>red(x)===3),N=9**6;let distinct=0,switched=0,example=null,unchanged=null;
const perm=[2,5,0,4,1,3],pg=g=>pairs.reduce((h,[i,j],k)=>h|(g>>k&1?edge(perm[i],perm[j]):0),0),px=x=>{let y=[];x.forEach((v,i)=>y[perm[i]]=v);return y};
for(let s=0;s<N;s++){let x=Array.from({length:6},(_,i)=>lifts[Math.floor(s/9**i)%9]),[h,y]=gate(G,x),[j,z]=gate(h,y);ck(j===G&&z.every((v,i)=>v===x[i]),"inverse");ck(T(h)+y.reduce((a,v)=>a+charge(v),0)===6,"E");ck(y.every((v,i)=>tag(v)===tag(x[i])),"tag");if(new Set(x.map(tag)).size===6)distinct++;if(h!==G){switched++;if(!example)example={x,g:G,y,h}}else if(!unchanged)unchanged={x,g:G,y,h};if(s%97===0){let [k,w]=gate(pg(G),px(x));ck(k===pg(h)&&w.every((v,i)=>v===px(y)[i]),"covariance")}}
ck(distinct===60480&&switched===24192,"count");
return {checks,N,distinct,switched,example,unchanged,lifts};
}
console.log(JSON.stringify(depthTest(),null,2));
