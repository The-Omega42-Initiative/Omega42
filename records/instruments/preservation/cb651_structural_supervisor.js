const supervisor=function supervisor(contract){
const {depth,e,s,channels}=contract;
if(!Number.isSafeInteger(depth)||depth<2||depth>10000||![e,s].every(x=>Number.isSafeInteger(x)&&x>=0&&x<=10000)||!Array.isArray(channels)||new Set(channels).size!==channels.length||channels.some(x=>!["Q0","Q1","O","a","b","a+b","a+2b"].includes(x)))throw Error("unsupported contract");
const m=2*e+s+1,plans=[];
const has=xs=>xs.every(x=>channels.includes(x));
if(has(["Q0","Q1","O"]))plans.push({id:"structural-cancellation",cost:3*m+1,certificate:"exact within restricted Q0,Q1,O",execution:"cb650 generator"});
if(has(["Q0","Q1"]))plans.push({id:"fixed-quadratic",cost:6*m,certificate:"exact fixed within Q0,Q1,O",schedule:{Q0:m,Q1:m}});
const linear=["a","b","a+b","a+2b"].filter(x=>channels.includes(x));
for(let d=2;d<=linear.length;d++){let n=Math.max(d,Math.ceil(d*m/(d-1)));let schedule=Object.fromEntries(linear.slice(0,d).map((q,i)=>[q,Math.floor(n/d)+(i<n%d?1:0)]));plans.push({id:"balanced-linear-"+d,cost:n,certificate:"fixed schedule distance >= 2e+s+1",schedule})}
plans.sort((a,b)=>a.cost-b.cost||a.id.localeCompare(b.id));return {status:plans.length?"certified-plan":"unresolved-by-catalogue",resource:"synthetic acquisition units: linear/O=1,Q=3",optimalAmongCatalogue:plans[0]?.cost??null,selected:plans.filter(x=>x.cost===plans[0]?.cost),alternatives:plans,globalMixedChannelOptimality:"not asserted",executionScope:"planning only; structural generator separately available"};
};
const test=function test(supervisor){let c=0;for(let e=0;e<=10;e++)for(let s=0;s<=10;s++){const m=2*e+s+1;for(let [channels,w] of [[["Q0","Q1","O"],3*m+1],[["Q0","Q1"],6*m],[["Q0","Q1","O","a","b","a+b","a+2b"],Math.max(2,Math.ceil(4*m/3))],[["a","b"],2*m],[["O"],null]]){let r=supervisor({depth:2,e,s,channels});if(r.optimalAmongCatalogue!==w)throw Error(JSON.stringify({e,s,channels,w,r}));c++}}return {cases:c,example:supervisor({depth:20,e:2,s:3,channels:["Q0","Q1","O","a","b","a+b","a+2b"]})}};
if(require.main===module)console.log(JSON.stringify(test(supervisor),null,2));
module.exports={supervisor};
