"""Thermal-time (GDD) phenology for maize. Capped method, Tbase=10, Tupper=30."""
def daily_gdd(tmin, tmax, tbase=10.0, tupper=30.0):
    """Capped GDD: Tmax capped at Tupper, Tmin floored at Tbase."""
    tmax_c = min(tmax, tupper)
    tmin_c = max(tmin, tbase)
    return max(0.0, (tmax_c+tmin_c)/2.0 - tbase)

def stage_for_gdd(gdd, cfg):
    if gdd < cfg.gdd_emergence_end: return "emergence"
    if gdd < cfg.gdd_flowering_start: return "vegetative"
    if gdd < cfg.gdd_flowering_end: return "flowering"
    if gdd < cfg.gdd_maturity: return "grain_fill"
    return "maturity"

def kc_for_gdd(gdd, cfg):
    """FAO-56 maize Kc curve mapped onto GDD: ini 0.30, mid 1.20, end 0.35."""
    if gdd < 200: return cfg.kc_ini
    if gdd < 700: return cfg.kc_ini + (cfg.kc_mid-cfg.kc_ini)*(gdd-200)/500.0
    if gdd < 1200: return cfg.kc_mid
    if gdd < cfg.gdd_maturity: return cfg.kc_mid + (cfg.kc_end-cfg.kc_mid)*(gdd-1200)/(cfg.gdd_maturity-1200)
    return cfg.kc_end
