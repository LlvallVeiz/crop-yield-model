"""Heat stress at flowering (simple, documented educational factor)."""
def heat_factor_day(tmax, stage):
    """1.0 outside flowering or Tmax<=35C; -0.05 per degree above, floor 0.5."""
    if stage != "flowering" or tmax <= 35.0: return 1.0
    return max(0.5, 1.0 - 0.05*(tmax-35.0))

def season_heat_factor(daily_factors):
    """Mean of flowering-day factors; 1.0 if no flowering days recorded."""
    vals = [f for f in daily_factors if f is not None]
    return sum(vals)/len(vals) if vals else 1.0
