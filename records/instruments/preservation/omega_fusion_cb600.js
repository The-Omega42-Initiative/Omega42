// CB600 ChatGPT; run node records/instruments/preservation/omega_fusion_cb600.js from repository root.
const o=require(require('path').resolve('records/construct/seed_offsets.json'));
const key=v=>v.join(","),mod=(x,m)=>(x%m+m)%m,T=(v,m)=>[...v.slice(6),...v.slice(0,6).map((x,i)=>mod(x+v[i+6],m))];
let previous=null;
for(let m of [9,27,81]){
 let P=8*m/3,bank=new Set,all=new Map,groups=new Map,phaseFib=new Map,returns=[];
 for(let [l,c] of Object.entries(o)){let v=[...c.map(x=>mod(x,m)),...c.map(()=>0)],w=v,ks=[];bank.add(key(v));do{ks.push(key(w));all.set(key(w),w);w=T(w,m)}while(key(w)!==key(v));let k=ks.sort()[0];if(!groups.has(k))groups.set(k,{period:ks.length,labels:[]});groups.get(k).labels.push(l);for(let t=0;t<P;t++){let k=key(w);phaseFib.set(k,(phaseFib.get(k)||0)+1);w=T(w,m)}}
 let hist={};for(let n of phaseFib.values())hist[n]=(hist[n]||0)+1;
 for(let t=0;t<P;t++){let hits=0;for(let k of bank){let w=k.split(",").map(Number);for(let i=0;i<t;i++)w=T(w,m);if(bank.has(key(w)))hits++}if(hits)returns.push([t,hits])}
 let projection={};if(previous){let f=new Map;for(let v of all.values()){let k=key(v.map(x=>mod(x,m/3)));if(!previous.has(k))throw Error("projection");f.set(k,(f.get(k)||0)+1)}for(let n of f.values())projection[n]=(projection[n]||0)+1;if(f.size!==previous.size)throw Error("surjectivity")}
 console.log({m,P,bank:bank.size,closure:all.size,groups:[...groups.values()],hist,returns,projection});
 if(all.size!==({9:153,27:680,81:2040}[m])||(m>=27&&groups.size!==13))throw Error("regression");
 previous=all;
}