"use strict";
function exchange(k,t){let w=Math.sqrt(1+2*k),q=(Math.cos(t)+Math.cos(w*t))/2,r=(Math.cos(t)-Math.cos(w*t))/2,p=(-Math.sin(t)-w*Math.sin(w*t))/2,s=(-Math.sin(t)+w*Math.sin(w*t))/2;return {t,E1:(p*p+q*q)/2,E2:(s*s+r*r)/2,Ec:k*(q-r)**2/2,total:(p*p+q*q+s*s+r*r+k*(q-r)**2)/2}}
function census(){return [0,.1,.5,1].map(k=>{let max=0,err=0;for(let i=0;i<=10000;i++){let r=exchange(k,i*.01);max=Math.max(max,r.E2);err=Math.max(err,Math.abs(r.total-(1+k)/2));}return {k,max,err};});}
if(require.main===module){const r=census();if(r.some(x=>x.err>1e-12)||r[0].max!==0)throw Error("energy audit");console.log(JSON.stringify(r));}
module.exports={exchange,census};
