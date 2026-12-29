import unittest
from pathlib import Path
import pandas as pd
from app.metrics import calculate_metrics, filtered_views, open_high_critical


class MetricsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = Path(__file__).resolve().parents[1] / 'data'
        cls.portfolio = pd.read_csv(data / 'portfolio_delivery.csv', parse_dates=['baseline_finish','forecast_finish'])
        cls.raid = pd.read_csv(data / 'raid.csv')
        cls.resources = pd.read_csv(data / 'resources.csv')

    def test_base_data(self):
        projects = calculate_metrics(self.portfolio)
        first = projects.loc[projects.project_id.eq('PRJ-001')].iloc[0]
        self.assertEqual(first.variance_days, 12)
        self.assertAlmostEqual(first.budget_variance_pct, -5.2)
        self.assertEqual(open_high_critical(self.raid), 5)

    def test_europe_erp_selection(self):
        p, r, res = filtered_views(self.portfolio, self.raid, self.resources, ['Europe'], ['ERP'])
        self.assertEqual(p.project_id.tolist(), ['PRJ-001'])
        self.assertEqual(r.project_id.tolist(), ['PRJ-001'])
        self.assertEqual(open_high_critical(r), 1)
        self.assertEqual(res.workstream.tolist(), ['ERP'])

    def test_empty_selection(self):
        p, r, res = filtered_views(self.portfolio, self.raid, self.resources, [], ['ERP'])
        self.assertTrue(p.empty and r.empty and res.empty)
        self.assertEqual(open_high_critical(r), 0)

    def test_zero_planned_denominators_are_missing(self):
        p = self.portfolio.iloc[:1].copy()
        p.loc[:, 'planned_cost'] = 0
        p.loc[:, 'planned_deliverables'] = 0
        result = calculate_metrics(p)
        self.assertTrue(result['budget_variance_pct'].isna().all())
        self.assertTrue(result['delivery_ratio'].isna().all())


if __name__ == '__main__':
    unittest.main()
