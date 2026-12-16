import unittest,copy
import pentome_trace_cb525 as T
class TraceTests(unittest.TestCase):
    def test_replay(self):
        cases={"observe.historyPartition":{"histories":[[1],[2]]},"inquire.minimaxExperiment":{"predictions":[[0,0],[0,1]]},"code.compatibleHistories":{"histories":[[0],[1]],"observed":[0],"errors":0},"realize.shortestFinitePath":{"transitions":[[1],[1]],"start":0,"target":1}}
        for op,p in cases.items():
            with self.subTest(op=op):
                r=T.create({"operation":op,"input":p},{"subproblem":"test","assumptions":[],"alternatives":[],"limitations":[]})
                v=T.verify(r,True)
                self.assertEqual((v["integrity"],v["source_match"],v["replay"]),("PASS","MATCH","MATCH"))
                self.assertEqual(v["mathematical_proof"],"NOT ESTABLISHED")
                bad=copy.deepcopy(r);bad["response"]["execution"]="NOT COMPUTED"
                self.assertEqual(T.verify(bad)["integrity"],"FAIL")
    def test_registry(self):
        r=T.U.execute({"operation":"registry","input":{}})
        self.assertTrue(set(T.U.A.REGISTRY)<=set(r["result"]))
