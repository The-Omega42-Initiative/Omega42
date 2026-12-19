// Strong Kleene conditions, separate authorization; pure simulation.
const vals=[0,1,2]; // false, unknown, true
function evalGuard(a,b,op){return op==="AND"?Math.min(a,b):Math.max(a,b)}
function decide(a,b,op,unique,permission,ready,prohibited){
 const g=evalGuard(a,b,op);
 return unique&&permission&&ready&&!prohibited&&g===2?"ELIGIBLE":"BLOCKED";
}
function run(){let n=0,fail=0,eligible=0;for(const a of vals)for(const b of vals)for(const op of ["AND","OR"])for(let m=0;m<16;m++){
 const flags=[1,2,4,8].map(k=>!!(m&k));
 const got=decide(a,b,op,...flags);
 const completions=x=>x===1?[false,true]:[x===2];
 const all=completions(a).flatMap(x=>completions(b).map(y=>op==="AND"?x&&y:x||y));
 const want=all.every(Boolean)&&m===7?"ELIGIBLE":"BLOCKED";
 n++;fail+=got!==want;eligible+=got==="ELIGIBLE";
 }return {n,fail,eligible,blocked:n-eligible}}

console.log(run());
