"""Hand-checkable validation checks (>=10). Each returns (name, passed, detail)."""
import math
from .config import SimConfig
from .phenology import daily_gdd
from .et0 import extraterrestrial_radiation_mj, hargreaves_samani_et0
from .canopy import intercepted_fraction
from .biomass import rue_biomass_increment, yield_t_per_ha
from .soil import SoilState, step_soil, ks_factor
from .simulate import run_simulation

def run_checks(cfg=None):
    cfg = cfg or SimConfig(); checks = []
    # 1 GDD hand check: tmin20 tmax32 -> capped (20+30)/2-10 = 15
    g = daily_gdd(20, 32); checks.append(("gdd_capped_hand", abs(g-15.0)<1e-9, f"GDD(20,32)={g} expected 15"))
    # 2 GDD below base
    g2 = daily_gdd(5, 9); checks.append(("gdd_below_base_zero", g2==0.0, f"GDD(5,9)={g2}"))
    # 3 Ra equator equinox plausible 35-40 MJ/m2/day
    ra = extraterrestrial_radiation_mj(0.0, 80); checks.append(("ra_equator_equinox", 33 < ra < 42, f"Ra={ra:.2f} MJ/m2/day"))
    # 4 Hargreaves hand check recomputed independently
    ra_mm = extraterrestrial_radiation_mj(-7.0, 100)/2.45
    expect = 0.0023*(26+17.8)*math.sqrt(10)*ra_mm
    got = hargreaves_samani_et0(21, 31, -7.0, 100)
    checks.append(("et0_hargreaves_hand", abs(got-expect)<1e-9, f"ET0={got:.3f} expected {expect:.3f} mm/day"))
    # 5 Water conservation over a season
    r = run_simulation("normal", cfg=cfg); s = r.summary
    lhs = s["rain_total_mm"]+s["irrigation_total_mm"]-s["eta_total_mm"]-s["drainage_total_mm"]
    rhs = s["storage_final_mm"]-s["storage_initial_mm"]
    checks.append(("water_conservation", abs(lhs-rhs)<1e-6, f"in-out={lhs:.4f} dStorage={rhs:.4f}"))
    # 6 Interception bounds
    checks.append(("interception_zero_lai", intercepted_fraction(0.0)==0.0, "f(LAI=0)=0"))
    f_big = intercepted_fraction(10.0); checks.append(("interception_large_lai", f_big>0.99, f"f(LAI=10)={f_big:.4f}"))
    # 7 RUE one-day exact
    d = rue_biomass_increment(3.8, 5.0, 1.0); checks.append(("rue_one_day_exact", abs(d-19.0)<1e-9, f"dB={d} g/m2 expected 19"))
    # 8 Yield conversion: B=2000 g/m2 HI .5 -> 10 t/ha
    y = yield_t_per_ha(2000, 0.5); checks.append(("yield_conversion", abs(y-10.0)<1e-9, f"yield={y} t/ha expected 10"))
    # 9 Ks bounds
    taw = cfg.taw_mm()
    checks.append(("ks_full_when_wet", ks_factor(taw, taw, cfg.p_depletion)==1.0, "Ks=1 at FC"))
    ks_dry = ks_factor(0.1*taw, taw, cfg.p_depletion); checks.append(("ks_below_one_when_dry", ks_dry<1.0, f"Ks(dry)={ks_dry:.3f}"))
    # 10 Irrigated beats rainfed (same seed/weather)
    ri = run_simulation("irrigated", cfg=cfg)
    checks.append(("irrigated_beats_rainfed", ri.summary["yield_rue_t_ha"] >= r.summary["yield_rue_t_ha"],
                   f"irrigated={ri.summary['yield_rue_t_ha']:.3f} rainfed={r.summary['yield_rue_t_ha']:.3f} t/ha"))
    # 11 GDD monotone
    gdds = [d["gdd"] for d in r.daily]; mono = all(b>=a for a,b in zip(gdds, gdds[1:]))
    checks.append(("gdd_monotone", mono, f"final GDD={gdds[-1]:.1f}"))
    # 12 Dry scenario rain < normal rain
    rd = run_simulation("dry", cfg=cfg)
    checks.append(("dry_less_rain", rd.summary["rain_total_mm"] < s["rain_total_mm"],
                   f"dry={rd.summary['rain_total_mm']:.1f} normal={s['rain_total_mm']:.1f} mm"))
    # 13 Biomass non-negative & WP pathway positive
    checks.append(("biomass_positive", s["biomass_rue_g_m2"]>0 and s["biomass_wp_g_m2"]>0,
                   f"RUE={s['biomass_rue_g_m2']:.1f} WP={s['biomass_wp_g_m2']:.1f} g/m2"))
    # 14 Soil step conservation single step
    st = SoilState(100.0); step = step_soil(st, 20.0, 0.0, 5.0, taw, cfg.p_depletion, 0.5)
    bal = step["water_in"]-step["eta"]-step["drainage"]-step["d_storage"]
    checks.append(("soil_step_conservation", abs(bal)<1e-9, f"residual={bal:.2e}"))
    return checks
