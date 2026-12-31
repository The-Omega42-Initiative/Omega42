// CB-405 finite ambiguity and native closure controls
function study(){
const checks=[];function check(n,v){if(!v)throw Error(n);checks.push(n)}
// two people, relation L(i,j) stored at 2*i+j.
let weak=0,strong=0;for(let w=0;w<16;w++){let a=[0,1].every(i=>[0,1].some(j=>w&(1<<(2*i+j))));let b=[0,1].some(j=>[0,1].every(i=>w&(1<<(2*i+j))));if(a)weak|=1<<w;if(b)strong|=1<<w}
const pop=x=>Array.from({length:16},(_,i)=>(x>>i)&1).reduce((a,b)=>a+b,0);
check("strong entails weak",(strong&weak)===strong);check("strict difference",pop(weak&~strong)===2);
function classify(evidence,readings){const n=readings.filter(r=>r&evidence).length;return n===0?"INCONSISTENT":n===readings.length?"ALL COMPATIBLE":"SOME COMPATIBLE"}
check("ambiguous remains",classify(65535,[weak,strong])==="ALL COMPATIBLE");
check("countermodel resolves",classify(weak&~strong,[weak,strong])==="SOME COMPATIBLE");
check("neither",classify(65535^weak,[weak,strong])==="INCONSISTENT");
// native closure check: three readings a,b,c must satisfy c=a+b mod 9
let good=0,bad=0,detected=0,ambiguous=0;
for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let c=0;c<9;c++){if((c-a-b+18)%9===0)good++;else bad++}
for(let a=0;a<9;a++)for(let b=0;b<9;b++){let v=[a,b,(a+b)%9];for(let i=0;i<3;i++)for(let d=1;d<9;d++){let q=v.slice();q[i]=(q[i]+d)%9;if((q[2]-q[0]-q[1]+18)%9!==0)detected++;let repairs=0;for(let j=0;j<3;j++)for(let e=1;e<9;e++){let r=q.slice();r[j]=(r[j]+e)%9;if((r[2]-r[0]-r[1]+18)%9===0)repairs++}if(repairs===3)ambiguous++}}
check("closure census",good===81&&bad===648);check("single substitutions detected",detected===1944);check("three repairs",ambiguous===1944);
// mod9 cannot discriminate integer sums differing by 9
check("modular alias",(2+5-16)%9===0&&2+5!==16);
return {weakMask:weak,strongMask:strong,weakWorlds:pop(weak),strongWorlds:pop(strong),distinguishingWorlds:pop(weak&~strong),witnesses:Array.from({length:16},(_,i)=>i).filter(i=>(weak&~strong)&(1<<i)),good,bad,detected,ambiguous,checks:checks.length}
}
console.log(JSON.stringify(study(),null,2));
