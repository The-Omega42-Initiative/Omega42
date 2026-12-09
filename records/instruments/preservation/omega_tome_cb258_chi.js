'use strict';
let n=0; const ck=x=>{if(!x)throw Error("failed");n++};
for(let m=2;m<=27;m++)for(let k=2;k<=27;k++)for(let l=0;l<=20;l++){const a=l/20;ck(Math.abs(a*k/(m+k-1)-a/m-a*(k-1)*(m-1)/(m*(m+k-1)))<1e-12)}
let h={};for(let a=0;a<9;a++)for(let b=0;b<9;b++){if(!a&&!b)continue;let x=a,y=b,w=0;for(let t=0;t<24;t++){w+=x!==0;[x,y]=[y,(x+y)%9]}h[w]=(h[w]||0)+1;}
ck(h[18]===8&&h[22]===72&&Object.keys(h).length===2);console.log({checks:n,h});