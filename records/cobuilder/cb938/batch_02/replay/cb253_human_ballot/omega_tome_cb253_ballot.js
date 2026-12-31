// CB-253 public tally redundancy and symmetric preference controls. NOT cryptography or voting security.
function ballotLab(){
 let checks=0;const ck=(b,m)=>{if(!b)throw Error(m);checks++};const mod=x=>(x%9+9)%9;
 const code=(a,b)=>[a,b,mod(a+b),mod(a+2*b)],dist=(a,b)=>a.reduce((s,v,i)=>s+ +(v!==b[i]),0);
 const words=Array.from({length:81},(_,i)=>code(Math.floor(i/9),i%9));const keys=new Set(words.map(w=>w.join(",")));
 let min=4;for(let i=0;i<81;i++)for(let j=i+1;j<81;j++){let d=dist(words[i],words[j]);min=Math.min(min,d);ck(d>=3,"minimum distance")}
 const decode=w=>{let matches=words.filter(c=>dist(c,w)<=1);return matches.length===1?matches[0]:null};
 let singles=0,doubles=0;for(let c of words){for(let i=0;i<4;i++)for(let a=1;a<9;a++){let w=c.slice();w[i]=mod(w[i]+a);ck(decode(w)?.join(",")===c.join(","),"single repair");singles++;for(let j=i+1;j<4;j++)for(let b=1;b<9;b++){let v=w.slice();v[j]=mod(v[j]+b);ck(!keys.has(v.join(",")),"double detection");doubles++}}}
 // Exact counts of three pathways, fixed total. Encoding works for public aggregate only.
 function encode(t){let [a,b,c]=t;if(!t.every(Number.isSafeInteger)||t.some(x=>x<0)||a+b+c>80)throw Error("range");return {total:a+b+c,blocks:[code(a%9,b%9),code(Math.floor(a/9),Math.floor(b/9))]}}
 function read(p){if(!Number.isInteger(p.total)||p.total<0||p.total>80||!Array.isArray(p.blocks)||p.blocks.length!==2||!p.blocks.every(w=>Array.isArray(w)&&w.length===4&&w.every(x=>Number.isInteger(x)&&x>=0&&x<9)&&keys.has(w.join(","))))return null;let a=p.blocks[0][0]+9*p.blocks[1][0],b=p.blocks[0][1]+9*p.blocks[1][1],c=p.total-a-b;return c>=0?[a,b,c]:null}
 let count=0;for(let a=0;a<=27;a++)for(let b=0;b<=27-a;b++){let c=27-a-b,t=[a,b,c];ck(read(encode(t)).join(",")===t.join(","),"exact tally");count++}
 ck(code(10%9,0).join(",")===code(1,9%9).join(","),"modular alias");
 ck(JSON.stringify(encode([10,0,0]))!==JSON.stringify(encode([1,9,0])),"carry separates");
 // Cyclically symmetric profile: anonymous neutral deterministic unique selection impossible.
 const ballots=[[0,1,2],[1,2,0],[2,0,1]],pair=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>ballots.filter(b=>b.indexOf(i)<b.indexOf(j)).length));
 ck(pair[0][1]===2&&pair[1][2]===2&&pair[2][0]===2,"cycle");
 const profile=b=>b.map(x=>x.join(",")).sort().join("|");ck(profile(ballots)===profile(ballots.map(b=>b.map(i=>(i+1)%3))),"symmetry");
 return {checks,codewords:81,minDistance:min,singles,doubles,exactTallyCount:count,pairwise:pair,example:encode([10,9,8])}
}
console.log(JSON.stringify(ballotLab(),null,2));
