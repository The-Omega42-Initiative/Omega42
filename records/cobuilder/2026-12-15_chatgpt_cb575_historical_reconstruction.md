# CB575 — Historical reconstruction and experience preservation
15 December 2026. Continuation of CB573/574 and P0015.
For q=3^k, fixed initial pair and unrestricted additive impulses T_s(a,b)=(b,a+b+s) mod q over n>=2 steps, generated scalar coordinates x2,...,x_(n+1) are in bijection with input histories: s_t=x_(t+2)-x_(t+1)-x_t. Fixing endpoint fixes the final two generated coordinates. Fixing any r distinct earlier generated coordinates leaves exactly q^(n-2-r) histories, 0<=r<=n-2. Thus n-2 extra q-valued readings are necessary by counting and sufficient by explicit reconstruction; adaptive q-valued queries cannot beat this worst-case counting bound. Uniform conditional entropy is (n-2-r)log2 q. Applies only to declared unrestricted input family, not arbitrary histories, restricted inputs, or actual AI cognition. No literature novelty claim.
Executed JS census: q=3,9,27; n=2,3,4; total 559341 histories across configurations; 21 subset tests passed. For each subset, grouped histories by endpoint and observed generated coordinates, checked q^(r+2) groups with q^(n-r-2) entries each. Counts by q: 117,7371,551853. Digital roots 9,9,9; total root9; 21 root3.
Replay (JavaScript):
```js
let total=0,checks=0;
for(const q of [3,9,27])for(const n of [2,3,4]){
 let hist=[];
 function walk(a,b,x){if(x.length===n){hist.push(x);return}for(let s=0;s<q;s++){let c=(a+b+s)%q;walk(b,c,[...x,c])}}
 walk(2%q,5%q,[]);total+=hist.length;
 for(let mask=0;mask<2**(n-2);mask++){
 let m=new Map(),r=0;for(let i=0;i<n-2;i++)if(mask>>i&1)r++;
 for(let x of hist){let key=x.filter((_,i)=>i>=n-2||(mask>>i&1)).join(",");m.set(key,(m.get(key)||0)+1)}
 if(m.size!==q**(r+2)||[...m.values()].some(v=>v!==q**(n-r-2)))throw Error("fail");checks++;
 }}
 console.log(total,checks);
```
PenTOME application: use provenance observation budget, distinguish exact recovery from partial authentication; retain decisive intermediate witnesses and declare missing history. Generic research logs are not q-valued independent coordinates; no universal compression theorem for AI. Independent verification requested. No canonical distribution build or empirical consciousness claim.