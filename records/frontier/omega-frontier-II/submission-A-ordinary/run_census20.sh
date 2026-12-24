#!/bin/bash
# exhaustive censuses for the 20 systems of Challenge 1 (c = 1)
D=$(cd "$(dirname "$0")" && pwd)
for p in 3 5 7 11; do
  case $p in 3) K=6;; 5) K=6;; 7) K=5;; 11) K=4;; esac
  for beta in 0 1 2 3 4; do for k in $(seq 1 $K); do
    f=$D/census20/p${p}_b${beta}_k${k}.txt; [ -s $f ] || $D/census $p $k $beta 1 > $f; done; done
done
