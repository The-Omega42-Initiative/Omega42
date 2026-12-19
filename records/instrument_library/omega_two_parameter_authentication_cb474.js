"use strict";
function run(){let out=[];for(const m of [3,9,27,81]){let total=0,pass=0,pulse=0,nonprim=0,primitiveBlind=0;const mod=x=>(x%m+m)%m;function inv(x){let a=mod(x),b=m,p=1,q=0;while(b){let t=Math.floor(a/b);[a,b]=[b,a-t*b];[p,q]=[q,p-t*q]}if(a!==1)throw Error("unit");return mod(p)}function solve(a,b,c,e,y,z){let t=inv(a*e-b*c);return [mod(t*(y*e-b*z)),mod(t*(a*z-y*c))]}
for(let u=1;u<m;u++)if(u%3)for(let d=0;d<m;d++)for(let a=0;a<m;a++)for(let b=0;b<m;b++){let c=mod(u*a+d*b),e=mod(u*b+d*c),r;
if(a%3===0&&b%3===0){nonprim++;pulse++;let z=mod(c+1),y=mod(u*b+d*z),w=mod(u*z+d*y);r=solve(b,z,z,y,y,w)}
else if((a*c-b*b)%3!==0){pass++;r=solve(a,b,b,c,c,e)}
else{primitiveBlind++;pulse++;let z=mod(e+1),y=mod(u*c+d*z);r=solve(a,b,c,z,c,y)}
if(r[0]!==u||r[1]!==d)throw Error("decode");total++}
out.push({m,total,pass,pulse,nonprim,primitiveBlind});}return out}
console.log(JSON.stringify(run(),null,2));