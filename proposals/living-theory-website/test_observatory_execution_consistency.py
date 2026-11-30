"""Synthetic evidence only; no submitted command is executed."""
import unittest
from copy import deepcopy
from observatory_execution_consistency import assess_execution

class ExecutionConsistencyTests(unittest.TestCase):
    def setUp(self):
        self.criteria = dict(release_commit="a"*40, resource_blob="b"*40,
                             resource_path="certificate.py", mode="exact",
                             command="python certificate.py", exit_code=0, output="OK")
        self.record = {k:self.criteria[k] for k in
                       ("release_commit","resource_blob","resource_path")}
        self.record.update(operation="CERTIFICATE_EXECUTED", verdict="PASS",
                           evidence=dict(command=self.criteria["command"], exit_code=0,
                                         expected_output="OK", actual_output="OK"))

    def test_exact(self):
        self.assertEqual(assess_execution(self.record,self.criteria),"CONSISTENT")

    def test_contradictions(self):
        for key,value in (("exit_code",1),("actual_output","BAD"),("expected_output","BAD")):
            with self.subTest(key=key):
                r=deepcopy(self.record)
                r["evidence"][key]=value
                self.assertEqual(assess_execution(r,self.criteria),"INCONSISTENT")

    def test_reported_failure(self):
        self.record["verdict"]="FAIL"
        self.record["evidence"]["exit_code"]=1
        self.assertEqual(assess_execution(self.record,self.criteria),"CONSISTENT")

    def test_unresolved(self):
        self.assertEqual(assess_execution(self.record),"UNRESOLVED")
        for key,value in (("mode","unknown"),("release_commit","c"*40),
                          ("resource_blob","c"*40),("resource_path","other.py"),
                          ("command","other"),("exit_code",True),("output",None)):
            with self.subTest(key=key):
                c=dict(self.criteria, **{key:value})
                self.assertEqual(assess_execution(self.record,c),"UNRESOLVED")

    def test_exit_only(self):
        self.criteria["mode"]="exit_only"
        self.record["evidence"]["actual_output"]="variable"
        self.assertEqual(assess_execution(self.record,self.criteria),"CONSISTENT")

    def test_not_applicable(self):
        self.record["verdict"]="NOT_RUN"
        self.assertEqual(assess_execution(self.record,self.criteria),"NOT_APPLICABLE")
        self.record.update(verdict="PASS",operation="PROOF_REVIEWED")
        self.assertEqual(assess_execution(self.record,self.criteria),"NOT_APPLICABLE")

if __name__ == "__main__":
    unittest.main()
