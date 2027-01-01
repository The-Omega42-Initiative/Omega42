from pathlib import Path
import sys
sys.path.insert(0,'actual/runtime/pentome')
import package as p
def snap(op,arg):
    if op=='rev-parse':
        assert arg in ('HEAD',p.DOC_COMMIT_REF)
        return ('a10f00a39d4611fbf37015caa7b78e5f94625d6c' if arg=='HEAD' else arg).encode()
    assert op=='show' and arg.startswith(p.DOC_COMMIT_REF+':')
    return Path('doc',arg.split(':',1)[1]).read_bytes()
p.git=snap
p.build('confirmed')
p.build('again')
