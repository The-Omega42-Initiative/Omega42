// Independent scalar recurrence and incremental binary partition check. Node 18+
const assert=require("node:assert/strict"), histories=new Set();
for(let u of [1,2,4,5,7,8])for(let a=0;a<9;a++)for(let b=0;b<9;b++){
 let s=[a,u*b%9];
 while(s.length<24)s.push((u*s.at(-1)+u*u*s.at(-2))%9);
 histories.add(s.join(""));
}
assert.equal(histories.size,449);
const H=[...histories], target=[0,14,14,14,14,8,8,6,6,4,4,4,4,2];
function row(i,p,n){
 let max=0, mult=new Map(),words=H.map(s=>{
  let w=0;
  for(let j=p;j<n;j+=2)w=2*w+(((i<<1)>>Number(s[j]))&1);
  let d=1+(mult.get(w)||0);mult.set(w,d);max=Math.max(max,d);return w;
 });
 return {words,max};
}
for(let n=11;n<=24;n++){
 let X=Array.from({length:256},(_,i)=>row(i,0,n)),Y=Array.from({length:256},(_,i)=>row(i,1,n));
 let best=Infinity,pass=0,worst=0;
 let seen=new Uint32Array(1<<n),id=0;
 for(let a of X)for(let b of Y){
  id++;let success=true;
  for(let k=0;k<449;k++){
   let key=(a.words[k]<<(n>>1))+b.words[k];
   if(seen[key]===id){success=false;break}
   seen[key]=id;
  }
  if(success){pass++;let d=Math.max(a.max,b.max);best=Math.min(best,d);worst=Math.max(worst,d)}
 }
 assert.equal(pass?best:0,target[n-11]);if(n===12)assert.equal(worst,14);
 console.log(n,pass,pass?best:0);
}
