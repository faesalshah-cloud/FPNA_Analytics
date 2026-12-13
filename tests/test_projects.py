import unittest
import numpy as np
from run import run
class TestProjects(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=run()
    def test_count(self):
        self.assertEqual(len(self.r),7)
    def test_variance(self):
        d=self.r['budget_variance']
        np.testing.assert_allclose(d.price_variance+d.volume_variance,d.revenue_variance)
    def test_rolling(self):
        d=self.r['rolling_forecast']
        self.assertEqual(len(d),54)
        self.assertTrue((d.revenue>0).all())
    def test_budget(self):
        d=self.r['zero_based_budget']
        np.testing.assert_allclose(d.approved_budget+d.savings,d.previous_budget)
    def test_cash(self):
        d=self.r['cash_forecast']
        np.testing.assert_allclose(d.opening_cash+d.net_cash,d.closing_cash)
        np.testing.assert_allclose(d.opening_cash.iloc[1:],d.closing_cash.iloc[:-1])
    def test_allocation(self):
        self.assertAlmostEqual(self.r['cost_centre'].allocated_overhead.sum(),600000)
    def test_workforce(self):
        d=self.r['workforce']
        np.testing.assert_allclose(d.opening_headcount+d.hires-d.exits,d.closing_headcount)
    def test_revenue(self):
        d=self.r['revenue_forecast']
        self.assertEqual(len(d),48)
        self.assertEqual(d.ape.notna().sum(),24)
