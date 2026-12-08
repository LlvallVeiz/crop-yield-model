"""Reference evapotranspiration ET0: FAO-56 extraterrestrial radiation,
Hargreaves-Samani (1985), and FAO-56 Penman-Monteith (Allen et al. 1998)."""
import math
from .constants import SOLAR_CONSTANT_MJ_M2_MIN, LATENT_HEAT_MJ_KG, STEFAN_BOLTZMANN_MJ_M2_DAY_K4, ALBEDO_GRASS

def extraterrestrial_radiation_mj(latitude_deg, doy):
    """FAO-56 Eq. 21-24. Returns Ra in MJ/m2/day."""
    phi = math.radians(latitude_deg)
    dr = 1.0 + 0.033 * math.cos(2 * math.pi * doy / 365.0)
    delta = 0.409 * math.sin(2 * math.pi * doy / 365.0 - 1.39)
    arg = max(-1.0, min(1.0, -math.tan(phi) * math.tan(delta)))
    ws = math.acos(arg)
    ra = (24*60/math.pi) * SOLAR_CONSTANT_MJ_M2_MIN * dr * (
        ws*math.sin(phi)*math.sin(delta) + math.cos(phi)*math.cos(delta)*math.sin(ws))
    return max(0.0, ra)

def ra_mm_equivalent(latitude_deg, doy):
    return extraterrestrial_radiation_mj(latitude_deg, doy) / LATENT_HEAT_MJ_KG

def hargreaves_samani_et0(tmin, tmax, latitude_deg, doy):
    """Hargreaves & Samani (1985): ET0=0.0023*(Tmean+17.8)*sqrt(TD)*Ra(mm)."""
    tmean = (tmin+tmax)/2.0
    td = max(0.0, tmax-tmin)
    return max(0.0, 0.0023 * (tmean+17.8) * math.sqrt(td) * ra_mm_equivalent(latitude_deg, doy))

def saturation_vapour_pressure_kpa(t_c):
    return 0.6108 * math.exp(17.27*t_c/(t_c+237.3))  # FAO-56 Eq. 11

def slope_vapour_pressure_curve_kpa_per_c(t_c):
    return 4098*saturation_vapour_pressure_kpa(t_c)/((t_c+237.3)**2)  # Eq. 13

def psychrometric_constant_kpa_per_c(elevation_m):
    p = 101.3 * ((293-0.0065*elevation_m)/293)**5.26  # Eq. 7
    return 0.000665 * p  # Eq. 8

def penman_monteith_et0(tmin, tmax, rs_mj, rh_pct, u2_ms, latitude_deg, doy, elevation_m=100.0):
    """FAO-56 Penman-Monteith daily ET0 (Eq. 6), grass reference, G=0 daily."""
    tmean = (tmin+tmax)/2.0
    es = (saturation_vapour_pressure_kpa(tmax)+saturation_vapour_pressure_kpa(tmin))/2.0
    ea = es * rh_pct/100.0
    delta = slope_vapour_pressure_curve_kpa_per_c(tmean)
    gamma = psychrometric_constant_kpa_per_c(elevation_m)
    ra = extraterrestrial_radiation_mj(latitude_deg, doy)
    rso = (0.75 + 2e-5*elevation_m) * ra
    rns = (1-ALBEDO_GRASS) * rs_mj
    tmaxk = tmax+273.16; tmink = tmin+273.16
    ratio = min(1.0, rs_mj/rso) if rso > 0 else 0.0
    rnl = STEFAN_BOLTZMANN_MJ_M2_DAY_K4 * ((tmaxk**4+tmink**4)/2.0) * (0.34-0.14*math.sqrt(max(0.0,ea))) * (1.35*ratio-0.35)
    rn = rns - max(0.0, rnl)
    et0 = (0.408*delta*rn + gamma*(900/(tmean+273))*u2_ms*(es-ea)) / (delta + gamma*(1+0.34*u2_ms))
    return max(0.0, et0)

def choose_et0(day, latitude_deg, elevation_m=100.0, method="auto"):
    """auto: Penman-Monteith when rh+u2 available, else Hargreaves-Samani."""
    if method == "hargreaves":
        return hargreaves_samani_et0(day.tmin, day.tmax, latitude_deg, day.doy), "hargreaves"
    if method == "penman-monteith" or (method=="auto" and day.rh_pct is not None and day.u2_ms is not None):
        rh = day.rh_pct if day.rh_pct is not None else 65.0
        u2 = day.u2_ms if day.u2_ms is not None else 2.0
        return penman_monteith_et0(day.tmin, day.tmax, day.rs_mj, rh, u2, latitude_deg, day.doy, elevation_m), "penman-monteith"
    return hargreaves_samani_et0(day.tmin, day.tmax, latitude_deg, day.doy), "hargreaves"
