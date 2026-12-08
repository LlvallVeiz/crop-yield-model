"""Physical and crop constants. Sources documented in docs/RESEARCH.md."""
SOLAR_CONSTANT_MJ_M2_MIN = 0.0820  # FAO-56 Gsc
LATENT_HEAT_MJ_KG = 2.45  # FAO-56 lambda at ~20 C
PAR_FRACTION_OF_RS = 0.48  # approx. fraction of shortwave in PAR band
STEFAN_BOLTZMANN_MJ_M2_DAY_K4 = 4.903e-9  # FAO-56
ALBEDO_GRASS = 0.23  # FAO-56 reference surface
MAIZE_TBASE_C = 10.0
MAIZE_TUPPER_C = 30.0
MAIZE_KC_INI = 0.30  # FAO-56 Table 12, maize (grain)
MAIZE_KC_MID = 1.20
MAIZE_KC_END = 0.35
MAIZE_P_DEPLETION = 0.55  # FAO-56 Table 22, maize
MAIZE_RUE_G_PER_MJ_PAR = 3.8  # C4 maize, within 3.5-4.0 range (Sinclair & Muchow 1999)
MAIZE_WPSTAR_G_M2 = 33.7  # AquaCrop normalized WP* for maize (Steduto et al. 2009)
MAIZE_HI = 0.50
MAIZE_K_EXTINCTION = 0.65
MAIZE_LAI_MAX = 5.0
G_PER_M2_TO_T_PER_HA = 0.01  # 100 g/m2 = 1 t/ha
