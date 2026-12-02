"""Checks for the fictional fixture, not the private project's validation suite."""
import math
import unittest
from run_demo import analyze, metrics, segment

class DemoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.audit,cls.annual,cls.summary,cls.totals,cls.k=analyze()
    def test_input_counts(self):
        self.assertEqual((self.k['products'],self.k['production_rows'],self.k['comparison_rows'],self.k['price_rows']),(6,36,31,27))
    def test_audit_counts(self):
        self.assertEqual(self.k['audit_status_counts'],{'match':24,'missing_comparison':5,'value_mismatch':7})
        self.assertAlmostEqual(self.k['audit_issue_rate_pct'],100/3)
    def test_audit_cell_examples(self):
        d={(r['product_id'],r['report_year']):r['audit_status'] for r in self.audit}
        self.assertEqual((d['D01',2020],d['D01',2022],d['D01',2025]),('match','missing_comparison','value_mismatch'))
    def test_missing_price(self):
        self.assertTrue(all(r['average_price'] is None and r['price_index'] is None for r in self.annual if r['product_id']=='D02'))
        self.assertAlmostEqual(self.k['price_coverage_pct'],5/6*100)
    def test_no_bridge_missing_year(self):
        r=next(r for r in self.annual if (r['product_id'],r['report_year'])==('D04',2023))
        self.assertIsNone(r['price_yoy_pct'])
    def test_first_year(self):
        r=[r for r in self.annual if r['report_year']==2020]
        self.assertTrue(all(x['production_yoy_pct'] is None and x['production_index']==100 for x in r))
    def test_cagr_and_population_volatility(self):
        m=metrics([100,120,120]);self.assertAlmostEqual(m['cagr_pct'],(math.sqrt(1.2)-1)*100);self.assertAlmostEqual(m['yoy_volatility_pp'],10)
    def test_boundary_and_quadrants(self):
        self.assertEqual([segment(g,v,10,5) for g,v in [(10,5),(11,6),(9,5),(9,6)]],['Growth Priority','Volatile Growth','Steady Growth','Review Required'])
    def test_scenarios(self):
        self.assertEqual(self.k['scenario_comparisons'],24)
        for r in self.summary:
            self.assertEqual(r['consistent_scenarios'],sum(r[s]==r['portfolio_segment'] for s in ['cv_based_segment','mean_based_segment','fixed_threshold_segment','recalculated_threshold_segment']))
    def test_unit_totals(self):
        self.assertEqual(len(self.totals),18)
        self.assertEqual(next(r['production_volume'] for r in self.totals if r['production_unit']=='Liter' and r['report_year']==2020),2850)
    def test_grain(self):
        self.assertEqual(len({(r['product_id'],r['report_year']) for r in self.annual}),36)
if __name__=='__main__': unittest.main(verbosity=2)
