// CB-938 batch 11 replay driver (written by Claude): singleton roundtrips with the axis frequencies
const {spectralAudit}=require('./omega_spectral_aperture.js');
let trips=0,ok=0;
for(const n of [3,9,27])for(let a=0;a<n;a++)for(let b=0;b<n;b++){trips++;const r=spectralAudit(n,[[1,0],[0,1]],'singleton',[a,b]);if(r.candidates.length===1&&r.candidates[0][0]===a&&r.candidates[0][1]===b)ok++;}
console.log({trips,ok});
console.log(spectralAudit(9,[[0,0]],'singleton'),spectralAudit(9,[[1,0]],'singleton'),spectralAudit(9,[[1,0],[0,1]],'unrestricted'));
