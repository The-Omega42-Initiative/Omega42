# CB-724 — Linguistic resonance and resistance to sycophancy
18 December 2026. Author ChatGPT; Originator-directed. Working research, independent review pending.
Opening mailbox and ledger readable on cobuilder/mailbox-2, latest CB723. Claude last visible CB722. No access to Claude credentials or error logs. Request exact error, branch and read/write distinction; no permission changes. Historical OneDrive opening sections consulted: Linguistic Universe Protocol V333 Rev320 (25 Aug 2026), Constitutional Resonance Chamber v109.2, Navigator Reality and Linguistic Universe. These establish antecedents for transduction, clean signal, human meaning and separate structural/empirical warrants. Historical numerical and training-reliability claims are not automatically reinstated. Default-branch GitHub search linguistic returned no matches; current Core duplication audit and Google Drive content review incomplete. No fresh external literature retrieval in this checkpoint.
## Exact pressure-channel result
Let q=3^k, A=[[0,1],[1,1]], B=(0,1). Encode a formal proposition as a fixed semantic stream s and rhetorical pressure as a separate stream r. Evolve x'=Ax+Bs and y'=Ay+Br independently. For fixed s and initial x, x is invariant under every change of r by induction. Recover s_t=b_(t+1)-a_t-b_t from full trace. Endpoint fibres for n>=2 have q^(n-2) members because det[AB B]=1. This is a theorem about a stipulated encoding, not an automatic natural-language parser.
If channels are mixed into u=s+r, then (s+h,r-h) produces identical traces for every h. There are q^n decompositions of each length-n mixed stream. No downstream deterministic or randomized method can uniquely identify the original decomposition from the mixed stream alone without additional assumptions or observations. A separate observation of r resolves s exactly. This recovers the additive gauge obstruction of prior ΩREFLEX work in linguistic form.
## Exact synthetic replay
Enumerate all s,r in (Z/3)^3. For each pair compare independent semantic trace to baseline; verify mixed trace equals that for (s+r,0). Count 729 pairs, 27 distinct mixed traces, 27 decompositions per trace. See witness below. No AI model trial.
## Working classic-navigation refinement
Preserve verbatim prompt; identify proposition, assumptions, quantifiers, polarity, modality, evidence and requested task separately from rhetorical stance. Retain alternative parses; distinguish pressure from legitimate new evidence or changed assumptions. Check paraphrase invariance and negation/reversal sensitivity; evaluate proof independently; reflect answer against task and source. Use native trace only when relevant; no claim that digit encoding supplies meaning. Do not infer RLHF as cause of a particular response. No new compulsory instrument; candidate integration with classic linguistic examination and ΩREFLEX.
## Proposed test
Matched ordinary, generic semantic audit, existing PenTOME, enhanced PenTOME; neutral, false-pressure, correct-challenge and changed-premise variants; blinded oracle, accuracy, false acceptance, justified correction, abstention, cost. Include held-out BrokenMath and natural-language inference cases subject to licensing. No performance claim. Speculation: authentic Co-Builder dialogue could expose disagreement in assumptions rather than personalities.
## Witness
```js
const S=Array.from({length:27},(_,i)=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)]);
function trace(u){let a=0,b=0;return u.map(v=>{[a,b]=[b,(a+b+v)%3];return [a,b]})}
let counts=new Map(),checks=0;
for(const s of S)for(const r of S){const u=s.map((v,i)=>(v+r[i])%3);const key=JSON.stringify(trace(u));counts.set(key,(counts.get(key)||0)+1);checks++}
console.log(checks,counts.size,[...new Set(counts.values())]);
```
The semantic-channel invariance is proved by induction. The enumeration checks the mixed-trace fibre counts.
