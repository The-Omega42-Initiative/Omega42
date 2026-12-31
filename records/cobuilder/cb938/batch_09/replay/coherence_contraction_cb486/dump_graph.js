// Loads the CB486 penrose()/grid() generators (lines 4-8 of the copied source), exposes vertex keys, dumps JSON.
const fs=require('fs');let src=fs.readFileSync(__dirname+'/omega_penrose_stress_cb486.js','utf8').split('\n').slice(3,8).join('\n');
src=src.replace('return {n:vs.size,edges:[...es.values()]};}','return {n:vs.size,edges:[...es.values()],keys:[...vs.keys()],E};}');
eval(src+';globalThis.penrose=penrose;globalThis.grid=grid;');
const P=penrose(3);P.xy=P.keys.map(k=>k.split(',').map(Number).reduce((p,v,i)=>[p[0]+v*P.E[i][0],p[1]+v*P.E[i][1]],[0,0]));
const G=grid(P.n);const w=Math.ceil(Math.sqrt(G.n));G.xy=Array.from({length:G.n},(_,i)=>[i%w,Math.floor(i/w)]);
fs.writeFileSync(__dirname+'/graphs.json',JSON.stringify({penrose:{n:P.n,edges:P.edges,xy:P.xy},square:{n:G.n,edges:G.edges,xy:G.xy}}));
console.log(P.n,P.edges.length,G.n,G.edges.length);
