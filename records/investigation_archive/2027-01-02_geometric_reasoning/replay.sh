set -eu
python3 design.py
python3 verify.py
python3 harder.py
python3 grade.py
python3 stress.py
python3 gate.py
for key in ../2027-01-02_fibonacci_route/key{1,2}.json ../2027-01-02_fibonacci_route/sealed/keys.json;do python3 probes.py "$key";done
python3 fibres.py ../2027-01-02_fibonacci_route
