# ORDINARY arm — ΩFRONTIER IV report

No access to Omega42 / ΩFRONTIER material; everything below is from my own algebra and from
censuses of **unlisted** systems.

## Rule compliance
All orbit computation goes through `explore.py`, whose `forbidden()` guard refuses every listed case
(same p, same v_p(c)=j, beta ≡ listed beta mod p^K) and, as a stricter self-imposed rule, also any
beta ≡ a listed beta **mod p²** for that (p, j) (so no listed system's low-depth data is reproduced
via a nearby lift). Guard refusals are visible in `run_p5p7.txt` ("SKIP(guard)"). Linear censuses and
`A^n` computations for listed beta (pure algebra, c=0) were used (`listed_m.py`). I did not use the
rescaling c→u·c (which is a conjugacy) to dodge the rule.

Scripts: `q1_algebra.py`, `census.c` (exhaustive census), `explore.py`, `fam.py`, `mval.py`,
`find_m2.py` (saved copy of an initial one-liner), `twist2.py` (Birkhoff twist; `twist.py` is an
abandoned slower version that timed out), `listed_m.py`, `make_answers.py`. Outputs: `run_*.txt`, `m2_p17.txt`.

## Q1 (proved: exact symbolic computation, cross-checked numerically)
- det T₂ = −(β−2)³(β+1)². Eigenvalue product: (2−β)²·(2−λ³−μ³) and λ³+μ³=β³−3β.
- R₃ = β²(4−β²)³ = −β⁸+12β⁶−48β⁴+64β². Factors: (λ³−λ)(μ³−μ)=4−β², (λ³−μ)(μ³−λ)=β²(4−β²), (λ−μ)(μ−λ)=4−β².

## Method for Q2
1. Twist coefficient (twist2.py): after removing quadratic terms, the resonant z²w coefficient gives
   multiplier λ(1+τr), τ = −2c²(2β+1)/((β−2)(β+1)(λ−μ)), r = zw = −Q/(λ−μ)², Q = a²−βab+b².
2. Linear defect m = v_p(Aⁿ−I), n = ord(A mod p) (mval.py).
3. Hypothesis tested on unlisted data: p=17 (all residues, structured families beta=β₀+u·p^e for
   β₀∈{−1,0,1,2,−2}, j=1,2), p=17 generic beta with m≥2 (found β=25 anomaly = twist zero 2β+1≡0 → led to
   the (2β+1) factor), p=5 (K=5), p=7 (K=4), p=11, p=13 (K=3), and p=3 with j=1,2 (beta ≡ 0,5,6 mod 9),
   j=2 (beta ≡ 4,7 mod 9), j=3,4 (all classes, K=8).

## Criterion (observed; heuristic derivation) — see Q3 in answers.json
p≥5: differ iff (R2) beta≡−1 with v(beta+1)≥j, or beta≡2 with v(beta−2)≥j → first depth j+1; or
(R3) t=2j+v(2β+1) < m (first depth t+1; t=m is residue-dependent); beta≡−2 uses v(beta+2) vs 2j.
p=3: a=v(β−2)≥j → j+1; b=v(β+1)≥j → max(j+1, 2j−b+2) (confirmed at j=3,4: b=j→2j+2−j... i.e. 26,53@j3→5, 80@j4→6, 242@j4→5, 2@j3→4, 2@j4→5);
beta≡1 mod 3: v(β+2) ≥ 2j → 2j+1, at equality only when the leading digit u=1 (79@j2, 727@j3 differ; 160, 1456 equal);
exact beta=1 or 0 → 2j+1 (j=1:β=0→3, j=2:β=0→5, j=3:β=0,1→7).

## Q2 status per case
- Computed analogs strongly support (conf ≥0.9): −1-class cases at p≥5 (13,14,15,19,20,21,23,24,27,28),
  beta≡2 at j=1 (05,07,10,16), exact beta=1 at p=5,7 (11,17: analogs p=11,13,17 j=1→3, p=5 j=2→5),
  equality cases 12,22 (−2 class v=1 analogs at p=5 to depth 5, p=7 to depth 4), 18 (β≡3 mod 7 analogs 10,17,24),
  25,26,29,30 (same-class analogs at p=11,13, theory m=1<t), 09 (β≡0 mod 3, v=1 analogs at j=1,2).
- Extrapolated in j from j=2,3,4 data (no same-j analog allowed): 01 (→3), 02 (→5), 06 (→4), 08 (→3),
  04 (→3, threshold case v(β+2)=2j with u=1, conf 0.72), 03 (equal, conf 0.8).
- Nothing is proved; nothing about listed systems was computed. No answer is a pure guess.
