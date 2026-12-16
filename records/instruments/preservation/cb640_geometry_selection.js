const experiment = function experiment(){
const X=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]),mod=x=>(x%9+9)%9;
const inv=a=>[1,2,4,5,7,8].find(b=>mod(a*b)===1);
const sq=([a,b])=>9*mod(a*a+b*b)+mod(2*a*b+b*b);
const primitive=X.map((x,i)=>i).filter(i=>X[i].some(a=>a%3));
const q=[
{name:"Fibonacci a",lens:"linear",cost:1,f:([a,b])=>a},
{name:"Fibonacci b",lens:"linear",cost:1,f:([a,b])=>b},
{name:"projective",lens:"projective",cost:1,f:([a,b])=>{let v=a%3||b%3?1:a||b?3:9;if(v===9)return "zero";a/=v;b/=v;let m=9/v,iv=x=>Array.from({length:m},(_,i)=>i).find(i=>i*x%m===1);return v+":"+(a%3?"a"+b*iv(a)%m:"b"+a*iv(b)%m)}},
{name:"norm",lens:"projective",cost:1,f:([a,b])=>mod(a*a+a*b-b*b)},
{name:"orientation",lens:"projective",cost:1,f:([a,b])=>a%3||b%3},
{name:"square",lens:"quadratic",cost:1,f:sq},
{name:"shifted square",lens:"quadratic",cost:1,f:([a,b])=>sq([mod(a+1),b])}
];
const tasks=[
{name:"full state, linear access",domain:X.map((_,i)=>i),target:i=>i,allowed:[0,1,2,3,4,5,6]},
{name:"primitive antipodal class",domain:primitive,target:i=>Math.min(i,9*mod(-X[i][0])+mod(-X[i][1])),allowed:[0,1,2,3,4]},
{name:"primitive full state, invariant sensors only",domain:primitive,target:i=>i,allowed:[2,3]},
{name:"primitive full state, orientation allowed",domain:primitive,target:i=>i,allowed:[2,3,4]},
{name:"full state, quadratic sensors",domain:X.map((_,i)=>i),target:i=>i,allowed:[5,6]},
{name:"full state, square only",domain:X.map((_,i)=>i),target:i=>i,allowed:[5]},
{name:"norm target",domain:primitive,target:i=>q[3].f(X[i]),allowed:[0,1,2,3,4,5,6]},
{name:"direction target",domain:primitive,target:i=>q[2].f(X[i]),allowed:[0,1,2,3,4,5,6]}
];
let rows=[];for(const t of tasks){let pairs=[];for(let i of t.domain)for(let j of t.domain)if(i<j&&t.target(i)!==t.target(j))pairs.push([i,j]);let candidates=[];for(let mask=1;mask<1<<t.allowed.length;mask++){let a=t.allowed.filter((_,j)=>mask>>j&1),d=Math.min(...pairs.map(([i,j])=>a.reduce((s,l)=>s+Number(q[l].f(X[i])!==q[l].f(X[j])),0)));candidates.push({a:a.map(l=>q[l].name),d,cost:a.length})}let feasible=candidates.filter(c=>c.d>0),min=feasible.length?Math.min(...feasible.map(c=>c.cost)):null;rows.push({task:t.name,pairs:pairs.length,subsets:candidates.length,minimum:min,optima:feasible.filter(c=>c.cost===min).map(c=>c.a),fullDistance:candidates.at(-1).d})}
return rows};
console.log(JSON.stringify(experiment(),null,2));
