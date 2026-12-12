// CB-401 bounded truth-table translation; annotated semantics, no NLP.
function experiment(){
 const checks=[]; const check=(name,ok)=>{checks.push([name,!!ok]);if(!ok)throw Error(name)};
 const worlds=Array.from({length:16},(_,i)=>Array.from({length:4},(_,j)=>(i>>j)&1));
 // Four Boolean slots: A(0), A(1), B(0), B(1). Explicitly annotated controlled semantics, no NLP.
 const f={
 all:w=>[0,1].every(i=>!w[i]||w[i+2]),
 some:w=>[0,1].some(i=>w[i]&&w[i+2]),
 none:w=>[0,1].every(i=>!w[i]||!w[i+2]),
 notall:w=>[0,1].some(i=>w[i]&&!w[i+2]),
 reverse:w=>[0,1].every(i=>!w[i+2]||w[i]),
 allnot:w=>[0,1].every(i=>!w[i]||!w[i+2])
 };
 const mask=fn=>worlds.reduce((n,w,i)=>n+(fn(w)?2**i:0),0);
 const masks=Object.fromEntries(Object.entries(f).map(([k,v])=>[k,mask(v)]));
 check("not all differs from none",masks.notall!==masks.none);
 check("all not equals none",masks.allnot===masks.none);
 check("direction matters",masks.all!==masks.reverse);
 check("all and notall complementary",(masks.all^masks.notall)===65535);
 check("some and none complementary",(masks.some^masks.none)===65535);
 check("empty A prevents existential import",f.all([0,0,0,0])&&!f.some([0,0,0,0]));
 // Native W3 capacity 729^2? W3=(Z/27)^2, 729; W6=(Z/729)^2, 531441.
 // encode every 16-bit truth table as pair mod 729; two consecutive native first-coordinate readings recover pair.
 let roundtrips=0,oneRead=new Set(),twoRead=new Set();
 for(let m=0;m<65536;m++){
  const a=m%729,b=Math.floor(m/729);
  const t=[b,(a+b)%729];
  if(a+729*t[0]!==m)throw Error("roundtrip");
  oneRead.add(a);twoRead.add(a+","+t[0]);roundtrips++;
 }
 check("all truth tables reconstruct",roundtrips===65536&&twoRead.size===65536);
 check("one read loses information",oneRead.size===729);
 check("depth six minimal for this encoding capacity",9**5<65536&&9**6>=65536);
 const result={masks,worlds:16,roundtrips,oneReadClasses:oneRead.size,twoReadClasses:twoRead.size,checks:checks.length};
 return result;
}
console.log(JSON.stringify(experiment(),null,2));
