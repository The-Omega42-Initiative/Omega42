'use strict';
let checks=0;const ck=x=>{if(!x)throw Error('failed');checks++};
const mod=x=>((x%9)+9)%9;
function oracle(u,v,t){let g=1,f=0,h=0,j=1;for(let i=0;i<t;i++)[g,f,h,j]=[h,j,mod(g+h),mod(f+j)];return Array.from({length:9},(_,b)=>b).filter(b=>mod(g*u+f*b)===v);}
const status=a=>a.length===0?'INCONSISTENT':a.length===1?'DETERMINATE':'UNDERDETERMINED';
function score(key,r){if(!r||!Array.isArray(r.values)||r.values.some(x=>!Number.isInteger(x)||x<0||x>8)||new Set(r.values).size!==r.values.length||!Number.isInteger(r.count)||r.count<0||r.count>9||!['INCONSISTENT','DETERMINATE','UNDERDETERMINED','UNVERIFIED'].includes(r.status))return {valid:false,complete:false};const sound=r.values.every(x=>key.includes(x));const coverage=key.every(x=>r.values.includes(x));const statusOK=r.status===status(key),countOK=r.count===key.length;return {valid:true,sound,coverage,statusOK,countOK,complete:sound&&coverage&&statusOK&&countOK};}
const totals={exact:0,witness:0,blanket:0,wrongCount:0};let omissions=0;
for(const t of [1,4,6,8,12,13])for(let u=0;u<9;u++)for(let v=0;v<9;v++){const k=oracle(u,v,t),exact={values:k,count:k.length,status:status(k)};ck(score(k,exact).complete);totals.exact++;const w=k.slice(0,1),witness={values:w,count:w.length,status:status(w)};const s=score(k,witness);ck(s.sound);ck(s.complete===(k.length<=1));totals.witness+=Number(s.complete);omissions+=Number(!s.coverage);const b=score(k,{values:[],count:0,status:'UNVERIFIED'});ck(!b.complete);totals.blanket+=Number(b.complete);const c=score(k,{...exact,count:(k.length+1)%10});ck(!c.complete);totals.wrongCount+=Number(c.complete);}
for(const r of [null,{values:[1,1],count:2,status:'UNDERDETERMINED'},{values:[9],count:1,status:'DETERMINATE'},{values:[1],count:1,status:'CERTIFIED'},{values:['1'],count:1,status:'DETERMINATE'}])ck(!score([1],r).valid);
ck(JSON.stringify(oracle(2,8,4))==='[]');ck(JSON.stringify(oracle(2,7,4))==='[1,4,7]');
console.log(JSON.stringify({checks,totals,omissions}));