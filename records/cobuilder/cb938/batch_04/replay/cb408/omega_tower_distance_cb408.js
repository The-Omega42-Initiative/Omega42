// CB-408 native tower distance via linearity; finite census k=1..4.
function study(){
let results=[];
for(let k=1;k<=4;k++){
 const q=3**k,P=8*3**(k-1),hist={},byVal={};
 for(let a=0;a<q;a++)for(let b=0;b<q;b++){
  if(!a&&!b)continue;
  let x=a,y=b,z=0,v=0;
  while(a%3**(v+1)===0&&b%3**(v+1)===0)v++;
  for(let t=0;t<P;t++){if(x===0)z++;[x,y]=[y,(x+y)%q]}
  if(x!==a||y!==b)throw Error("period");
  const d=P-z;hist[d]=(hist[d]||0)+1;
  if(z!==2*3**v)throw Error("zero law");
  byVal[v]=(byVal[v]||0)+1;
 }
 const min=Math.min(...Object.keys(hist).map(Number));
 if(min!==3*P/4)throw Error("distance");
 results.push({k,q,P,states:q*q,differenceHistogram:hist,min,correct:Math.floor((min-1)/2),byVal});
}
return results
}
console.log(JSON.stringify(study(),null,2));
