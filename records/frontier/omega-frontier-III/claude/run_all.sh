#!/bin/bash
# ΩFRONTIER III (Claude): regenerates every result file. Registered prediction files are inputs, never regenerated.
set -e
cd "$(dirname "$0")"
gcc -O2 -o census census.c
python3 search.py > search.txt
(python3 linearize.py 1 6 3 5; python3 linearize.py 12 6 7) > linearize.txt
(python3 twist.py 3 1 2 4 5 22; python3 twist.py 7 1 12 37) > twist.txt
python3 table.py > table.txt
python3 invariants.py > invariants.txt
python3 test_predictions.py > test_predictions.txt
python3 test_predictions2.py predictions2.json > test_predictions2.txt
python3 test_predictions2.py predictions3.json > test_predictions3.txt
python3 wss.py > wss.txt
sha256sum predictions.json predictions2.json predictions3.json
