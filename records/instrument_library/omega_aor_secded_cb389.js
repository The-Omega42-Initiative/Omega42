// CB-389. Six native ternary phases; single error correction and double error detection.
function run(){
 const mod=x=>((x%3)+3)%3, rows=[];let a=[1,0],b=[0,1];for(let t=0;t<8;t++){rows.push(a);[a,b]=[b,a.map((x,i)=>mod(x+b[i]))]}
 const code=(i,n=6)=>rows.slice(0,n).map(([u,v])=>mod(u*Math.floor(i/3)+v*(i%3))),dist=(a,b)=>a.reduce((s,x,i)=>s+ +(x!==b[i]),0);
 const C=Array.from({length:9},(_,i)=>code(i)),C4=C.map(c=>c.slice(0,4));let checks=0;function check(v,m){if(!v)throw Error(m);checks++}
 let dmin=6;for(let i=0;i<9;i++)for(let j=i+1;j<9;j++)dmin=Math.min(dmin,dist(C[i],C[j]));check(dmin===4,"distance");
 // Exhaustive native phase-subset census (distinct phases 0..7).
 let subsets=[];for(let mask=1;mask<256;mask++){let ts=rows.map((_,i)=>i).filter(i=>mask&(1<<i));if(ts.length!==6)continue;let ds=Math.min(...C.slice(1).map((_,i)=>ts.reduce((s,t)=>s+ +(code(i+1,8)[t]!==0),0)));check(ds===4,"six distinct phases");subsets.push(ts)}
 let counts=Array.from({length:7},()=>({correct:0,reject:0,wrong:0,adaptiveCorrect:0,adaptiveReject:0,adaptiveWrong:0,early:0})), all={one:0,two:0,erasures:0}, costs=[];
 const decode=(w,cs)=>{let ix=cs.map((c,i)=>({i,d:dist(c,w)})).filter(z=>z.d<=1);return ix.length===1?ix[0].i:-1};
 for(let i=0;i<9;i++){
 let c=C[i];costs.push(c.reduce((s,v)=>s+(v===0?1:2),0));
 for(let z=0;z<729;z++){let w=Array.from({length:6},(_,j)=>Math.floor(z/3**j)%3),h=dist(c,w),d=decode(w,C);if(h<=1){check(d===i,"correct <=1");if(h===1)all.one++}if(h===2){check(d===-1,"double rejection");all.two++}
 let pref=w.slice(0,4),e=C4.findIndex(v=>dist(v,pref)===0),ad=e>=0?e:d;
 if(h<=2)check(ad===i||ad===-1,"adaptive no false state <=2");
 if(h<=1)check(ad===i,"adaptive correction");
 if(i===0){let r=counts[h];r[d===i?"correct":d===-1?"reject":"wrong"]++;r[ad===i?"adaptiveCorrect":ad===-1?"adaptiveReject":"adaptiveWrong"]++;if(e>=0)r.early++}
 }
 for(let mask=0;mask<64;mask++){let missing=rows.slice(0,6).map((_,j)=>j).filter(j=>mask&(1<<j));if(missing.length!==3)continue;check(C.filter(w=>w.every((v,j)=>missing.includes(j)||v===c[j])).length===1,"three erasures");all.erasures++}
 }
 let probs=[0.001,0.01,0.05,0.1].map(p=>{let r={p,correct:0,reject:0,wrong:0,adaptiveCorrect:0,adaptiveReject:0,adaptiveWrong:0,expectedSymbols:6};for(let h=0;h<=6;h++){let q=(p/2)**h*(1-p)**(6-h);for(let key of ["correct","reject","wrong","adaptiveCorrect","adaptiveReject","adaptiveWrong"])r[key]+=counts[h][key]*q;r.expectedSymbols-=2*counts[h].early*q}return r});
 return {checks,rows,C,dmin,sixPhaseSubsets:subsets.length,all,costs,meanCost:costs.reduce((a,b)=>a+b,0)/9,counts,probs}
}
console.log(JSON.stringify(run(),null,2));
