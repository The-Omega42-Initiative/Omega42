// CB-316 — exact collective observation census
function collective(){
let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
const C=(n,k)=>{let v=1;for(let i=1;i<=k;i++)v=v*(n-i+1)/i;return v};
const N=9**6,parts=[];for(let a=1;a<6;a++)for(let b=a+1;b<6;b++){let l=[0,a,b];parts.push([l,[0,1,2,3,4,5].filter(i=>!l.includes(i))])}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const observations=x=>parts.map(([l,r])=>{let a=l.map(i=>x[i]),b=r.map(i=>x[i]);if(new Set(a).size<3||new Set(b).size<3)return 0;let u=[0,1,2].sort((i,j)=>a[i]-a[j]),v=[0,1,2].sort((i,j)=>b[i]-b[j]),m=u.map((_,i)=>v[u.indexOf(i)]);return 1+3*perms.findIndex(p=>p.every((z,i)=>z===m[i]))+u[0]});
let states=[];for(let s=0;s<6**6;s++){let x=Array.from({length:6},(_,i)=>Math.floor(s/6**i)%6),d=Math.max(...x)+1;if(new Set(x).size!==d)continue;states.push({x,w:C(9,d),o:observations(x)})}
ck(states.length===4683&&states.reduce((a,x)=>a+x.w,0)===N,"weak order weighted coverage");
let data=[];const pop=m=>m.toString(2).replace(/0/g,"").length,indices=m=>Array.from({length:10},(_,i)=>i).filter(i=>m>>i&1);
for(let m=0;m<1024;m++){let ix=indices(m),counts=new Map();for(let {o,w} of states){let key=ix.map(i=>String.fromCharCode(65+o[i])).join("");counts.set(key,(counts.get(key)||0)+w)}let H=0,max=0;for(let w of counts.values()){H+=w/N*Math.log2(N/w);max=Math.max(max,w)}ck([...counts.values()].reduce((a,b)=>a+b,0)===N,"coverage");data.push({mask:m,k:pop(m),bits:H,classes:counts.size,largest:max})}
const all=data[1023];ck(all.classes===2701&&Math.abs(all.bits-9.497821725743282)<1e-9,"CB315 regression");
let byK=[];for(let k=0;k<=10;k++){let a=data.filter(x=>x.k===k).sort((a,b)=>b.bits-a.bits||a.mask-b.mask);byK.push({k,min:a.at(-1),max:a[0],mean:a.reduce((s,x)=>s+x.bits,0)/a.length,fullCount:a.filter(x=>x.classes===all.classes).length})}
let teams=[];for(let m=0;m<1024;m++){if(pop(m)!==5||m>(1023^m))continue;let a=data[m],b=data[1023^m];teams.push({a,b,joint:all.bits,shared:a.bits+b.bits-all.bits,gainA:all.bits-a.bits,gainB:all.bits-b.bits,minIndividual:Math.min(a.bits,b.bits)})}
let balanced=teams.reduce((a,b)=>b.minIndividual>a.minIndividual?b:a),leastOverlap=teams.reduce((a,b)=>b.shared<a.shared?b:a);
let overlapExample=byK[5].max;let unionExample={same:overlapExample.bits,complement:all.bits,additional:all.bits-overlapExample.bits};
let votes=Array.from({length:11},(_,n)=>({n,w:0}));for(let s of states)votes[s.o.filter(x=>x!==0).length].w+=s.w;
ck(votes[0].w===100521,"blind control");
let voteRows=[];for(let t=1;t<=10;t++){let falseNeg=votes.slice(1,t).reduce((a,b)=>a+b.w,0);voteRows.push({threshold:t,falseNeg,truePositive:N-votes[0].w-falseNeg,falsePositive:0})}
let majority=voteRows[5];
let minFull=byK.find(x=>x.fullCount>0).k;
for(let m=0;m<1024;m++)for(let i=0;i<10;i++){if(m>>i&1)continue;let g=data[m|1<<i].bits-data[m].bits;ck(g>=-1e-10,"monotone");for(let j=i+1;j<10;j++){if(m>>j&1)continue;ck(g+1e-10>=data[m|1<<i|1<<j].bits-data[m|1<<j].bits,"submodular")}}
return {checks,N,patterns:states.length,all,byK,teamCount:teams.length,balanced,leastOverlap,unionExample,minFull,votes,majority,voteRows,allSubsets:data};
}
console.log(JSON.stringify(collective(),null,2));
