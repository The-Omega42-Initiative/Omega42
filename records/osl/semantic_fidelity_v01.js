// Finite-model semantic equivalence, two individuals, two unary predicates.
const models=Array.from({length:16},(_,m)=>({P:[!!(m&1),!!(m&2)],Q:[!!(m&4),!!(m&8)]}));
const E=(f,m,x=0)=>{switch(f[0]){case"P":case"Q":return m[f[0]][x];case"not":return !E(f[1],m,x);case"and":return E(f[1],m,x)&&E(f[2],m,x);case"or":return E(f[1],m,x)||E(f[2],m,x);case"imp":return !E(f[1],m,x)||E(f[2],m,x);case"all":return [0,1].every(i=>E(f[1],m,i));case"some":return [0,1].some(i=>E(f[1],m,i));default:throw Error("unknown")}};
const p=["P"],q=["Q"],n=a=>["not",a],a=x=>["all",x],s=x=>["some",x],and=(x,y)=>["and",x,y],or=(x,y)=>["or",x,y],imp=(x,y)=>["imp",x,y];
const pairs=[
["quantifier dual",n(a(p)),s(n(p)),true],
["existential dual",n(s(p)),a(n(p)),true],
["implication",a(imp(p,q)),a(or(n(p),q)),true],
["commutativity",s(and(p,q)),s(and(q,p)),true],
["universal conjunction",a(and(p,q)),and(a(p),a(q)),true],
["existential disjunction",s(or(p,q)),or(s(p),s(q)),true],
["all vs some",a(p),s(p),false],
["not all vs none",n(a(p)),a(n(p)),false],
["direction",a(imp(p,q)),a(imp(q,p)),false],
["shared witness",s(and(p,q)),and(s(p),s(q)),false],
["scope",a(or(p,q)),or(a(p),a(q)),false],
["polarity",s(p),n(s(p)),false]];
function run(){return pairs.map(([name,f,g,expected])=>{let diffs=models.map((m,i)=>E(f,m)!==E(g,m)?i:-1).filter(i=>i>=0);return {name,expected,equal:!diffs.length,diffs,pass:expected===!diffs.length}})}

console.log(JSON.stringify(run(),null,2));
