const inspect=require('./lab'),assert=require('node:assert/strict');
let checked=0;
for(let b of [1,2])for(let [k,R,q,j,d,S,A,V,W] of require('./key'+b+'.json')){
 for(let [late,key,v] of [[null,S,V],['x'+j+'='+d,A,W]]){
   const r=inspect(k,R,q,late);
   assert.equal(r.verdict,v);assert.equal(r.tested,r.failedReport+r.failedLate+r.fits.length);
   assert.deepEqual(r.fits.map(x=>x.tuple.join()).sort(),key.map(x=>x.join()).sort());checked++;
 }
}
for(let a of [['L',['123'],'u',null],['L',['..........'],'u','x2=9'],['T',['..........'],'u',null],['D',['..........'],'a',null]])assert.throws(()=>inspect(...a));
console.log(checked,'complete verdicts and survivor sets pass, plus 4 invalid inputs');
