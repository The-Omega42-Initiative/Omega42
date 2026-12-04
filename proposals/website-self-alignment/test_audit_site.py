from pathlib import Path
from tempfile import TemporaryDirectory
from audit_site import audit
with TemporaryDirectory() as tmp:
    root=Path(tmp)
    assert audit(root)==['No generated HTML found']
    (root/'index.html').write_text('<a href="other.html#target">Go</a><p id="origin">Home</p>')
    (root/'other.html').write_text('<p id="target">Target</p><a href="index.html#origin">Return</a>')
    assert audit(root)==[]
    cases=[('<a href="missing.html">x</a>','missing missing.html'),('<a href="other.html#absent">x</a>','missing fragment'),('<p id="origin">x</p>','duplicate id'),('<a href="https://example.com/{{REPO}}">x</a>','unresolved template'),('<a href="../outside.html">x</a>','outside audit root')]
    original=(root/'index.html').read_text()
    for html,expected in cases:
        (root/'index.html').write_text(original+html)
        errors=audit(root)
        assert len(errors)==1 and expected in errors[0],errors
        print('PASS negative:',expected)
    (root/'index.html').write_text(original)
    assert audit(root)==[]
    print('PASS: 8 checks (empty, valid, five defects, restored)')
