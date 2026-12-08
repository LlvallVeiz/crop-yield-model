"""Canopy LAI (logistic in GDD) and Beer-Lambert PAR interception."""
import math
from .constants import PAR_FRACTION_OF_RS

def lai_for_gdd(gdd, lai_max=5.0):
    """Logistic rise centred at 500 GDD, senescence decline after 1200 GDD."""
    lai = lai_max / (1.0 + math.exp(-0.010*(gdd-500.0)))
    if gdd > 1200:
        lai *= max(0.25, 1.0 - 0.0018*(gdd-1200))
    return max(0.0, lai)

def intercepted_fraction(lai, k=0.65):
    if lai <= 0: return 0.0
    return 1.0 - math.exp(-k*lai)

def par_from_rs(rs_mj):
    return PAR_FRACTION_OF_RS * rs_mj

def intercepted_par(rs_mj, lai, k=0.65):
    return par_from_rs(rs_mj) * intercepted_fraction(lai, k)
