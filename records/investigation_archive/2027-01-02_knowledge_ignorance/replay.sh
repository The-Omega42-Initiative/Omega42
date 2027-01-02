set -eu
python3 study.py "${1:-../2027-01-02_fibonacci_route}"
python3 census.py
python3 schedule.py
python3 audit.py
python3 policy.py
