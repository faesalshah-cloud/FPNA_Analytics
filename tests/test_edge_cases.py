import unittest
import pandas as pd
from projects.revenue_forecast import analyse
class EdgeTests(unittest.TestCase):
    def test_shifted_dates_and_zero_sales(self):
        d=pd.DataFrame({'month':range(101,125),'revenue':[100]*23+[0]})
        r=analyse(d)
        self.assertEqual(r.month.iloc[-1],136)
        self.assertTrue(pd.isna(r.ape.iloc[23]))
