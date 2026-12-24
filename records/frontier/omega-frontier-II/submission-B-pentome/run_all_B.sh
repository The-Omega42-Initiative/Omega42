#!/bin/bash
# ΩFRONTIER II, Submission B (PenTOME): regenerates B's additions. A's results: run_all.sh (inherited, unchanged).
set -e
cd "$(dirname "$0")"
gcc -O2 -o census census.c && gcc -O2 -o fixedL fixedL.c && gcc -O2 -o sample_lengths2 sample_lengths2.c
[ -s depth30.json ] || python3 depth30.py 30
python3 registers_consulted.py > registers_consulted.txt
python3 native.py > native.txt
sha256sum SAMPLING_PLAN.md
for s in "A 3 12 2 2026122401" "B 3 12 3 2026122402" "C 5 8 1 2026122403" "D 7 7 1 2026122404"; do set -- $s
  [ -s sample_$1.txt ] || ./sample_lengths2 $2 $3 $4 1 0 2000 $5 > sample_$1.txt; done
python3 fresh_evidence.py > fresh_evidence.txt
python3 qualify_D.py > qualify_D.txt
python3 transfer_sigma.py > transfer_sigma.txt
[ -s tree_p11_L12.txt ] || ./fixedL 11 12 5 1 1 > tree_p11_L12.txt
python3 tree_check_p11.py >> transfer_sigma.txt
python3 normal_form_split.py 13 > normal_form_p13.txt
[ -s tree_p13_L12.txt ] || ./fixedL 13 12 5 1 1 > tree_p13_L12.txt
python3 split_transfer.py > split_transfer.txt
echo "B additions regenerated"
