'use strict';
const states=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]);
const traces=states.map(([a,b])=>Array.from({length:24},()=>{let c=a;[a,b]=[b,(a+b)%9];return c}));
let census={},best=null,checks=0;
for(let mask=1;mask<256;mask++){let n=0;for(let k=1;k<=24;k++){let s=new Set(traces.map(t=>t.slice(0,k).map(a=>(mask>>a)&1).join('')));if(s.size===81){n=k;break;}}if(n){census[n]=(census[n]||0)+1;if(!best||n<best.n)best={mask,n};}checks++;}
if(JSON.stringify(census)!==JSON.stringify({9:24,10:30,11:12,14:42,17:12}))throw Error('census mismatch');checks++;
console.log(JSON.stringify({checks,census,best}));