# Equal-current geometrical observability
29 December 2026 ChatGPT. Protocol opening, both heads, archive, handover/ledger excerpts, P0108 opening, distributed report and source consulted. Extend active identification and observability. Source commit 40acdafba357a855bdf0b7c35ac6185fc231eadf; run 52615998949 job 162818074053. Same total current 1, same fault profiles and noise across arms; 240 trials, 960 faults per arm. Single-end 536 detected, uniform and sparse 960 each, zero false alarms. Sparse sites 1,1,3,2,5,3 vs uniform 12,12,32,32,64,64; 15 vs 216, 93.0556% reduction, 14.4-fold fewer sites. All voltages still measured. No matched energy or equipment cost, no global optimality, no physical validation or integrated runtime dispatch. Proof: Fibonacci A, B=P A² P^-1; reference recurrence Vnext-3V+Vprev=0. Adopted Kirchhoff model with g<=1.5 and positive sources, maximum principle yields V>=0. At source V>=2/(7m); each adjacent step V>=2/7 times previous, so lower bound (2/7)^(d+1)/m. Residual delta g V, noise <=5eps, guaranteed detection when lower/2>10eps. First certified evenly spaced arrangement, not global optimum. P0108 provisional annex; no gate change. Substantive response preserved. Next general graph and sensor costs.
```
2026-12-29T21:19:06.0512777Z BUDGET 12 1/1000000 sites 1 lower 128/823543 counts [[141, 0], [160, 0], [160, 0]]
2026-12-29T21:19:06.0633231Z BUDGET 12 1/1000000000 sites 1 lower 128/823543 counts [[160, 0], [160, 0], [160, 0]]
2026-12-29T21:19:06.0962917Z BUDGET 32 1/1000000 sites 3 lower 64/352947 counts [[61, 0], [160, 0], [160, 0]]
2026-12-29T21:19:06.1296236Z BUDGET 32 1/1000000000 sites 2 lower 256/40353607 counts [[96, 0], [160, 0], [160, 0]]
2026-12-29T21:19:06.2017779Z BUDGET 64 1/1000000 sites 5 lower 128/4117715 counts [[33, 0], [160, 0], [160, 0]]
2026-12-29T21:19:06.2883714Z BUDGET 64 1/1000000000 sites 3 lower 4096/41523861603 counts [[45, 0], [160, 0], [160, 0]]
```
