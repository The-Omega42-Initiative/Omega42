'use strict';
const mod=(x,m)=>(x%m+m)%m;
let checks=0;const ck=x=>{if(!x)throw Error('failed');checks++};
const T=([a,b],m)=>[b,mod(a+b,m)];
const N=([a,b],m)=>mod(a*a+a*b-b*b,m);
const census=[];
for(let k=1;k<=4;k++){const m=3**k,L=8*3**(k-1);let seen=new Set(),periods={};for(let a=0;a<m;a++)for(let b=0;b<m;b++){let x=[a,b],y=T(x,m);ck(N(y,m)===mod(-N(x,m),m));ck(mod(y[1]-y[0],m)===a&&y[0]===b);ck(T([a%3,b%3],3).every((z,i)=>z===y[i]%3));if(seen.has(a*m+b))continue;let n=0;while(!seen.has(x[0]*m+x[1])){seen.add(x[0]*m+x[1]);x=T(x,m);n++}ck(x[0]===a&&x[1]===b);periods[n]=(periods[n]||0)+1;}ck(seen.size===m*m);ck(Math.max(...Object.keys(periods).map(Number))===L);census.push({k,m,periods});}
console.log(JSON.stringify({checks,census}));