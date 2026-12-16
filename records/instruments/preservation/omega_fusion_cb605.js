// CB605 typed address reconciliation: run from repository root.
const A=require(require('path').resolve('records/construct/seed_offsets.json'));
const B=require(require('path').resolve('records/instruments/preservation/primordial_actual_seed_offsets_cb602.json'));
const labels=Object.keys(A);
const partner=(bank,l)=>labels.find(k=>bank[k].every((x,i)=>x===-bank[l][i]));
const sigma=l=>({N3:'N6',N6:'N3',T2:'T3',T3:'T2'}[l]||l);
const e={};for(let k=1;k<=9;k++){e['P'+k]=k-1;e['N'+({3:6,6:3}[k]||k)]=k+12}
Object.assign(e,{PU:9,PD:10,T1:11,T2:12,NU:22,ND:23,T3:24,T4:25});
const eB=l=>e[sigma(l)];
if(new Set(labels.map(eB)).size!==26)throw Error('bijection');
for(let l of labels){if(partner(A,sigma(l))!==sigma(partner(B,l)))throw Error('conjugacy');if((eB(l)+13)%26!==eB(partner(B,l)))throw Error('B address polarity');if((e[l]+13)%26!==e[partner(A,l)])throw Error('A address polarity')}
console.log({labels:labels.length,changedPositions:labels.filter(l=>sigma(l)!==l),changedPartners:labels.filter(l=>partner(A,l)!==partner(B,l)),addressB:Object.fromEntries(labels.map(l=>[l,eB(l)]))});
