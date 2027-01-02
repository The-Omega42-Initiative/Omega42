from pathlib import Path
import subprocess,sys
s=subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none','Paper.md'],text=True)
Path(sys.argv[1]).write_text(Path('lab.html').read_text().replace('PAPER',s))
