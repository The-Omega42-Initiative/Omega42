// CB-383, ChatGPT. Execute with Node. Uniform prior, noiseless consecutive observations.
function run(){
 const S=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]),T=([a,b])=>[b,(a+b)%9],O=x=>+[0,2,3,4].includes(x[0]);
 const histories=S.map(s=>{let h=[];for(let i=0;i<24;i++){h.push(O(s));s=T(s)}return h.join("")});
 const h0=S.map(s=>{let h=[];for(let i=0;i<24;i++){h.push(+(s[0]%3===0));s=T(s)}return h.join("")});
 const counts=h=>{let m=new Map();for(let v of h)m.set(v,(m.get(v)||0)+1);return [...m.values()]};
 const entropy=c=>c.reduce((a,n)=>a+n/81*Math.log2(n),0);
 let table=[];for(let d=0;d<=9;d++){let c=counts(histories.map(h=>h.slice(0,d)));table.push({depth:d,classes:c.length,conditionalEntropy:entropy(c),identified:c.filter(n=>n===1).length,maxFiber:Math.max(...c)})}
 let control=counts(h0),checks=0;function check(b){if(!b)throw Error("assertion failed");checks++}
 check(table[0].classes===1);check(table[9].classes===81);check(table[9].conditionalEntropy===0);check(table.every((r,i)=>!i||r.conditionalEntropy<=table[i-1].conditionalEntropy+1e-12));check(control.reduce((a,b)=>a+b,0)===81);check(control.length<81);
 // All histories of the restricted channel distinguish only the origin mod 3 and four projective lines in F3^2.
 check(control.length===5);check(control.sort((a,b)=>a-b).join(",")==="9,18,18,18,18");
 // Information cannot decrease under perfect cumulative observation; no universal equal-and-opposite shadow.
 const gains=table.slice(1).map((r,i)=>table[i].conditionalEntropy-r.conditionalEntropy);
 check(gains.every(x=>x>=-1e-12));check(Math.abs(gains.reduce((a,b)=>a+b,0)-Math.log2(81))<1e-12);
 return {checks,table,restricted:{classes:control.length,fiberSizes:control,conditionalEntropy:entropy(control)},gains};
}
console.log(JSON.stringify(run(),null,2));
