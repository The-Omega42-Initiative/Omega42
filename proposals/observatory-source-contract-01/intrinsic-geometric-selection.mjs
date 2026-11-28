export function intrinsicGeometricSelection(){
const S=[0,1,2,4,5,7,8,10,11],mom=[];for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)for(let z=-1;z<=1;z++){const k=[x,y,z],w=k.filter(Boolean).length;if(w)mom.push({k,w,frequency:w+1})}
const slots=[];for(let c=0;c<4;c++)for(const r of S)for(const s of S)slots.push({c,r,s,d:r-s});
const used=new Set(),mapping=[];for(const m of mom)for(let p=0;p<2;p++){const i=slots.findIndex((v,i)=>v.d===m.frequency&&!used.has(i));if(i<0)throw Error('capacity');used.add(i);mapping.push({...m,p,i,...slots[i]})}
const counts=[1,2,3].map(w=>mom.filter(m=>m.w===w).length),caps=[2,3,4].map(d=>slots.filter(v=>v.d===d).length);
let checks=0;for(const m of mapping)for(const a of [[1,0,0],[0,1,0],[0,0,1]])for(const b of [[1,0,0],[0,1,0],[0,0,1]]){const dot=v=>v.reduce((s,x,i)=>s+x*m.k[i],0),mod=x=>(x%3+3)%3;if(mod(dot(a)+dot(b))!==mod(dot(a.map((x,i)=>x+b[i]))))throw Error('character');checks++}
if(counts.join()!= '6,12,8'||used.size!==52)throw Error('census');
return {schema:'omega42.intrinsic.geometric.selection.v1',counts,caps,rank:used.size,characterChecks:checks,mapping,obstruction:{reason:'Any componentwise conjugation by spatial unitaries commuting with simple-spectrum K is diagonal. Each transition carries one character. All 24 exact frequency-3 slots must be used, and each copy contains two length-3 chains of four eigenstates. No native character assignment established.'},boundary:'Constructed linear translation action by imported momentum labels; not a native algebra automorphism or intrinsic selection.'};
}