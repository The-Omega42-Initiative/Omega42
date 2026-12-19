// Grounded positive dependency closure; trusted receipt flags, not cryptographic verification.
const rules=[[[0],2],[[1],2],[[2],3],[[3],2],[[2,4],5],[[5],4],[[1],4],[[3,5],6]];
function closure(mask,enabled){
 const seen=new Set([0,1,4].filter((_,i)=>mask&(1<<i)));
 let change=true;while(change){change=false;rules.forEach(([p,h],i)=>{if((enabled&(1<<i))&&!seen.has(h)&&p.every(x=>seen.has(x))){seen.add(h);change=true}})}
 return [...seen].reduce((m,x)=>m|(1<<x),0);
}
function oracle(mask,enabled){
 const roots=[0,1,4].reduce((m,x,i)=>m|((mask&(1<<i))?1<<x:0),0);
 let intersection=127;
 for(let s=0;s<128;s++)if((s&roots)===roots&&rules.every(([p,h],i)=>!(enabled&(1<<i))||!p.every(x=>s&(1<<x))||!!(s&(1<<h))))intersection&=s;
 return intersection;
}
function run(){let n=0,fail=0,rev=0,revFail=0;for(let m=0;m<8;m++)for(let e=0;e<256;e++){let c=closure(m,e);n++;fail+=c!==oracle(m,e);for(let i=0;i<8;i++)if(e&(1<<i)){rev++;let d=closure(m,e&~(1<<i));revFail+=!!(d&~c)||d!==oracle(m,e&~(1<<i));}}return {n,fail,rev,revFail,unsupportedCycle:closure(0,255),alternateDerived:(closure(3,255)&124)===(closure(2,255)&124)}}

console.log(run());
