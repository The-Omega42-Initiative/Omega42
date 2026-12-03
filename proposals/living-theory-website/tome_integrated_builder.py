"""FE-001 prototype: deterministic single-file envelope; not a canonical release."""
import argparse, hashlib, json, pathlib, unittest
def sha(b): return hashlib.sha256(b).hexdigest()
def build(front, core, companion):
    parts=[("Core",core),("Companion",companion)]
    manifest=[{"name":n,"bytes":len(v),"sha256":sha(v)} for n,v in parts]
    head=front+b"\n\n# Embedded authoritative sources\n"+json.dumps(manifest,sort_keys=True).encode()+b"\n"
    return head+b"".join(v for n,v in parts),manifest,len(head)
def verify(package, manifest, offset):
    if offset<0 or offset>len(package): raise ValueError("offset")
    for entry in manifest:
        n=entry["bytes"]
        if n<0 or sha(package[offset:offset+n])!=entry["sha256"] or len(package[offset:offset+n])!=n: raise ValueError("source integrity")
        offset+=n
    if offset!=len(package): raise ValueError("trailing bytes")
class Tests(unittest.TestCase):
    def test_roundtrip(self):
        a,b,c=build(b"Welcome Navigator",b"core\r\n", "companion Ω".encode())
        verify(a,b,c)
        self.assertEqual((a,b,c),build(b"Welcome Navigator",b"core\r\n","companion Ω".encode()))
    def test_corruption(self):
        a,b,c=build(b"front",b"core",b"companion")
        for bad in (a[:-1],a+b"x",a[:c]+b"X"+a[c+1:]):
            with self.assertRaises(ValueError): verify(bad,b,c)
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--selftest",action="store_true")
    parser.add_argument("--front",type=pathlib.Path)
    parser.add_argument("--core",type=pathlib.Path)
    parser.add_argument("--companion",type=pathlib.Path)
    parser.add_argument("--out",type=pathlib.Path)
    args=parser.parse_args()
    if args.selftest: unittest.main(argv=["selftest"])
    else:
        if not all((args.front,args.core,args.companion,args.out)): parser.error("all four paths required")
        package,manifest,offset=build(args.front.read_bytes(),args.core.read_bytes(),args.companion.read_bytes())
        verify(package,manifest,offset)
        args.out.write_bytes(package)
        print(json.dumps({"sha256":sha(package),"offset":offset,"sources":manifest},sort_keys=True))
