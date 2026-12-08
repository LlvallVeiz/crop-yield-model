import unittest
from crop_yield_model.soil import SoilState, step_soil, ks_factor
from crop_yield_model.biomass import rue_biomass_increment, wp_increment, yield_t_per_ha
from crop_yield_model.stress import heat_factor_day, season_heat_factor
from crop_yield_model.config import SimConfig

class TestSoil(unittest.TestCase):
    def setUp(self): self.cfg = SimConfig(); self.taw = self.cfg.taw_mm()
    def test_taw(self): self.assertAlmostEqual(self.taw, 170.0)
    def test_raw(self): self.assertAlmostEqual(self.cfg.raw_mm(), 93.5)
    def test_ks_full(self): self.assertEqual(ks_factor(self.taw, self.taw, 0.55), 1.0)
    def test_ks_raw_boundary(self): self.assertEqual(ks_factor(self.taw-self.cfg.raw_mm(), self.taw, 0.55), 1.0)
    def test_ks_dry(self): self.assertLess(ks_factor(10, self.taw, 0.55), 1.0)
    def test_ks_zero_storage(self): self.assertEqual(ks_factor(0, self.taw, 0.55), 0.0)
    def test_step_conservation(self):
        s = step_soil(SoilState(100), 20, 0, 5, self.taw, 0.55, 0.5)
        self.assertAlmostEqual(s["water_in"]-s["eta"]-s["drainage"]-s["d_storage"], 0.0, places=9)
    def test_step_drainage(self):
        s = step_soil(SoilState(self.taw), 50, 0, 0, self.taw, 0.55, 0.5)
        self.assertGreater(s["drainage"], 0); self.assertAlmostEqual(s["storage"], self.taw)
    def test_step_eta_capped_by_water(self):
        s = step_soil(SoilState(1), 0, 0, 50, self.taw, 0.55, 0.5)
        self.assertLessEqual(s["eta"], 1.0)
    def test_step_partition(self):
        s = step_soil(SoilState(150), 0, 0, 5, self.taw, 0.55, 0.8)
        self.assertAlmostEqual(s["transpiration"]+s["evaporation"], s["eta"])
    def test_step_storage_bounds(self):
        s = step_soil(SoilState(0), 0, 0, 5, self.taw, 0.55, 0.5)
        self.assertGreaterEqual(s["storage"], 0)

class TestBiomass(unittest.TestCase):
    def test_rue_exact(self): self.assertEqual(rue_biomass_increment(3.8, 5.0, 1.0), 19.0)
    def test_rue_stress(self): self.assertAlmostEqual(rue_biomass_increment(3.8, 5.0, 0.5), 9.5)
    def test_rue_zero_par(self): self.assertEqual(rue_biomass_increment(3.8, 0), 0.0)
    def test_wp(self): self.assertAlmostEqual(wp_increment(33.7, 4.0, 5.0), 33.7*0.8)
    def test_wp_zero_et0(self): self.assertEqual(wp_increment(33.7, 4.0, 0.0), 0.0)
    def test_yield_conversion(self): self.assertEqual(yield_t_per_ha(2000, 0.5), 10.0)
    def test_yield_100g(self): self.assertEqual(yield_t_per_ha(100, 1.0), 1.0)
    def test_heat_none(self): self.assertEqual(heat_factor_day(30, "flowering"), 1.0)
    def test_heat_hot(self): self.assertLess(heat_factor_day(38, "flowering"), 1.0)
    def test_heat_floor(self): self.assertEqual(heat_factor_day(60, "flowering"), 0.5)
    def test_heat_outside_flowering(self): self.assertEqual(heat_factor_day(40, "vegetative"), 1.0)
    def test_season_heat_empty(self): self.assertEqual(season_heat_factor([]), 1.0)
    def test_season_heat_mean(self): self.assertAlmostEqual(season_heat_factor([1.0, 0.8]), 0.9)
