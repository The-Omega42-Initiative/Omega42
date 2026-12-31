// CB-301: intrinsic graph curvature and feedback controls. Run with Node.
function experiment(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const add=(x,y)=>(x%3+y%3)%3+3*((Math.floor(x/3)+Math.floor(y/3))%3),neg=x=>(3-x%3)%3+3*((3-Math.floor(x/3))%3),mul=(x,y)=>{let a=x%3,b=x/3|0,c=y%3,d=y/3|0;return (a*c+b*d)%3+3*((a*d+b*c+b*d)%3)};
const G=[[[3,4,5],[3,4,5],[3,4,5],[0,1,2],[0,1,2],[0,1,2]],[[1,4,5],[0,3,5],[3,4,5],[1,2,4],[0,2,3],[0,1,2]]];
const force=(x,g)=>x.map((v,i)=>mul(v,add(1,G[g][i].reduce((s,j)=>add(s,x[j]),0))));
const next=(p,x,g)=>force(x,g).map((v,i)=>add(p[i],v));
const trigger=y=>y.reduce(add,0)===0?1:0;
function metric(g){let d=G[g].map((v,i)=>Array.from({length:6},(_,j)=>i===j?0:v.includes(j)?1:99));for(let k=0;k<6;k++)for(let i=0;i<6;i++)for(let j=0;j<6;j++)d[i][j]=Math.min(d[i][j],d[i][k]+d[k][j]);let tri=0,dist=0,forman=[],ollivier=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){dist+=d[i][j];if(G[g][i].includes(j)){let common=G[g][i].filter(k=>G[g][j].includes(k)).length;tri+=common;forman.push(4-6+3*common);let a=G[g][i],b=G[g][j],min=99;for(let perm of [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]])min=Math.min(min,perm.reduce((s,k,h)=>s+d[a[h]][b[k]],0));ollivier.push(3-min)}}return {d,triangles:tri/3,distSum:dist,forman,ollivierNumerators:ollivier}}
let metrics=[metric(0),metric(1)];ck(metrics[0].triangles===0&&metrics[1].triangles===2,"triangles");ck(metrics[0].distSum===metrics[1].distSum,"same mean");let changed=0;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(metrics[0].d[i][j]!==metrics[1].d[i][j])changed++;ck(changed===4,"changed distances");
let seed=301,rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%9};
const key=(p,x)=>[...p,...x].reduceRight((a,v)=>9*a+v,0);
let rows=[];for(let i=0;i<12;i++){let p0=Array.from({length:6},rnd),x0=Array.from({length:6},rnd),p=p0,x=x0,g=0,trace=[];const T=20000;for(let t=0;t<T;t++){let y=next(p,x,g),ng=g^trigger(y);let old=ng^trigger(y);ck(old===g&&force(x,old).every((v,j)=>add(y[j],neg(v))===p[j]),"inverse");trace.push(ng^g);p=x;x=y;g=ng}let end={p,x,g},nflips=trace.reduce((a,b)=>a+b,0);p=p0;x=x0;g=0;for(let t=0;t<T;t++){let y=next(p,x,g);p=x;x=y;g^=trace[t]}ck(key(p,x)===key(end.p,end.x)&&g===end.g,"exact replay");p=p0;x=x0;g=0;let shiftedFlips=0,occupancy=0;for(let t=0;t<T;t++){let y=next(p,x,g),bit=trace[(t+1)%T];p=x;x=y;g^=bit;shiftedFlips+=bit;occupancy+=g;}ck(shiftedFlips===nflips,"same flip count");let shiftedEnd=key(p,x)*2+g;let variants=[];for(let e=0;e<6;e++){let xx=x0.slice();xx[e]=add(xx[e],1);let pp=p0,gg=0,first=null;for(let t=0;t<100;t++){let y=next(pp,xx,gg),bit=trigger(y);if(bit!==trace[t]&&first===null)first=t+1;pp=xx;xx=y;gg^=bit}variants.push(first)}rows.push({p0,x0,flips:nflips,shiftedOccupancy:occupancy,shiftedEnd,feedbackEnd:key(end.p,end.x)*2+end.g,variants})}
return {checks,metrics,changed,rows};
}
console.log(JSON.stringify(experiment(),null,2));
