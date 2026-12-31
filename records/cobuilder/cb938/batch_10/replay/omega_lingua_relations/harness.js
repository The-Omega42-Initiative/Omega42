const {profile,compare}=require('./omega_lingua_relations.js');
const E=['p','q'],R=['r','s'];let all=[];for(const s of E)for(const r of R)for(const t of E)all.push([s,r,t]);
let ok=0;for(let m=0;m<256;m++){let sub=all.filter((_,i)=>m>>i&1);if(sub.length===0){ok++;continue}let P=profile(sub);let rec=[];P.channels.forEach(c=>c.matrix.forEach((row,i)=>row.forEach((v,j)=>{if(v)rec.push(JSON.stringify([P.nodes[i],c.relation,P.nodes[j]]))})));if(rec.sort().join()===sub.map(e=>JSON.stringify(e)).sort().join())ok++}
console.log(JSON.stringify({subsets:256,ok,reversal:compare([['p','r','q']],[['q','r','p']]).equal,duplicate:compare([['p','r','q'],['p','r','q']],[['p','r','q']]).equal}));
