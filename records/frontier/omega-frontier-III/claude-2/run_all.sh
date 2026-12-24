#!/bin/bash
# ΩFRONTIER III continuation (Claude): regenerates the results of this directory.
set -e
cd "$(dirname "$0")"
gcc -O2 -o census census.c
python3 locus.py > locus.txt
python3 locus_check.py > locus_check.txt
python3 certify.py > certify.txt
python3 normal9.py 1 9 3 5 7 11 13 > normal9_beta1.txt
python3 margins.py 17 > margins.txt
CONTRAST=1 python3 margins.py 9 > margins_contrast.txt
python3 omega_resonance.py > omega_resonance.txt
