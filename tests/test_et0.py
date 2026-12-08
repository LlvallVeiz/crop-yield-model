import math, unittest
from crop_yield_model.et0 import (extraterrestrial_radiation_mj, ra_mm_equivalent,
    hargreaves_samani_et0, saturation_vapour_pressure_kpa, slope_vapour_pressure_curve_kpa_per_c,
    psychrometric_constant_kpa_per_c, penman_monteith_et0, choose_et0)
from crop_yield_model.weather import DayWeather

class TestET0(unittest.TestCase):
    def test_ra_equator_equinox(self): self.assertTrue(33 < extraterrestrial_radiation_mj(0,80) < 42)
    def test_ra_positive(self): self.assertGreater(extraterrestrial_radiation_mj(-7,100), 0)
    def test_ra_mm(self): self.assertAlmostEqual(ra_mm_equivalent(0,80), extraterrestrial_radiation_mj(0,80)/2.45)
    def test_ra_summer_higher_north(self): self.assertGreater(extraterrestrial_radiation_mj(40,172), extraterrestrial_radiation_mj(40,355))
    def test_ra_polar_winter_zeroish(self): self.assertGreaterEqual(extraterrestrial_radiation_mj(80,355), 0)
    def test_hargreaves_hand(self):
        ra_mm = extraterrestrial_radiation_mj(-7,100)/2.45
        expect = 0.0023*(26+17.8)*math.sqrt(10)*ra_mm
        self.assertAlmostEqual(hargreaves_samani_et0(21,31,-7,100), expect, places=9)
    def test_hargreaves_zero_range(self): self.assertEqual(hargreaves_samani_et0(25,25,-7,100), 0.0)
    def test_hargreaves_plausible(self): self.assertTrue(2 < hargreaves_samani_et0(21,31,-7,100) < 8)
    def test_es_at_25(self): self.assertAlmostEqual(saturation_vapour_pressure_kpa(25), 3.17, delta=0.05)
    def test_es_increases(self): self.assertGreater(saturation_vapour_pressure_kpa(30), saturation_vapour_pressure_kpa(20))
    def test_slope_positive(self): self.assertGreater(slope_vapour_pressure_curve_kpa_per_c(25), 0)
    def test_gamma_sea_level(self): self.assertAlmostEqual(psychrometric_constant_kpa_per_c(0), 0.067, delta=0.005)
    def test_pm_plausible(self): self.assertTrue(1 < penman_monteith_et0(21,31,20,65,2,-7,100) < 9)
    def test_pm_more_wind_more_et0(self):
        self.assertGreater(penman_monteith_et0(21,31,20,65,4,-7,100), penman_monteith_et0(21,31,20,65,1,-7,100))
    def test_pm_humid_less(self):
        self.assertLess(penman_monteith_et0(21,31,20,90,2,-7,100), penman_monteith_et0(21,31,20,40,2,-7,100))
    def test_choose_auto_pm(self):
        d = DayWeather(doy=100,tmin=21,tmax=31,rs_mj=20,rain_mm=0,rh_pct=65,u2_ms=2)
        self.assertEqual(choose_et0(d,-7)[1], "penman-monteith")
    def test_choose_auto_hg(self):
        d = DayWeather(doy=100,tmin=21,tmax=31,rs_mj=20,rain_mm=0)
        self.assertEqual(choose_et0(d,-7)[1], "hargreaves")
    def test_choose_forced_hg(self):
        d = DayWeather(doy=100,tmin=21,tmax=31,rs_mj=20,rain_mm=0,rh_pct=65,u2_ms=2)
        self.assertEqual(choose_et0(d,-7,method="hargreaves")[1], "hargreaves")
