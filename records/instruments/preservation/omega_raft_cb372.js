// CB-372: symmetric continuous-time networks; states A0,A1,N.
// Equal stationary weights, N absorbing only for first-passage calculation.
const assert=require('node:assert/strict');
function solve(u,v,w){
 const d=(u+w)*(v+w)-w*w;
 return [(v+2*w)/d,(u+2*w)/d];
}
function close(a,b){assert.ok(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(b)))}
for(const w of [0.01,1,100]){
 const t=solve(1,1,w);close(t[0],1);close(t[1],1);
}
for(const w of [0.01,1,100]){
 const t=solve(0,2,w);close(t[0],1/w+1);close(t[1],1);
 // arithmetic-mean exit rate is 1 in both networks
 close((0+2)/2,1);
}
console.log(JSON.stringify({w:[0.01,1,100],lumpable:[1,1,1],hidden:[101,2,1.01],hidden_other:[1,1,1]},null,2));
