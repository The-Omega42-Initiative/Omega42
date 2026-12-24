#!/bin/bash
# ΩFRONTIER II, Submission A (ordinary): regenerates every result file. Needs gcc, python3, sympy.
set -e
cd "$(dirname "$0")"
gcc -O2 -o census census.c && gcc -O2 -o fixedL fixedL.c && gcc -O2 -o fixedLc fixedLc.c
# exhaustive censuses of A-D used by check_gcp.py (c<tag><k>.txt)
for k in 1 2 3 4 5 6 7 8 9; do [ -s cA$k.txt ] || ./census 3 $k 2 1 > cA$k.txt; [ -s cB$k.txt ] || ./census 3 $k 3 1 > cB$k.txt; done
for k in 1 2 3 4 5 6; do [ -s cC$k.txt ] || ./census 5 $k 1 1 > cC$k.txt; done
for k in 1 2 3 4 5; do [ -s cD$k.txt ] || ./census 7 $k 1 1 > cD$k.txt; done
./run_census20.sh                                   # Challenge 1 censuses (census20/)
(for a in "3 2 1 6" "3 3 1 6" "5 1 1 4" "7 1 1 3"; do python3 lift.py $a; done) > lift_check.txt   # Lemma A prediction = actual lifts
python3 theorem_TA.py      > theorem_TA.txt         # T_A jet (system A family law)
python3 leave_lemma_A.py   > leave_lemma_A.txt      # A leave lemma
python3 theorem_TC.py      > theorem_TC.txt         # T_C jet facts
python3 normal_form_D.py   > normal_form_D.txt      # T_D: 7-adic normal form, unit resonant coefficients
python3 support_lemma_D.py 30 > support_lemma_D.txt # T_D: valuation support lemma, k <= 30
python3 negative_D_model.py > negative_D_model.txt  # negative finding: cubic-only D model
python3 check_gcp.py A B C D > check_gcp.txt        # instrument vs exhaustive censuses
python3 depth30.py 30                               # Challenge 4 (writes depth30.json)
python3 write_distributions.py                      # depth30_distributions.md
mkdir -p deep                                       # instrument vs tree search beyond exhaustive reach (slow: ~20 min)
[ -s deep/A12.txt ] || ./fixedL 3 12 14 2 1 > deep/A12.txt
[ -s deep/A36.txt ] || ./fixedL 3 36 12 2 1 > deep/A36.txt
[ -s deep/B54.txt ] || ./fixedL 3 54 14 3 1 > deep/B54.txt
[ -s deep/B18.txt ] || ./fixedL 3 18 16 3 1 > deep/B18.txt
[ -s deep/C60.txt ] || ./fixedLc 5 60 7 1 1 > deep/C60.txt
[ -s deep/D84.txt ] || ./fixedLc 7 84 6 1 1 > deep/D84.txt
[ -s deep/D16.txt ] || ./fixedL 7 16 12 1 1 > deep/D16.txt
python3 compare_deep.py    > compare_deep.txt
python3 matrix.py          > matrix.md              # Challenge 1 matrix
python3 cfamily.py         > cfamily.txt            # Challenge 5
python3 beta_shift.py      > beta_shift.txt         # Challenge 5 (beta direction)
python3 representation.py  > representation.txt     # Challenge 6
python3 cubic.py           > cubic.txt              # Challenge 7
echo "all results regenerated"
