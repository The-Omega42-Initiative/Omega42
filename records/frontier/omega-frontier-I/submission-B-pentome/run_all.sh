#!/bin/sh
# Reproduces Submission B.  Set OMEGA42_ROOT to the repository root (PenTOME 0.4, registers, ledger).
set -e
export OMEGA42_ROOT=${OMEGA42_ROOT:-$(cd ../../../.. && pwd)}
gcc -O2 -o census census.c && gcc -O2 -o fixedL fixedL.c && gcc -O2 -o sample_lengths sample_lengths.c
python3 registers_consulted.py
python3 lift_analysis.py 5 1
python3 theorem_T.py
python3 compare.py 5 6 7 8 9 10
python3 closed_form.py
python3 cfamily.py
python3 negative_controls.py
python3 pentome_gate_test.py
python3 newton_transfer.py
./sample_lengths 10 4000 99 > sample10.txt && python3 fresh_evidence.py 10 sample10.txt
./sample_lengths 12 4000 1234 > sample12.txt && python3 fresh_evidence.py 12 sample12.txt
python3 fresh_evidence.py 14 sample14.txt; python3 fresh_evidence.py 14 sample14b.txt; python3 fresh_evidence.py 14 sample14all.txt
