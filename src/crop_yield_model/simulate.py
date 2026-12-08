"""End-to-end daily crop simulation loop."""
from dataclasses import dataclass, field
from .config import SimConfig
from .weather import generate_weather
from .et0 import choose_et0
from .phenology import daily_gdd, stage_for_gdd, kc_for_gdd
from .canopy import lai_for_gdd, intercepted_fraction, intercepted_par
from .soil import SoilState, step_soil
from .biomass import rue_biomass_increment, wp_increment, yield_t_per_ha
from .stress import heat_factor_day, season_heat_factor
from .scenarios import SCENARIOS

@dataclass
class SimResult:
    scenario: str
    daily: list = field(default_factory=list)
    summary: dict = field(default_factory=dict)

def run_simulation(scenario="normal", cfg=None, weather=None, et0_method="auto"):
    cfg = cfg or SimConfig(); cfg.validate()
    if scenario not in SCENARIOS: raise ValueError(f"unknown scenario {scenario!r}")
    sc = SCENARIOS[scenario]
    if weather is None:
        weather = generate_weather(seed=cfg.seed, days=cfg.season_days, start_doy=cfg.start_doy,
                                   rain_scale=sc["rain_scale"], temp_offset=sc["temp_offset"])
    taw = cfg.taw_mm()
    soil = SoilState(storage_mm=cfg.initial_storage_frac*taw)
    gdd = 0.0; biomass_rue = 0.0; biomass_wp = 0.0
    tot = {"rain":0.0,"irrigation":0.0,"eta":0.0,"transpiration":0.0,"evaporation":0.0,
           "drainage":0.0,"et0":0.0,"par_intercepted":0.0}
    heat_factors = []; et0_methods = set(); daily = []; maturity_day = None
    initial_storage = soil.storage_mm
    for i, day in enumerate(weather):
        gdd += daily_gdd(day.tmin, day.tmax, cfg.tbase, cfg.tupper)
        stage = stage_for_gdd(gdd, cfg)
        lai = lai_for_gdd(gdd, cfg.lai_max)
        frac = intercepted_fraction(lai, cfg.k_extinction)
        par_int = intercepted_par(day.rs_mj, lai, cfg.k_extinction)
        et0, method = choose_et0(day, cfg.latitude_deg, cfg.elevation_m, et0_method)
        et0_methods.add(method)
        kc = kc_for_gdd(gdd, cfg)
        etc = kc*et0
        irrigation = cfg.irrigation_mm if (sc["irrigated"] and i % cfg.irrigation_interval_days == 0 and i > 0) else 0.0
        step = step_soil(soil, day.rain_mm, irrigation, etc, taw, cfg.p_depletion, frac)
        soil = SoilState(storage_mm=step["storage"])
        hf = heat_factor_day(day.tmax, stage)
        if stage == "flowering": heat_factors.append(hf)
        stress = step["ks"] * hf
        biomass_rue += rue_biomass_increment(cfg.rue, par_int, stress)
        biomass_wp += wp_increment(cfg.wp_star, step["transpiration"], et0)
        tot["rain"] += day.rain_mm; tot["irrigation"] += irrigation
        tot["eta"] += step["eta"]; tot["transpiration"] += step["transpiration"]
        tot["evaporation"] += step["evaporation"]; tot["drainage"] += step["drainage"]
        tot["et0"] += et0; tot["par_intercepted"] += par_int
        daily.append({"day": i+1, "doy": day.doy, "tmin": day.tmin, "tmax": day.tmax,
                      "rain": day.rain_mm, "irrigation": irrigation, "rs": day.rs_mj,
                      "et0": et0, "et0_method": method, "gdd": gdd, "stage": stage,
                      "lai": lai, "f_intercepted": frac, "par_intercepted": par_int,
                      "kc": kc, "etc": etc, "ks": step["ks"], "eta": step["eta"],
                      "transpiration": step["transpiration"], "evaporation": step["evaporation"],
                      "drainage": step["drainage"], "storage": step["storage"],
                      "heat_factor": hf, "biomass_rue": biomass_rue, "biomass_wp": biomass_wp})
        if gdd >= cfg.gdd_maturity:
            maturity_day = i+1; break
    heat_season = season_heat_factor(heat_factors)
    hi_eff = cfg.harvest_index * heat_season
    summary = {
        "scenario": scenario, "label": sc["label"], "days_simulated": len(daily),
        "maturity_day": maturity_day, "final_gdd": gdd,
        "et0_method": ",".join(sorted(et0_methods)),
        "rain_total_mm": tot["rain"], "irrigation_total_mm": tot["irrigation"],
        "et0_total_mm": tot["et0"], "eta_total_mm": tot["eta"],
        "transpiration_total_mm": tot["transpiration"], "evaporation_total_mm": tot["evaporation"],
        "drainage_total_mm": tot["drainage"],
        "storage_initial_mm": initial_storage, "storage_final_mm": soil.storage_mm,
        "par_intercepted_total_mj": tot["par_intercepted"],
        "biomass_rue_g_m2": biomass_rue, "biomass_wp_g_m2": biomass_wp,
        "heat_factor_season": heat_season, "harvest_index_effective": hi_eff,
        "yield_rue_t_ha": yield_t_per_ha(biomass_rue, hi_eff),
        "yield_wp_t_ha": yield_t_per_ha(biomass_wp, hi_eff),
        "taw_mm": taw, "raw_mm": cfg.raw_mm(),
    }
    return SimResult(scenario=scenario, daily=daily, summary=summary)

def compare_scenarios(cfg=None, et0_method="auto"):
    from .scenarios import COMPARE_ORDER
    return [run_simulation(s, cfg=cfg, et0_method=et0_method) for s in COMPARE_ORDER]
