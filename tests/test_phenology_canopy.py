import unittest
from crop_yield_model.config import SimConfig
from crop_yield_model.phenology import daily_gdd, stage_for_gdd, kc_for_gdd
from crop_yield_model.canopy import lai_for_gdd, intercepted_fraction, par_from_rs, intercepted_par

class TestPhenology(unittest.TestCase):
    def setUp(self): self.cfg = SimConfig()
    def test_gdd_capped(self): self.assertEqual(daily_gdd(20,32), 15.0)
    def test_gdd_normal(self): self.assertEqual(daily_gdd(20,30), 15.0)
    def test_gdd_below_base(self): self.assertEqual(daily_gdd(5,9), 0.0)
    def test_gdd_tmin_floor(self): self.assertEqual(daily_gdd(0,30), 10.0)
    def test_gdd_hot_capped(self): self.assertEqual(daily_gdd(25,45), daily_gdd(25,30))
    def test_stage_emergence(self): self.assertEqual(stage_for_gdd(10,self.cfg), "emergence")
    def test_stage_vegetative(self): self.assertEqual(stage_for_gdd(300,self.cfg), "vegetative")
    def test_stage_flowering(self): self.assertEqual(stage_for_gdd(800,self.cfg), "flowering")
    def test_stage_grain_fill(self): self.assertEqual(stage_for_gdd(1000,self.cfg), "grain_fill")
    def test_stage_maturity(self): self.assertEqual(stage_for_gdd(1600,self.cfg), "maturity")
    def test_kc_ini(self): self.assertEqual(kc_for_gdd(0,self.cfg), 0.30)
    def test_kc_mid(self): self.assertEqual(kc_for_gdd(1000,self.cfg), 1.20)
    def test_kc_end(self): self.assertEqual(kc_for_gdd(1600,self.cfg), 0.35)
    def test_kc_dev_between(self): self.assertTrue(0.30 < kc_for_gdd(450,self.cfg) < 1.20)
    def test_kc_late_between(self): self.assertTrue(0.35 < kc_for_gdd(1350,self.cfg) < 1.20)

class TestCanopy(unittest.TestCase):
    def test_lai_small_early(self): self.assertLess(lai_for_gdd(0), 0.2)
    def test_lai_mid_high(self): self.assertGreater(lai_for_gdd(900), 4.0)
    def test_lai_senescence(self): self.assertLess(lai_for_gdd(1500), lai_for_gdd(1000))
    def test_lai_nonneg(self): self.assertGreaterEqual(lai_for_gdd(0), 0)
    def test_f_zero(self): self.assertEqual(intercepted_fraction(0), 0.0)
    def test_f_large(self): self.assertGreater(intercepted_fraction(10), 0.99)
    def test_f_monotone(self): self.assertLess(intercepted_fraction(1), intercepted_fraction(3))
    def test_par_fraction(self): self.assertAlmostEqual(par_from_rs(20), 9.6)
    def test_intercepted_par(self): self.assertAlmostEqual(intercepted_par(20, 0), 0.0)
    def test_intercepted_par_positive(self): self.assertGreater(intercepted_par(20, 4), 0)
