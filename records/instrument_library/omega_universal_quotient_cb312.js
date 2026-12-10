// CB-312 — common-twin quotient adapter
function quotient(modes){
 if(!Array.isArray(modes)||![1,2].includes(modes.length))throw Error("one or two modes");
 const n=modes[0]?.length;if(!Number.isInteger(n)||n<1||n>24)throw Error("n 1..24");
 for(let g of modes){if(!Array.isArray(g)||g.length!==n)throw Error("size");for(let i=0;i<n;i++){let a=g[i];if(!Array.isArray(a)||new Set(a).size!==a.length||a.some(j=>!Number.isInteger(j)||j<0||j>=n||i===j))throw Error("adjacency")}for(let i=0;i<n;i++)for(let j of g[i])if(!g[j].includes(i))throw Error("asymmetry")}
 const groups=new Map();for(let i=0;i<n;i++){let key=modes.map(g=>g[i].slice().sort((a,b)=>a-b).join(",")).join("|");if(!groups.has(key))groups.set(key,[]);groups.get(key).push(i)}
 const classes=[...groups.values()],sizes=classes.map(c=>c.length),modeQuotients=modes.map(g=>classes.map((c,i)=>classes.flatMap((d,j)=>g[c[0]].includes(d[0])?[j]:[])));
 for(let k=0;k<modes.length;k++)for(let i=0;i<classes.length;i++)for(let j=0;j<classes.length;j++)for(let a of classes[i])for(let b of classes[j])if(modes[k][a].includes(b)!==modeQuotients[k][i].includes(j))throw Error("nonuniform block");
 return {classes,sizes,modes:modeQuotients,trigger:modes.length===1?"none":"sum-zero",eligible:classes.length<=3};
}
function solveGraph(modes,quotient,recurrence,core){const q=quotient(modes);if(!q.eligible)return {status:"BLOCKED",reason:"quotient exceeds three-class solver limit",quotient:q};return {status:"COMPUTED",quotient:q,result:recurrence({sizes:q.sizes,modes:q.modes,trigger:q.trigger},core)}}
module.exports={quotient,solveGraph};
