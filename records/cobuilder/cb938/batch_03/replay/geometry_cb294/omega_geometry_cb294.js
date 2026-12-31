'use strict';
let checks=0;const ck=x=>{if(!x)throw Error('assert');checks++};
const mod=(x,m)=>(x%m+m)%m;
const P=([a,b])=>[2*a+b,a+b];
let a=1n,b=0n,f=0n,g=1n;
for(let n=0;n<=80;n++){ck(a===g&&b===f);ck(a*a-a*b-b*b===1n);[a,b]=[2n*a+b,a+b];[f,g]=[f+g,f+2n*g];}
const census=[];
for(let k=1;k<=4;k++){let m=3**k,L=4*3**(k-1),seen=new Set(),hist={};for(let a=0;a<m;a++)for(let b=0;b<m;b++){let x=a,y=b;if(seen.has(x*m+y))continue;let n=0;do{seen.add(x*m+y);[x,y]=P([x,y]).map(z=>mod(z,m));n++;}while(x!==a||y!==b);hist[n]=(hist[n]||0)+1;ck(L%n===0);}ck(seen.size===m*m);ck(Math.max(...Object.keys(hist).map(Number))===L);census.push({k,m,hist});}
console.log(JSON.stringify({checks,census}));