"""Single-layer bucket soil water balance (FAO-56 Ks formulation)."""
from dataclasses import dataclass

@dataclass
class SoilState:
    storage_mm: float  # plant-available water stored, 0..TAW

def ks_factor(storage_mm, taw_mm, p):
    """FAO-56 Eq. 84: Ks=1 while depletion <= RAW, then linear to 0."""
    if taw_mm <= 0: return 0.0
    depletion = taw_mm - storage_mm
    raw = p*taw_mm
    if depletion <= raw: return 1.0
    ks = (taw_mm-depletion)/((1-p)*taw_mm)
    return max(0.0, min(1.0, ks))

def step_soil(state, rain_mm, irrigation_mm, etc_mm, taw_mm, p, canopy_fraction):
    """One daily step. Returns dict; conservation: in-out = dStorage exactly."""
    ks = ks_factor(state.storage_mm, taw_mm, p)
    water_in = rain_mm + irrigation_mm
    available = state.storage_mm + water_in
    eta = min(ks*etc_mm, available)
    eta = max(0.0, eta)
    after_et = available - eta
    drainage = max(0.0, after_et - taw_mm)
    new_storage = after_et - drainage
    tr = eta * max(0.0, min(1.0, canopy_fraction))
    evap = eta - tr
    d_storage = new_storage - state.storage_mm
    return {"ks": ks, "eta": eta, "transpiration": tr, "evaporation": evap,
            "drainage": drainage, "storage": new_storage, "d_storage": d_storage,
            "water_in": water_in}
