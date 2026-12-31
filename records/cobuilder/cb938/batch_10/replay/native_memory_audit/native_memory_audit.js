"use strict";
function census(){let hist={};for(let a=0;a<9;a++)for(let b=0;b<9;b++){let x=a,y=b,L=0;do{[x,y]=[y,(x+y)%9];L++}while(x!==a||y!==b);hist[L]=(hist[L]||0)+1}let pairs=new Set(),bad=0;for(let a=0;a<9;a++)for(let b=0;b<9;b++){let prev=(b-a+9)%9;pairs.add(prev+","+a);if((prev+a)%9!==b)bad++}return {hist,pairs:pairs.size,bad}}
if(require.main===module){const r=census();if(r.bad||r.pairs!==81)throw Error("memory");console.log(r);}
module.exports={census};
