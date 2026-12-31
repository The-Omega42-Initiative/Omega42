const {audit}=require('./omega_linguistic_spectral_candidate.js');
let x=Array(24).fill(0);x[2]=1;x[7]=2;let sh=x.map((_,j)=>x[(j+23)%24]);let ng=x.map(v=>-v);
console.log(JSON.stringify([audit(x,sh),audit(x,ng),audit(x,x)]));
