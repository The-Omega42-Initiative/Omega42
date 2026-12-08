"""Replay recovered instruments under isolated Python, preserving source files."""
import runpy
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for name in ('omega_penrose_reuse.py', 'omega_penrose_benchmark.py', 'omega_pcg.py', 'omega_tome_qualification.py'):
    runpy.run_path(str(HERE / name), run_name='__main__')
print('RECOVERY REPLAY PASS')
