"use strict";
function decode(u,y,m){let a=u,b=m,x=1,z=0;while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[x,z]=[z,x-q*z]}if(a!==1)throw Error("not unit");return ((x*y)%m+m)%m}
function run(){const out=[];for(const m of [3,9,27,81]){let total=0,pulses=0,counts={},fixed=0;
for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let d=0;d<m;d++){
// Observer reads a,b before choosing pulse; no access to hidden c or d.
const p=(b%3===0&&a%3===0)?1:0;
const c=(a+d*b)%m,z=(c+p)%m;let found,reads;
if(b%3){found=decode(b,(z-p-a+m)%m,m);reads=3;}
else{const e=(b+d*z)%m;found=decode(z,(e-b+m)%m,m);reads=4;}
if(found!==d)throw Error("decode");pulses+=p;counts[reads]=(counts[reads]||0)+1;total++;
if(b%3||(c+1)%3)fixed++;
}
if(pulses!==m**3/9||fixed!==8*m**3/9)throw Error("census");
out.push({m,total,pulses,counts,fixed});}return out;}
console.log(JSON.stringify(run(),null,2));