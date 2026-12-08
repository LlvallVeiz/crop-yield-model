import unittest
from crop_yield_model.config import SimConfig
from crop_yield_model.simulate import run_simulation, compare_scenarios

class TestSimulate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = SimConfig(); cls.r = run_simulation("normal", cfg=cls.cfg)
    def test_summary_keys(self):
        for k in ("yield_rue_t_ha","yield_wp_t_ha","biomass_rue_g_m2","rain_total_mm"): self.assertIn(k, self.r.summary)
    def test_yield_positive(self): self.assertGreater(self.r.summary["yield_rue_t_ha"], 0)
    def test_yield_plausible(self): self.assertLess(self.r.summary["yield_rue_t_ha"], 25)
    def test_gdd_monotone(self):
        g = [d["gdd"] for d in self.r.daily]; self.assertTrue(all(b>=a for a,b in zip(g,g[1:])))
    def test_biomass_monotone(self):
        b = [d["biomass_rue"] for d in self.r.daily]; self.assertTrue(all(y>=x for x,y in zip(b,b[1:])))
    def test_storage_bounds(self):
        self.assertTrue(all(0 <= d["storage"] <= self.r.summary["taw_mm"]+1e-9 for d in self.r.daily))
    def test_water_conservation(self):
        s = self.r.summary
        lhs = s["rain_total_mm"]+s["irrigation_total_mm"]-s["eta_total_mm"]-s["drainage_total_mm"]
        self.assertAlmostEqual(lhs, s["storage_final_mm"]-s["storage_initial_mm"], places=6)
    def test_maturity_reached(self): self.assertIsNotNone(self.r.summary["maturity_day"])
    def test_irrigated_ge_rainfed(self):
        i = run_simulation("irrigated", cfg=self.cfg)
        self.assertGreaterEqual(i.summary["yield_rue_t_ha"], self.r.summary["yield_rue_t_ha"])
    def test_irrigation_applied(self):
        i = run_simulation("irrigated", cfg=self.cfg); self.assertGreater(i.summary["irrigation_total_mm"], 0)
    def test_dry_less_rain(self):
        d = run_simulation("dry", cfg=self.cfg); self.assertLess(d.summary["rain_total_mm"], self.r.summary["rain_total_mm"])
    def test_wet_more_rain(self):
        w = run_simulation("wet", cfg=self.cfg); self.assertGreater(w.summary["rain_total_mm"], self.r.summary["rain_total_mm"])
    def test_hot_faster_gdd(self):
        h = run_simulation("hot", cfg=self.cfg); self.assertLessEqual(h.summary["days_simulated"], self.r.summary["days_simulated"])
    def test_unknown_scenario(self): self.assertRaises(ValueError, run_simulation, "nope", cfg=self.cfg)
    def test_compare_count(self): self.assertEqual(len(compare_scenarios(cfg=self.cfg)), 5)
    def test_wp_pathway_positive(self): self.assertGreater(self.r.summary["biomass_wp_g_m2"], 0)
    def test_ks_bounds(self): self.assertTrue(all(0<=d["ks"]<=1 for d in self.r.daily))
    def test_daily_fields(self):
        for k in ("gdd","lai","ks","storage","biomass_rue"): self.assertIn(k, self.r.daily[0])
    def test_config_validate(self):
        bad = SimConfig(theta_fc=0.1, theta_wp=0.2); self.assertRaises(ValueError, bad.validate)
    def test_hargreaves_mode(self):
        r = run_simulation("normal", cfg=self.cfg, et0_method="hargreaves")
        self.assertEqual(r.summary["et0_method"], "hargreaves")
