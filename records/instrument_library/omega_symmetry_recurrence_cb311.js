// CB-311 — recurrence regression and symmetry test
const {recurrence}=require("./omega_universal_recurrence_cb311.js");
const {core}=require("./omega_universal_core_cb307.js");
function symmetry(){
 let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};const ps=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)ps.push([i,j]);const edge=(a,b)=>1<<ps.findIndex(([i,j])=>i===Math.min(a,b)&&j===Math.max(a,b));const permute=(g,p)=>ps.reduce((h,[i,j],k)=>h|(g>>k&1?edge(p[i],p[j]):0),0);
 const G=[];for(let g=0;g<32768;g++){let d=Array(6).fill(0);ps.forEach(([i,j],k)=>{if(g>>k&1){d[i]++;d[j]++}});if(d.every(v=>v===3))G.push(g)}
 const perms=[];function gen(a,b){if(!b.length){perms.push(a);return}for(let i=0;i<b.length;i++)gen([...a,b[i]],b.filter((_,j)=>j!==i))}gen([],Array.from({length:6},(_,i)=>i));
 let rows=[];for(let g of G){let aut=perms.filter(p=>permute(g,p)===g),fixed=G.filter(h=>aut.every(p=>permute(h,p)===h));let T=0;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)if((g&(edge(i,j)|edge(i,k)|edge(j,k)))===(edge(i,j)|edge(i,k)|edge(j,k)))T++;
 ck(aut.length===(T===0?72:12),"automorphism order");ck(fixed.length===(T===0?1:2),"fixed graphs");if(T===0)ck(fixed[0]===g,"K33 obstruction");rows.push({T,automorphisms:aut.length,fixedGraphs:fixed.length})}
 return {checks,graphs:G.length,permutations:perms.length,summary:[0,2].map(T=>({T,count:rows.filter(r=>r.T===T).length,automorphisms:rows.find(r=>r.T===T).automorphisms,fixedGraphs:rows.find(r=>r.T===T).fixedGraphs}))};
}
function regression(recurrence,core,symmetry,old297,old306,inputs){
 let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};let runs=inputs.map(input=>({input,...recurrence(input,core)}));
 for(let [i,expected] of [[0,old297.out["2,3"]],[2,old306.rows.find(x=>x.sizes.join(",")==="2,2,2")]]){let a=runs[i];ck(a.states===String(expected.states)&&a.cycles===String(expected.cycles)&&a.longest===expected.longest,"summary regression");ck(Object.keys(a.hist).length===Object.keys(expected.hist).length,"support regression");for(let [p,c] of Object.entries(expected.hist))ck(a.hist[p]===String(c),"histogram regression")}
 ck(runs[1].longest===94824&&runs[1].cycles==="23331","diamond direct census");
 for(let bad of [{sizes:[0],modes:[[[]]]},{sizes:[1,1],modes:[[[1],[]]]},{sizes:[1,1,1,1],modes:[[[],[],[],[]]]},{sizes:[1],modes:[[[]],[[]]],trigger:"unknown"}]){let failed=false;try{recurrence(bad,core)}catch(e){failed=true}ck(failed,"invalid input")}
 let sym=symmetry();return {checks:checks+sym.checks+runs.reduce((a,x)=>a+x.checks,0),regressionChecks:checks,symmetry:sym,runs};
}
console.log(JSON.stringify(regression(recurrence,core,symmetry,require("./results-cb-297.json"),require("./results-cb-306.json"),[{"sizes":[2,3],"modes":[[[1],[0]]]},{"sizes":[1,2,1],"modes":[[[1,2],[0,2],[0,1]]]},{"sizes":[2,2,2],"modes":[[[1,2],[0],[0]],[[1],[0,2],[1]]],"trigger":"sum-zero"}]),null,2));
