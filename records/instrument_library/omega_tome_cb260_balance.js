'use strict';
let checks=0,block=0,max=0,min=0;
const ck=x=>{if(!x)throw Error("failed");checks++};
const states=[];
for(let a=0;a<=27;a++)for(let b=0;b<=27-a;b++)states.push([a,b,27-a-b]);
const step=(d,p)=>{d=d.map((x,i)=>x+p[i]);d[d.indexOf(Math.max(...d))]-=27;return d};
const audit=d=>{ck(d.reduce((s,x)=>s+x,0)===0);ck(d.every(x=>x>=-18&&x<=36));};
for(const p of states){let d=[0,0,0];for(let t=1;t<=81;t++){d=step(d,p);audit(d);max=Math.max(max,...d);min=Math.min(min,...d);if(t===27&&d.every(x=>x===0))block++;}}
let dynamic=0;for(const p of states)for(const q of states){let d=step(step([0,0,0],p),q);audit(d);dynamic++;}
ck(block===406);console.log(JSON.stringify({checks,block,min,max,dynamic}));