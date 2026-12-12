// CB-395 exact polynomial complexity and orbit Pareto census. Run with Node.
function run(){
const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],mod=x=>((x%3)+3)%3,X=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);let laws=[],checks=0;const check=(v,m)=>{if(!v)throw Error(m);checks++};
const poly=v=>[v[0],mod(v[2]-v[1]),mod(2*(v[1]+v[2]-2*v[0]))];
for(let p of P)for(let q of P)for(let r of P){let cols=[p,q,r],f=(a,b)=>cols[b][a],A=poly(cols.map(c=>mod(c[1]-c[0]))),B=poly(cols.map(c=>c[0])),coef=[...B,...A],terms=coef.filter(Boolean).length,degree=Math.max(0,...coef.map((c,i)=>c?(i%3)+Math.floor(i/3):0));check(X.every(([a,b])=>mod(B.reduce((s,c,j)=>s+c*b**j,0)+a*A.reduce((s,c,j)=>s+c*b**j,0))===f(a,b)),"poly");
let seen=new Set(),cycles=[];for(let i=0;i<9;i++)if(!seen.has(i)){let j=i,L=0;while(!seen.has(j)){seen.add(j);let [a,b]=X[j];j=3*b+f(a,b);L++}cycles.push(L)}
let max=Math.max(...cycles),fix=cycles.filter(x=>x===1).length,zero=f(0,0)===0,anti=X.every(([a,b])=>f(mod(-a),mod(-b))===mod(-f(a,b))),native=X.every(([a,b])=>f(a,b)===mod(a+b));laws.push({coef,terms,degree,cycles:cycles.sort((a,b)=>a-b),max,fix,zero,anti,native});
}
let hist={},front=[];for(let x of laws){let k=x.terms+"/"+x.degree;hist[k]=(hist[k]||0)+1;if(!laws.some(y=>y.terms<=x.terms&&y.degree<=x.degree&&y.max>=x.max&&(y.terms<x.terms||y.degree<x.degree||y.max>x.max)))front.push(x)}
const summarize=xs=>{let a={};for(let x of xs){let k=x.terms+"/"+x.degree+"/"+x.max;a[k]=(a[k]||0)+1}return a};
let native=laws.find(x=>x.native),selected=laws.filter(x=>x.zero&&x.max===8),simple=selected.filter(x=>x.terms===Math.min(...selected.map(x=>x.terms)));check(laws.length===216,"count");check(simple.some(x=>x.native),"native minimum");return {checks,hist,front:summarize(front),native,zero:laws.filter(x=>x.zero).length,zero8:selected.length,zero8hist:summarize(selected),simple,anti8:laws.filter(x=>x.anti&&x.max===8).length,max9:summarize(laws.filter(x=>x.max===9)),zeroFront:summarize(laws.filter(x=>x.zero&&!laws.some(y=>y.zero&&y.terms<=x.terms&&y.degree<=x.degree&&y.max>=x.max&&(y.terms<x.terms||y.degree<x.degree||y.max>x.max))))};
}
console.log(JSON.stringify(run(),null,2));
