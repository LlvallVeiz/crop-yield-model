import unittest
from crop_yield_model.validate import run_checks
from crop_yield_model.simulate import compare_scenarios
from crop_yield_model.report import report_md, report_html, summary_table_md
from crop_yield_model.svgplot import line_chart, bar_chart

class TestValidateReport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.checks = run_checks(); cls.results = compare_scenarios()
    def test_at_least_10_checks(self): self.assertGreaterEqual(len(self.checks), 10)
    def test_all_pass(self): self.assertTrue(all(p for _,p,_ in self.checks), [c for c in self.checks if not c[1]])
    def test_check_names_unique(self):
        names = [n for n,_,_ in self.checks]; self.assertEqual(len(names), len(set(names)))
    def test_table_has_scenarios(self):
        t = summary_table_md(self.results)
        for s in ("normal","dry","wet","hot","irrigated"): self.assertIn(s, t)
    def test_report_md_disclaimer(self): self.assertIn("NOT an agronomic", report_md(self.results, self.checks))
    def test_report_html_svg(self):
        h = report_html(self.results, self.checks); self.assertIn("<svg", h); self.assertIn("<table", h)
    def test_line_chart(self): self.assertIn("<svg", line_chart([("a",[1,2,3],"red")], title="t"))
    def test_bar_chart(self): self.assertIn("<svg", bar_chart(["a","b"],[1.0,2.0]))
    def test_bar_chart_values(self): self.assertIn("2.00", bar_chart(["a","b"],[1.0,2.0]))
    def test_report_md_yield(self): self.assertIn("Yield", report_md(self.results))
