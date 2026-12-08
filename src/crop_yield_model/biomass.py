"""Biomass: Monteith RUE pathway and AquaCrop WP* cross-check pathway."""
from .constants import G_PER_M2_TO_T_PER_HA

def rue_biomass_increment(rue, par_intercepted_mj, stress_factor=1.0):
    """dB (g/m2) = RUE (g/MJ) * intercepted PAR (MJ/m2) * stress."""
    return rue * par_intercepted_mj * max(0.0, min(1.0, stress_factor))

def wp_increment(wp_star, transpiration_mm, et0_mm):
    """AquaCrop: dB = WP* * (Tr/ET0). Guards ET0=0."""
    if et0_mm <= 0: return 0.0
    return wp_star * (transpiration_mm/et0_mm)

def yield_t_per_ha(biomass_g_m2, harvest_index):
    return biomass_g_m2 * harvest_index * G_PER_M2_TO_T_PER_HA
