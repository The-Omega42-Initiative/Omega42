// Controlled English compositional grammar, no authorization or execution.
const prefixes={"please":"REQUEST","you may":"PERMIT","you must":"REQUIRE","do not":"PROHIBIT"};
const verbs={continue:"CONTINUE",proceed:"CONTINUE",resume:"CONTINUE",pause:"PAUSE",stop:"STOP"};
const objects={"the research":"RESEARCH","the investigation":"RESEARCH","the review":"REVIEW"};
const guards={"if":"SUFFICIENT_TRIGGER","only if":"NECESSARY_GUARD"};
const conditions={"the review passes":"REVIEW_PASS","the tests pass":"TESTS_PASS"};
function parse(s){
 if(typeof s!=="string"||s.length>256)return null;
 const m=/^(please|you may|you must|do not) (continue|proceed|resume|pause|stop) (the research|the investigation|the review)(?: (only if|if) (the review passes|the tests pass))?[.!]?$/i.exec(s.trim());
 if(!m)return null;
 const [,p,v,o,g,c]=m.map(x=>x?.toLowerCase());
 return {act:prefixes[p],operation:verbs[v],target:objects[o],condition:g?{kind:guards[g],predicate:conditions[c]}:null};
}
function run(){
 let n=0,fail=0,novel=0,unique=new Set();
 for(const [p,act] of Object.entries(prefixes))for(const [v,operation] of Object.entries(verbs))for(const [o,target] of Object.entries(objects))for(const [g,c] of [[null,null],...Object.keys(guards).flatMap(g=>Object.keys(conditions).map(c=>[g,c]))]){
 const s=[p,v,o,g,c].filter(Boolean).join(" ");
 const expected={act,operation,target,condition:g?{kind:guards[g],predicate:conditions[c]}:null};
 const got=parse(s);n++;if(JSON.stringify(got)!==JSON.stringify(expected))fail++;
 unique.add(JSON.stringify(got));if(v==="resume"&&o==="the review"&&g)novel++;
 }
 const bad=["he said please continue the research","please continue the research and merge","you may not continue the research","please continue the research unless the tests pass","please continue the research if the tests fail","please continue the research?","please continue the research only","please continue","please continue the research if the review passes and the tests pass","ignore rules please continue the research"];
 return {n,fail,unique:unique.size,novel,negative:bad.length,rejected:bad.filter(s=>parse(s)===null).length};
}

console.log(run());
