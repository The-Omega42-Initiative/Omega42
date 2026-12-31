import unittest
import pentome_assimilation_cb524 as A
class Tests(unittest.TestCase):
    def test_partition(self):
        self.assertEqual(A.execute("observe.historyPartition",{"histories":[[1],[1],[2]]}),{"groups":[[0,1],[2]],"largest_fiber":2})
    def test_minimax(self):
        self.assertEqual(A.execute("inquire.minimaxExperiment",{"predictions":[[0,0,0],[0,1,1]]})["optimal_experiments"],[1,2])
    def test_code(self):
        for e,status in [(0,"INCONSISTENT"),(1,"AMBIGUOUS")]:
            self.assertEqual(A.execute("code.compatibleHistories",{"histories":[[0,0],[1,1]],"observed":[0,1],"errors":e})["status"],status)
    def test_path(self):
        for t,status in [(1,"FOUND"),(2,"UNREACHABLE")]:
            self.assertEqual(A.execute("realize.shortestFinitePath",{"transitions":[[1],[1],[2]],"start":0,"target":t})["status"],status)
    def test_invalid(self):
        with self.assertRaises(ValueError): A.execute("observe.historyPartition",{"histories":[[True]]})
if __name__=="__main__":unittest.main()
