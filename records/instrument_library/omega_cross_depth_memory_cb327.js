// CB-327 — cross-depth memory
function experiment(){
 let checks=0;const ck=(p,s)=>{if(!p)throw Error(s);checks++};
 const bit=(s,i)=>(s>>i)&1, pop=s=>s.toString(2).replace(/0/g,"").length;
 let rows=[];
 for(let n=3;n<=9;n+=3){
  const N=2**(n+1),E=s=>3*bit(s,0)+pop(s>>1);
  const gate=(s,i)=>{let mask=14<<i,c=bit(s,0),v=s&mask;return (!c&&v===mask)||(c&&v===0)?s^(mask|1):s};
  const shift=s=>(s&1)|((((s>>1)<<1)&((1<<n)-1))|((s>>n)&1))<<1;
  const invShift=s=>(s&1)|(((s>>2)|((s>>1&1)<<(n-1)))<<1);
  const F=s=>shift(gate(s,0)),back=s=>gate(invShift(s),0);
  let transitions=[[0,0],[0,0]],triples=Array.from({length:2},()=>[[0,0],[0,0]]),hist={},seen=new Uint8Array(N);
  for(let s=0;s<N;s++){let t=F(s),u=F(t);ck(back(t)===s,"inverse");ck(E(t)===E(s),"conservation");ck(invShift(shift(s))===s,"shift");
   for(let i=0;i<n-2;i++){ck(gate(gate(s,i),i)===s,"gate");ck(E(gate(s,i))===E(s),"cost")}
   transitions[bit(s,0)][bit(t,0)]++;triples[bit(s,0)][bit(t,0)][bit(u,0)]++;
   if(!seen[s]){let l=0,v=s;do{ck(!seen[v],"cycle");seen[v]=1;v=F(v);l++}while(v!==s);hist[l]=(hist[l]||0)+1}
  }
  const entropy=a=>{let t=a.reduce((x,y)=>x+y,0);return a.reduce((h,v)=>v?h-v/t*Math.log2(v/t):h,0)};
  let h1=0,h2=0;for(let b=0;b<2;b++){let counts=[0,0];for(let a=0;a<2;a++)for(let c=0;c<2;c++)counts[c]+=triples[a][b][c];h1+=counts.reduce((a,b)=>a+b,0)/N*entropy(counts);for(let a=0;a<2;a++)h2+=triples[a][b].reduce((a,b)=>a+b,0)/N*entropy(triples[a][b])}
  let keys=Array(N).fill(""),v=Array.from({length:N},(_,s)=>s),history=[];
  for(let len=1;len<=2*n+6;len++){let m=new Map();for(let s=0;s<N;s++){keys[s]+=bit(v[s],0);v[s]=F(v[s]);let c=m.get(keys[s])||[0,0];c[bit(v[s],0)]++;m.set(keys[s],c)}let h=0;for(let c of m.values())h+=c.reduce((a,b)=>a+b,0)/N*entropy(c);history.push({len,classes:m.size,nextEntropy:h});}
  // negative control: no exchange, only deep rotation, shallow unchanged.
  for(let s=0;s<N;s++){ck(bit(shift(s),0)===bit(s,0),"closed control");ck(E(shift(s))===E(s),"control conservation")}
  // same total and same shallow state, different next shallow state for n>=6
  let witness=null;if(n>=6){let a=14,b=2+4+16;ck(E(a)===E(b)&&bit(a,0)===bit(b,0),"matched initial");ck(bit(F(a),0)!==bit(F(b),0),"hidden influence");witness={a,b,Fa:F(a),Fb:F(b),E:E(a)}}
  rows.push({n,N,transitions,triples,conditionalH1:h1,conditionalH2:h2,memoryBits:h1-h2,hist,history,witness});
 }
 return {checks,rows};
}
console.log(JSON.stringify(experiment(),null,2));
