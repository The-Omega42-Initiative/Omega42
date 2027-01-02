// Independent checks via scalar recurrence and direct label pairs.
const U=[1,2,4,5,7,8];
function verify(ok){if(!ok) throw Error('counterexample');}
for(const units of [[1],[1,8],U]){
 const records=new Set();
 for(const u of units) for(let a=0;a<9;a++)for(let b=0;b<9;b++){
  let x=a,y=b*u%9,s='';
  for(let i=0;i<24;i++){s+=x;[x,y]=[y,(u*y+u*u*x)%9];}
  verify(x===a && y===b*u%9);
  records.add(s);
 }
 let n=units.length===1?9:units.length===2?11:12,good=[];
 for(let mask=0;mask<512;mask+=2){
  let codes=Array.from(records,s=>Array.from(s.slice(0,n),x=>(mask>>Number(x))&1).join(''));
  verify(new Set(codes.map(c=>c.slice(0,-1))).size<records.size);
  if(new Set(codes).size===records.size)good.push(mask);
 }
 verify(good.includes(30));
 console.log(records.size,n,good.length);
 if(n===12)verify(U.map(u=>[1,2,3,4].reduce((s,x)=>s|(1<<((x*u)%9)),0)).every(m=>good.includes(m))&&good.length===6);
}
for(const [m,seed] of [[15,[0,10,8,3,5,11,1,6,12,14,9,7,2]],[21,[0,7,4,1,15,19,16,6,8,9,10,12,2,20,3,17,14,11,18]],[27,[0,21,17,1,5,3,20,7,13,2,8,9,4,19,23,10,14,11,6,25,22,12,18,16,26]]]){
 let pairs=[0,1,2,3].map(()=>new Set());
 for(let x=0;x<m;x++)for(let y=0;y<m;y++){
  let i=(y+2*m-2*x)%m;
  let c=i<2?m+((Math.floor((2*x%m)*3/m)+3-i)%3):(x+m-seed[i-2])%m;
  verify(c>=0 && c<m+3);
  [x,y,y-x+m,y+x].forEach((v,j)=>pairs[j].add(c*m+v%m));
 }
 verify(pairs.every(p=>p.size===m*m));console.log(m,m+3,4*m*m);
}
