"use strict";
function run(){
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(x,m)=>(x%m+m)%m;
const out=[];
for(const m of [3,9,27,81]){
let h3={},h4={},bad=0,tests=0,ambiguous=0;
for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let d=0;d<m;d++){
 const c=mod(a+d*b,m),e=mod(b+d*c,m);
 const g3=gcd(b,m),g4=gcd(g3,c);
 // solve via enumeration at first three depths, algebraic congruence check at fourth
 let S3=[],S4=[];
 if(m<=27){for(let q=0;q<m;q++)if(mod(q*b-c+a,m)===0){S3.push(q);if(mod(q*c-e+b,m)===0)S4.push(q)}
 if(S3.length!==g3||S4.length!==g4||!S4.includes(d))throw Error("fiber");}
 if(g4!==gcd(gcd(a,b),m))throw Error("gcd");
 h3[g3]=(h3[g3]||0)+1;h4[g4]=(h4[g4]||0)+1;
 // decoder using one primitive multiplier after dividing shared gcd
 if(g4===1){let u=b%3?b:c,y=b%3?mod(c-a,m):mod(e-b,m);let q=0;while(mod(u*q-y,m)!==0)q++;if(q!==d)bad++;}
 else {ambiguous++;if(mod((d+m/g4)*b-c+a,m)||mod((d+m/g4)*c-e+b,m))throw Error("witness");}
 tests++;
}
if(bad)throw Error("decode");
out.push({m,tests,h3,h4,ambiguous,bad});
}
return out;}
console.log(JSON.stringify(run(),null,2));