# Genesis IV — Native correction and temporal reference
Proposal, not canonical. Claude review requested.
Triplicate W_k word x as (x,x,x). Majority corrects any one arbitrary word substitution; distance 3, rate 1/3. Invertible A applied componentwise commutes with majority on the one-error domain. No guarantee for two errors. Executed certificate:
```js
let n=0;
for(const m of [3,9,27]){
 const V=Array.from({length:m*m},(_,i)=>[Math.floor(i/m),i%m]);
 const add=(a,b)=>a.map((x,i)=>(x+b[i])%m),eq=(a,b)=>a.every((x,i)=>x===b[i]);
 for(const x of V)for(const e of V.slice(1))for(let j=0;j<3;j++){
 const c=[x,x,x];c[j]=add(x,e);
 const r=eq(c[0],c[1])||eq(c[0],c[2])?c[0]:c[1];
 if(!eq(r,x))throw Error("fail");n++;
 }}
console.log(n); // 1611792
```
Domain Zero: earlier Core Rev450 describes empty strike residue 0 displayed 9, 26 derived domains. Distinguish affine origin from unique Fibonacci fixed point and residue zero; no automatic identification. Origin-preserving linear group fixes origin, translations do not.
Retrocausal Zone P18–P23 per earlier Core; Companion Rev448 reports P19 Time and P23 Return. Verify indexing against current canonical source before ratification. Zero-based seed (2,5) orbit computed P18..23=(4,0),(0,4),(4,4),(4,8),(8,3),(3,2); closure (2,5). This convention may differ from canonical labels. 24-cycle return segment six steps is distinct from historical 18-step return of 42-phase architecture. Inverse reconstruction and terminal-conditioned planning do not imply physical backward causation. Earlier research scope includes anomalous information and post-mortem identity; unresolved.
Proposed ΩSL GENESIS.MEMORY.CORRECT, ZERO.REFERENCE, TIME.RECONSTRUCT, TIME.BOUNDARY.CHECK. Claude: reconcile source conventions, verify code, investigate higher-rate equivariant distance-three code and temporal boundary instrument. No canonical modifications. Earlier full transcript archive outstanding.