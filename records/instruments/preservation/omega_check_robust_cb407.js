// CB-407 native trajectory distances and six illustrative law alternatives
function study(){
const mod=x=>(x%9+9)%9, seeds=Array.from({length:81},(_,i)=>[i%9,Math.floor(i/9)]), laws=[[1,1],[1,2],[2,1],[8,1],[1,8],[8,8]];
const word=([a,b],[c,d],n)=>{let r=[];for(let i=0;i<n;i++){r.push(a);[a,b]=[b,mod(c*a+d*b)]}return r};
const dist=(a,b)=>a.reduce((s,x,i)=>s+(x!==b[i]),0);
let profile=[];for(let n=2;n<=24;n++){let w=seeds.map(s=>word(s,laws[0],n));let min=n;for(let i=0;i<81;i++)for(let j=i+1;j<81;j++)min=Math.min(min,dist(w[i],w[j]));profile.push({n,min,correct:Math.floor((min-1)/2)})}
let hist={};let w=seeds.map(s=>word(s,laws[0],24));for(let i=0;i<81;i++)for(let j=i+1;j<81;j++){let d=dist(w[i],w[j]);hist[d]=(hist[d]||0)+1}
let cross=[];for(let law of laws.slice(1)){let a=seeds.map(s=>word(s,laws[0],24)),b=seeds.map(s=>word(s,law,24));let min=24,zero=0,canonical=24,canonicalZero=0;for(let i=0;i<81;i++)for(let j=0;j<81;j++){let d=dist(a[i],b[j]);min=Math.min(min,d);zero+=d===0;if(i===47){canonical=Math.min(canonical,d);canonicalZero+=d===0}}cross.push({law,min,zero,canonical,canonicalZero})}
let probes=[];for(let s of seeds){let v=laws.map(([c,d])=>mod(c*s[0]+d*s[1]));probes.push({s,classes:new Set(v).size})}
let best=Math.max(...probes.map(p=>p.classes));let pairs=0,robust=0;for(let i=0;i<81;i++)for(let j=i+1;j<81;j++){let sig=laws.map(([c,d])=>[seeds[i],seeds[j]].map(([a,b])=>mod(c*a+d*b)).join(","));if(new Set(sig).size===laws.length)pairs++}
if(profile[22].n!==24||Object.values(hist).reduce((a,b)=>a+b,0)!==3240||pairs===0)throw Error("check");
return {profile,hist,cross,bestSingleProbe:best,bestProbes:probes.filter(p=>p.classes===best).map(p=>p.s),distinguishingProbePairs:pairs,totalProbePairs:3240};
}
console.log(JSON.stringify(study(),null,2));
