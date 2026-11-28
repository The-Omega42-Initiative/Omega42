export function endogenousAgency(){
const W=Array.from({length:81},(_,i)=>[i%9,Math.floor(i/9)]),mod=x=>(x%9+9)%9,N=([a,b])=>mod(a*a+a*b-b*b),J=x=>mod(N(x)**2),A=([a,b])=>[b,mod(a+b)],hist={},ties={};let checks=0;
for(const x of W){let y=x;for(let i=0;i<24;i++){if(J(y)!==J(x))throw Error('invariant');y=A(y);checks++}hist[J(x)]=(hist[J(x)]||0)+1;const actions=W.filter(b=>J(A(x).map((v,i)=>mod(v+b[i])))===J(x));ties[actions.length]=(ties[actions.length]||0)+1;}
return {schema:'omega42.endogenous.agency.v1',hist,ties,checks,boundary:'Invariant preservation is a selected objective; no derivation of intrinsic preference, agency or experience.'};
}