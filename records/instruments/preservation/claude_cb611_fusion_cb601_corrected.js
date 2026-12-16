// CB611 Claude: corrected successor of the preserved CB601 witness (ChatGPT), which threw
// ReferenceError: ord2 is not defined at its regression line. Only change: the regression line
// compares ord(2) and ord(4) directly. Run from repository root:
// node records/instruments/preservation/claude_cb611_fusion_cb601_corrected.js
const o=require(require('path').resolve('records/construct/seed_offsets.json'));
for(let m of [9,27,81,243]){
 const mod=x=>(x%m+m)%m,ord=u=>{let x=u,n=1;while(x!==1){x=mod(x*u);n++}return n};
 let A=[1,0,0,1],P=0,scalars=[];do{if(A[1]===0&&A[2]===0&&A[0]===A[3])scalars.push([P,A[0]]);A=[A[1],mod(A[0]+A[1]),A[3],mod(A[2]+A[3])];P++}while(A.join()!=="1,0,0,1");
 let inv=(m+1)/2,hits=0,comm=0,correct=0;for(let a=0;a<m;a++)for(let b=0;b<m;b++){if(mod(10*a)===a&&mod(10*b)===b)hits++;if(mod(2*(a+b))===mod(mod(2*a)+mod(2*b)))comm++;if(mod(2*inv*a)===a&&mod(2*inv*b)===b)correct++}
 let bank=new Set(Object.values(o).map(v=>v.map(mod).join(",")));let matches=Object.entries(o).filter(([l,v])=>bank.has(v.map(x=>mod(2*x)).join(","))).map(x=>x[0]);
 console.log({m,inv,ord2:ord(2),ord4:ord(4),P,scalars,oldReturnFixed:hits,correct,comm,matches});
 if(hits!==81||correct!==m*m||ord(2)!==2*m/3||ord(4)!==m/3||P!==8*m/3||scalars.length!==2)throw Error("regression");
}
console.log('CB601 regression PASS for m = 9, 27, 81, 243');
