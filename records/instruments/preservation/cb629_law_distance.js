const experiment = function experiment(){
const q=9,L=24,seed=[2,5],laws=[];for(let u=0;u<q;u++)if(u%3)for(let d=0;d<q;d++){let x=seed.slice();while(x.length<L)x.push((u*x.at(-2)+d*x.at(-1))%q);laws.push({u,d,x})}
const truth=laws.findIndex(x=>x.u===1&&x.d===1);
const pairs=[];for(let i=0;i<laws.length;i++)for(let j=i+1;j<laws.length;j++){let m=0;for(let t=0;t<L;t++)if(laws[i].x[t]!==laws[j].x[t])m|=1<<t;pairs.push(m)}
function pop(x){let n=0;while(x){x&=x-1;n++}return n}
function dist(S){let m=0;for(let t of S)m|=1<<t;return Math.min(...pairs.map(p=>pop(p&m)))}
const all=Array.from({length:24},(_,i)=>i);
const schedules=[all,all.filter(t=>t%2===0),all.slice(0,4),all.slice(0,8),all.slice(0,12),all.slice(0,16)];
let results=schedules.map(S=>({S,d:dist(S),truthD:Math.min(...laws.map((l,i)=>i===truth?Infinity:S.filter(t=>l.x[t]!==laws[truth].x[t]).length))}));
let best=[];for(let size=3;size<=6;size++){let max=-1,count=0,example=null;function rec(S,start){if(S.length===size){let d=dist(S);if(d>max){max=d;count=0;example=S.slice()}if(d===max)count++;return}for(let t=start;t<=24-(size-S.length);t++)rec([...S,t],t+1)}rec([],2);best.push({size,max,count,example})}
let rival=laws.map((l,i)=>({i,d:all.filter(t=>l.x[t]!==laws[truth].x[t]).length})).filter(x=>x.i!==truth).sort((a,b)=>a.d-b.d)[0];let dif=all.filter(t=>laws[rival.i].x[t]!==laws[truth].x[t]);let tests=[];for(let e of [0,Math.floor((dif.length-1)/2),Math.ceil(dif.length/2),Math.floor(dif.length/2)+1]){let y=laws[truth].x.slice();for(let t of dif.slice(0,e))y[t]=laws[rival.i].x[t];let scores=laws.map(l=>l.x.filter((x,t)=>x!==y[t]).length);let m=Math.min(...scores);tests.push({e,score:m,winners:laws.filter((l,i)=>scores[i]===m).map(({u,d})=>[u,d])})}
return {laws:laws.length,pairs:pairs.length,seed,results,best,rival:{u:laws[rival.i].u,d:laws[rival.i].d,distance:rival.d},tests}};
console.log(JSON.stringify(experiment(),null,2));
