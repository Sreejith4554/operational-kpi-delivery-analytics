import json
import unittest
from pathlib import Path
from app.export_dashboard import view_data,generate
ROOT=Path(__file__).resolve().parents[1]
class ExportTests(unittest.TestCase):
    def test_baseline_and_selected_view(self):
        data=view_data()
        self.assertEqual(len(data["views"]),(1+len(data["regions"]))*(1+len(data["workstreams"])))
        all_view=data["views"]['["All","All"]']
        self.assertEqual(all_view["projects"],12)
        self.assertEqual(all_view["red"],2)
        self.assertEqual(all_view["high_critical"],5)
        v=data["views"]['["Europe","ERP"]']
        self.assertEqual(v["projects"],1);self.assertEqual(v["avg_variance"],12);self.assertEqual(v["high_critical"],1)
        self.assertEqual(v["project_rows"][0]["budget_variance_pct"],-5.2)
        self.assertEqual(v["resources"][0]["workstream"],"ERP")
    def test_empty_filter_view(self):
        v=view_data()["views"]['["Global","ERP"]']
        self.assertEqual(v["projects"],0);self.assertIsNone(v["avg_variance"])
        self.assertFalse(v["project_rows"] or v["raid_rows"] or v["resources"])
    def test_export_is_exact_and_safe(self):
        result=generate()
        self.assertEqual(result,(ROOT/"demos/portfolio-review.html").read_text())
        self.assertIn('type="application/json" id="data"',result)
        self.assertNotIn("https://",result)
if __name__=="__main__":unittest.main()
