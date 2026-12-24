#!/bin/sh
# Reproduces every result of Submission A.  Depths 9 and 10 of the exhaustive census take several minutes.
set -e
gcc -O2 -o census census.c && gcc -O2 -o fixedL fixedL.c
for k in 1 2 3 4 5 6 7 8 9 10; do ./census $k 1 > census$k.txt; done
./fixedL 12 12 1
python3 lift_analysis.py 5 1
python3 taylor.py
python3 theorem_T.py
python3 compare.py 5 6 7 8 9 10
python3 closed_form.py
python3 propagate.py 20
python3 cfamily.py
python3 negative_controls.py
