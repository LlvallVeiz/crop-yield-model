import os, tempfile, unittest
from crop_yield_model.weather import generate_weather, load_weather_csv, weather_summary

class TestWeather(unittest.TestCase):
    def test_deterministic(self):
        a = generate_weather(seed=7, days=30); b = generate_weather(seed=7, days=30)
        self.assertEqual([w.rain_mm for w in a], [w.rain_mm for w in b])
    def test_seed_differs(self):
        a = generate_weather(seed=7, days=30); b = generate_weather(seed=8, days=30)
        self.assertNotEqual([w.rain_mm for w in a], [w.rain_mm for w in b])
    def test_length(self): self.assertEqual(len(generate_weather(days=50)), 50)
    def test_tmax_ge_tmin(self): self.assertTrue(all(w.tmax>=w.tmin for w in generate_weather(days=60)))
    def test_rain_nonneg(self): self.assertTrue(all(w.rain_mm>=0 for w in generate_weather(days=60)))
    def test_rs_positive(self): self.assertTrue(all(w.rs_mj>0 for w in generate_weather(days=60)))
    def test_dry_less_rain(self):
        n = sum(w.rain_mm for w in generate_weather(days=120))
        d = sum(w.rain_mm for w in generate_weather(days=120, rain_scale=0.6))
        self.assertLess(d, n)
    def test_hot_offset(self):
        n = sum(w.tmean for w in generate_weather(days=60))
        h = sum(w.tmean for w in generate_weather(days=60, temp_offset=2.0))
        self.assertAlmostEqual(h-n, 120.0, delta=1.0)
    def test_summary_keys(self):
        s = weather_summary(generate_weather(days=10))
        for k in ("days","rain_total_mm","rs_avg_mj"): self.assertIn(k, s)
    def test_csv_roundtrip(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as fh:
            fh.write("doy,tmin,tmax,rs,rain,rh,u2\n100,21,31,20,5,65,2\n101,22,32,21,0,60,2\n"); path = fh.name
        try:
            w = load_weather_csv(path); self.assertEqual(len(w), 2); self.assertEqual(w[0].rain_mm, 5.0)
        finally: os.unlink(path)
    def test_csv_missing_col(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as fh:
            fh.write("doy,tmin\n100,21\n"); path = fh.name
        try: self.assertRaises(ValueError, load_weather_csv, path)
        finally: os.unlink(path)
    def test_csv_bad_temp(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as fh:
            fh.write("doy,tmin,tmax,rs,rain\n100,31,21,20,0\n"); path = fh.name
        try: self.assertRaises(ValueError, load_weather_csv, path)
        finally: os.unlink(path)
