import unittest
from experiment import *
class TestGrid(unittest.TestCase):
    def test_bounds(self):
        for m in experiment().values():
            self.assertGreaterEqual(m['min_soc'],-1e-9)
            self.assertLessEqual(m['max_soc'],5+1e-9)
    def test_demand_balance(self):
        rows=profile()
        for mode in [False,True]:
            m=dispatch(rows,mode)
            self.assertAlmostEqual(m['served_kwh']+m['unmet_kwh'],sum(l for _,l in rows))
