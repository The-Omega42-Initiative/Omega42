// CB-413 ranks archived rounded in-sample R², not M362 entropy or a fresh folding simulation.
function select(data){const base=data.R2_Q_count[0],rank=Object.entries(data.R2_Q_plus_one_named_contact).map(([contact,r2])=>({contact,r2,gain:+(r2-base).toFixed(4),remainingVarianceFraction:+((r2-base)/(1-base)).toFixed(6)})).sort((a,b)=>b.r2-a.r2);const signature=data.R2_native_contact_signature[0],combined=data.R2_signature_and_nonnative_HH[0];return {base,rank,signatureIncrement:+(combined-signature).toFixed(4),signatureRemainingFraction:+((combined-signature)/(1-signature)).toFixed(6)}}
const data={
  "transition_region_classes": 29499,
  "R2_Q_count": [
    0.0572,
    5
  ],
  "R2_energy": [
    0.0192,
    5
  ],
  "R2_Q_and_energy": [
    0.2251,
    17
  ],
  "R2_native_contact_signature": [
    0.8707,
    83
  ],
  "R2_signature_and_nonnative_HH": [
    0.8792,
    114
  ],
  "R2_Q_plus_one_named_contact": {
    "0-9": 0.0851,
    "0-11": 0.1182,
    "0-13": 0.1999,
    "1-4": 0.3298,
    "1-6": 0.0838,
    "2-13": 0.2451,
    "6-9": 0.2443
  }
};
console.log(JSON.stringify(select(data),null,2));
