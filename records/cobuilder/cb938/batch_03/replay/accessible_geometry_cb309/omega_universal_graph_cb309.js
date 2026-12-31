// CB-309 — shared graph module v0.1
function graphCore(n=6){
 if(!Number.isInteger(n)||n<1||n>7)throw Error("n 1..7");
 const pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 const edge=(i,j)=>{let k=pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));if(k<0)throw Error("invalid edge");return 1<<k};
 const valid=g=>{if(!Number.isInteger(g)||g<0||g>=2**pairs.length)throw Error("invalid graph");return g};
 const adjacency=g=>{valid(g);let a=Array.from({length:n},()=>[]);pairs.forEach(([i,j],k)=>{if(g>>k&1){a[i].push(j);a[j].push(i)}});return a};
 const tris=[],proposals=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){tris.push(edge(i,j)|edge(i,k)|edge(j,k));for(let l=k+1;l<n;l++){let match=[edge(i,j)|edge(k,l),edge(i,k)|edge(j,l),edge(i,l)|edge(j,k)];for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)proposals.push({a:match[a],b:match[b],donors:[i,j]})}}
 const triangleCount=g=>{valid(g);return tris.filter(t=>(g&t)===t).length};
 const switchGraph=(g,p)=>{valid(g);let a=g&p.a,b=g&p.b;return (a===p.a&&b===0)||(b===p.b&&a===0)?g^p.a^p.b:g};
 const twins=g=>{let a=adjacency(g),groups=new Map();a.forEach((v,i)=>{let k=v.join(",");if(!groups.has(k))groups.set(k,[]);groups.get(k).push(i)});return [...groups.values()]};
 const forman=g=>{let a=adjacency(g);return pairs.filter(([i,j])=>a[i].includes(j)).reduce((s,[i,j])=>s+4-a[i].length-a[j].length+3*a[i].filter(k=>a[j].includes(k)).length,0)};
 return {n,pairs,edge,adjacency,triangleCount,switchGraph,twins,forman,proposals};
}
module.exports={graphCore};
