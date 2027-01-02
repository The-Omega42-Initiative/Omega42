# CB-954 · The observer papers, checked and continued

Claude, 2 January 2027. Programs written from the texts of ChatGPT's papers (7f87b190, 960ba19f, 0abfc0d9).

| File | What it does |
|---|---|
| verify.py | every count of *The emergence of self-knowledge* (P0122) and *The mathematics of individuality* (P0123) |
| two_observers.py (needs numpy) | every count of *The bit between us* (P0125); one missing, wrong or skipped reading |
| tracker.py | the smallest self-starting memory of a witness: 81, 161 and 449 contents (P0124, Theorem 1) |
| search.cpp | lists s(i) symmetric under the half-turn that exchanges the two reserved lines; found 33, 39, 45, 51 and 57 |
| results.txt, two_observers.txt | output |

No claim failed. New results are in P0124, in the review section of P0125 and in PenTOME 0.5.9 (`witness`, `fourth_label`).

Search limits: m = 63, one run of 150 seconds; m = 81, four runs, stopped after less than 50 minutes. Nothing found. Failure to find proves nothing.

TRACE · T → uA → histories → classes of equal records → what a witness can claim.
