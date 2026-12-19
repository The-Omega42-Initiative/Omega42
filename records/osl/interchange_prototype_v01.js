// OmegaSL interchange reference prototype, v0.1; typed inputs only.
const mod=x=>((x%9)+9)%9;
const root=x=>Array.isArray(x)&&x.length===2&&x.every(v=>Number.isInteger(v)&&v>=0&&v<9);
function execute(m){
 if(!m||m.version!==1||m.act!=="REQUEST"||m.domain!=="Z9^2"||!root(m.state)||!Array.isArray(m.ops)||m.ops.some(o=>!["N","R","X","V","C","S","Y","H","F"].includes(o)))return {status:"REJECTED"};
 let s=m.state.slice();
 const step=([a,b])=>[b,mod(a+b)];
 for(const o of m.ops){
  if(o==="V"||o==="C")s=s.map(v=>mod(v*(o==="V"?2:3)));
  else if(o==="S")s=[s[0],mod(3*s[0]+s[1])];
  else for(let i=0;i<({N:1,R:23,X:12,Y:5,H:18,F:8}[o]);i++)s=step(s);
 }
 return {status:"COMPUTED",state:s};
}
function test(){
 let n=0,fail=0;
 const check=(a,b)=>{n++;if(JSON.stringify(a)!==JSON.stringify(b))fail++};
 for(let a=0;a<9;a++)for(let b=0;b<9;b++){
 const m={version:1,act:"REQUEST",domain:"Z9^2",state:[a,b],ops:[]};
 const expected={N:[b,mod(a+b)],R:[mod(b-a),a],X:[mod(-a),mod(-b)],V:[mod(2*a),mod(2*b)],C:[mod(3*a),mod(3*b)],S:[a,mod(3*a+b)],Y:[mod(3*a+5*b),mod(5*a+8*b)],H:[mod(7*a+b),mod(a+8*b)],F:[mod(4*a+3*b),mod(3*a+7*b)]};
 for(const o of Object.keys(expected))check(execute({...m,ops:[o]}),{status:"COMPUTED",state:expected[o]});
 check(execute({...m,ops:["N","R"]}),{status:"COMPUTED",state:[a,b]});
 check(execute({...m,ops:["V","V","V"]}),execute({...m,ops:["X"]}));
 for(const patch of [{version:2},{act:"ASSERT"},{domain:"R^2"},{state:[9,b]},{ops:["CAUSES"]}])check(execute({...m,...patch}),{status:"REJECTED"});
 }
 return {n,fail};
}

console.log(test());
