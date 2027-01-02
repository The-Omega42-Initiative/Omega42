set -eu
python3 make.py
python3 check.py
python3 agency.py
python3 sensitivity.py
python3 guard.py
python3 relay.py
