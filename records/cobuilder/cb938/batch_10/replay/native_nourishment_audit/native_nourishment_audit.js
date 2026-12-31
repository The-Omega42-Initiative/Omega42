"use strict";
function census(m){const mod=x=>((x%m)+m)%m;let seen=new Set(),orbits=[],normErrors=0,chargeChanges=0;for(let a=0;a<m;a++)for(let b=0;b<m;b++){let n=mod(a*a+a*b-b*b),c=mod(a+b);if(mod(b*b+b*c-c*c+n)!==0)normErrors++;if(Number(a!==0)+Number(b!==0)!==Number(b!==0)+Number(c!==0))chargeChanges++;let x=a,y=b,L=0;while(!seen.has(x*m+y)){seen.add(x*m+y);[x,y]=[y,mod(x+y)];L++}if(L)orbits.push(L)}return {m,states:m*m,orbits:orbits.sort((a,b)=>a-b),normErrors,chargeChanges}}
if(require.main===module){const r=[3,9,27,81].map(census);if(r.some(x=>x.normErrors))throw Error("norm");console.log(JSON.stringify(r));}
module.exports={census};
