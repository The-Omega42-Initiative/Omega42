# ΩSPECTRUM V — Beyond the Resolution Barrier
Living paper v1.0, 22 December 2026. EXTEND IV; REUSE CB326/329. Protocol, handover, IV and relevant CB326/329 excerpts reopened.
## Barrier and adopted aperture
For q=3^k, x in W_(k+1), canonical representatives x=x0+q(u,v), x0=pi(x), u,v in F3. Projection-compatible dynamics cannot reveal digits (CB326/329). Adopt direct depth-sensitive digit measurements; this is not a native physical channel or derivation of one. Conditional on x0 there are nine possibilities, uniform entropy log2 9.
## Optimal ternary measurement code
C(u,v)=(u,v,u+v,u+2v) mod3. Four projective rows; any nonzero difference has exactly one zero coordinate, hence distance exactly3. Unique nearest decoder corrects one substitution, or two known erasures. Four ternary symbols optimal for nine messages and one arbitrary substitution: disjoint radius-one balls require 9(1+2n)<=3^n, fails n=1,2,3; n=4 works. Standard ternary simplex code, not novel coding theorem. Compared with six symbols for triple repetition of two digits, one-third fewer. Assumes true shallow x0, known depth and independent access to four correct underlying quantities before bounded faults. Computing parity from already corrupted digits cannot repair acquisition error.
## Executed census
k=1..5, enumerate a,b=0..3q-1; compute u=floor(a/q),v=floor(b/q); reconstruct via a%q+q*u and b%q+q*v. Counts 81,729,6561,59049,531441, total597861, zero failures. For each depth enumerate 9 words*4 positions*2 substitutions=72, compare distances to all nine words; unique original within radius1 in every case, 360 repeated checks across depths, 72 distinct patterns. No physical channel, no full-state noisy census, no correlated fault test. 
## Next
Seek realizable depth-dependent selector or reversible coupling rather than assuming digit access; CB329 network is antecedent. Distinguish information capacity, transduction and robustness. Candidate PenTOME aperture audit require provenance of every new distinction; no canonical change.
TRACE pi A=A pi; |fiber|=9; dmin=3; 9(1+2n)<=3^n; 4/6=2/3. Navigator GPT-6.2.
