// CB-230: time-direction ambiguity and angular quadrature, synthetic exact mod9 and numerical moment tests.
function timing(){
 const m=9,L=24,mod=x=>((x%m)+m)%m;
 function T([a,b],s){return s===1?[b,mod(a+b)]:[mod(b-a),a]}
 function word(x,s){let w=[];for(let t=0;t<L;t++){w.push(x[0]);x=T(x,s)}return w}
 const states=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);const words=states.flatMap(x=>[1,-1].map(s=>({x,s,w:word(x,s)})));
 let n=0;function ck(b){if(!b)throw Error("timing "+(n+1));n++}
 let hist={},mind=24,example=null,distHist={};const orbits=new Set();
 for(const x of states){let p=x.slice(),orbit=[];do{orbit.push(p.join(","));p=T(p,1)}while(p.join(",")!==x.join(","));orbits.add(orbit.sort().join(";"));hist[orbit.length]=(hist[orbit.length]||0)+1;for(let shift=0;shift<L;shift++){const y=states.filter(z=>{let p=z;for(let t=0;t<shift;t++)p=T(p,1);return p.join(",")===x.join(",")});ck(y.length===1&&orbit.includes(y[0].join(",")))}}
 for(const a of words.filter(z=>z.s===1))for(const b of words.filter(z=>z.s===-1)){let d=a.w.filter((v,i)=>v!==b.w[i]).length;ck((d===0)===(a.x.every(v=>v===0)&&b.x.every(v=>v===0)));distHist[d]=(distHist[d]||0)+1;if(d&&d<mind){mind=d;example=[a.x,b.x]}}
 const unique=[...new Map(words.map(z=>[z.w.join(","),z])).values()];let minAll=24;
 for(let i=0;i<unique.length;i++)for(let j=0;j<i;j++)minAll=Math.min(minAll,unique[i].w.filter((v,k)=>v!==unique[j].w[k]).length);
 ck(unique.length===161&&minAll===Math.min(18,mind));
 for(const a of unique){const e=Math.floor((minAll-1)/2),y=a.w.slice();for(let i=0;i<e;i++)y[(5*i+1)%L]=mod(y[(5*i+1)%L]+1);let d=25,z=[];for(const b of unique){let dd=y.filter((v,i)=>v!==b.w[i]).length;if(dd<d){d=dd;z=[]}if(dd===d)z.push(b)}ck(z.length===1&&z[0].w.join(",")===a.w.join(","))}
 return {checks:n,hist,orbitCount:orbits.size,distHist,minCross:mind,example,distinct:unique.length,minAll,errors:Math.floor((minAll-1)/2)}
}
function angular(){
 let n=0;function ck(b){if(!b)throw Error("angular "+(n+1));n++}
 function choose(n,k){let x=1;for(let j=1;j<=k;j++)x=x*(n-j+1)/j;return x}
 const rows=[];
 for(const N of [4,6,8,10,12]){let first=null,max={};for(let k=1;k<=12;k++){let low=Infinity,high=-Infinity;for(let t=0;t<360;t++){let th=t*Math.PI/180;let v=Array.from({length:N},(_,j)=>Math.cos(th-2*Math.PI*j/N)**k).reduce((s,x)=>s+x,0)/N;low=Math.min(low,v);high=Math.max(high,v);const iso=k%2?0:choose(k,k/2)/2**k;if(k<N)ck(Math.abs(v-iso)<1e-12)}if(high-low>1e-10&&first===null)first=k;max[k]=high-low}ck(first===N);rows.push({N,first,maxAtFirst:max[first]})}
 // synthetic directional weighting control: unequal weights cause lower-order anisotropy.
 let v0=0,v90=0;for(let j=0;j<10;j++){let w=j===0||j===5?2:1;v0+=w*Math.cos(2*Math.PI*j/10)**2;v90+=w*Math.sin(2*Math.PI*j/10)**2}ck(Math.abs(v0-v90)>1e-6)
 return {checks:n,rows,unequalSecondMoment:[v0/12,v90/12]}
}
console.log(JSON.stringify({timing:timing(),angular:angular()},null,2));
