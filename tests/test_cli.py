import io, os, tempfile, unittest
from contextlib import redirect_stdout
from crop_yield_model.cli import main

class TestCLI(unittest.TestCase):
    def _run(self, argv):
        buf = io.StringIO()
        with redirect_stdout(buf): rc = main(argv)
        return rc, buf.getvalue()
    def test_weather(self):
        rc, out = self._run(["weather"]); self.assertEqual(rc, 0); self.assertIn("rain_total_mm", out)
    def test_validate(self):
        rc, out = self._run(["validate"]); self.assertEqual(rc, 0); self.assertIn("checks passed", out)
    def test_simulate(self):
        rc, out = self._run(["simulate","--scenario","dry"]); self.assertEqual(rc, 0); self.assertIn("yield_rue_t_ha", out)
    def test_compare(self):
        rc, out = self._run(["compare"]); self.assertEqual(rc, 0); self.assertIn("irrigated", out)
    def test_report_writes(self):
        with tempfile.TemporaryDirectory() as d:
            rc, _ = self._run(["report","--out",d]); self.assertEqual(rc, 0)
            self.assertTrue(os.path.exists(os.path.join(d,"report.md")))
            self.assertTrue(os.path.exists(os.path.join(d,"report.html")))
    def test_simulate_out(self):
        with tempfile.TemporaryDirectory() as d:
            rc, _ = self._run(["simulate","--out",d]); self.assertEqual(rc, 0)
            self.assertTrue(os.path.exists(os.path.join(d,"normal_daily.csv")))
