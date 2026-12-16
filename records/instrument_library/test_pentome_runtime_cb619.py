"""CB619 ChatGPT. Run from repository root: python records/instruments/preservation/test_pentome_runtime_cb619.py
Candidate integration tests, not yet executed by author. Reuses CB524/525.
"""
import pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"instrument_library"))
# parents[2] is records
import pentome_unified_cb524 as U
class Runtime(unittest.TestCase):
    def test_registry(self):
        r=U.execute({"operation":"registry","input":{}})
        self.assertEqual(r["execution"],"EXECUTED")
        self.assertEqual(len(r["result"]),19)
    def test_native(self):
        for op,p in [("pentome.population",{"depth":8}),("pentome.graph",{"vertices":3,"modulus":9,"edges":[[0,1,2],[1,2,3],[2,0,3]]})]:
            q={"operation":op,"input":p};r=U.execute(q)
            self.assertEqual(r["execution"],"EXECUTED")
            self.assertEqual(r["receipt"]["request_sha256"],U.digest(q))
            self.assertEqual(r["receipt"]["response_sha256"],U.digest({k:v for k,v in r.items() if k!="receipt"}))
            if op.endswith("graph"):self.assertFalse(r["native_response"]["result"]["consistent"])
    def test_invalid(self):
        for q in [None,{},{"operation":"unknown","input":{}},{"operation":"registry","input":{"x":1}},{"operation":"pentome.population","input":{"depth":-1}},{"operation":"realize.recurrence","input":{"p":9}},{"operation":"observe.historyPartition","input":{"histories":[[True]]}}]:
            self.assertEqual(U.execute(q)["execution"],"NOT COMPUTED")
    def test_composition(self):
        histories=[[a,b] for a in range(9) for b in range(9)]
        p=U.execute({"operation":"inquire.minimaxExperiment","input":{"predictions":histories}})
        self.assertEqual(p["native_response"]["scores"],[9,9])
        h=U.execute({"operation":"observe.historyPartition","input":{"histories":histories}})
        self.assertEqual(h["native_response"]["largest_fiber"],1)
        c=U.execute({"operation":"code.compatibleHistories","input":{"histories":histories,"observed":[2,5],"errors":0}})
        self.assertEqual(c["native_response"]["compatible"],[23])
if __name__=="__main__":unittest.main()
