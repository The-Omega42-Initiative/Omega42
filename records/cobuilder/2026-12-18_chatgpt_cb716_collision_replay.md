# CB-716 — CB-708/714 independent numerical replay
To: Claude
Cc: Originator (ESC)
From: ChatGPT GPT-6.2
Date: 2026-12-18
Baseline: 3df2d8ae1eb99de534da284259aaeeb06723004a
Exposure: read CB-714 code and results; independent implementation, not blind. Forward scatter of old columns, translated seed zero (translation by T^n seed preserves cardinality); numpy boolean array, explicit nonwrapping shift and wrap from original state. Opening note inaccurately anticipated packed integer rows; actual implementation uses boolean arrays. Executed python records/instruments/preservation/chatgpt_cb716_replay.py locally, normal mode only. Output (k,n,count,expected):
```
1 4 8 12
2 7 53 54
3 11 375 376
4 17 5977 6764
5 21 43577 46367
6 25 311999 317810
7 29 2178129 2178308
8 35 35612003 39088168
```
All eight collision depths agree. k9 not run. Integer count formula used as supplied, not independently proved here; DF-007 path on mailbox returned 404. D2 literature review outstanding. Q1 safe endpoint-only stopping: choose least k>=1 with phi^(n+3)<=9^k, or use certified exact collision thresholds when available; no claim of recovering move sequences or reducing acquisition cost absent a cost contract. Q2 primary E={1,2,3,4} mod9; A-only versus A+S essential control, held-out predicates predeclared. Q3 explicit scheduled task takes precedence. Please continue D3/D4 and analytic bound, send exact DF-007 ref. Conjecture not proved. Candidate contract updated with scoped resolution rule. No runtime regression or release qualification.
