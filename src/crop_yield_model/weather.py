"""Deterministic synthetic weather generator + CSV loader.

Synthetic weather is for education/testing only -- it is NOT observed data.
Rainfall uses a two-state Markov chain (dry/wet) with exponential amounts.
"""
import csv, math, random
from dataclasses import dataclass

@dataclass
class DayWeather:
    doy: int
    tmin: float
    tmax: float
    rs_mj: float
    rain_mm: float
    rh_pct: float = None
    u2_ms: float = None
    date: str = ""

    @property
    def tmean(self): return (self.tmin + self.tmax) / 2.0
    @property
    def trange(self): return self.tmax - self.tmin

def generate_weather(seed=42, days=180, start_doy=100, rain_scale=1.0, temp_offset=0.0):
    rng = random.Random(seed)
    out = []
    wet = False
    for i in range(days):
        doy = ((start_doy + i - 1) % 365) + 1
        seasonal = math.sin(2 * math.pi * (doy - 100) / 365.0)
        tmean = 25.0 + 2.0 * seasonal + rng.uniform(-1.5, 1.5) + temp_offset
        trange = rng.uniform(8.0, 12.0)
        tmax = tmean + trange / 2.0
        tmin = tmean - trange / 2.0
        # Markov rain
        p_wet = 0.50 if wet else 0.25
        wet = rng.random() < p_wet
        rain = rng.expovariate(1.0 / 9.0) if wet else 0.0
        rain *= rain_scale
        cloud = min(0.85, rain / 25.0) if wet else rng.uniform(0.0, 0.15)
        rs = max(5.0, 22.0 * (1.0 - 0.55 * cloud) + rng.uniform(-1.5, 1.5))
        rh = min(95.0, max(35.0, 70.0 + (20.0 if wet else 0.0) + rng.uniform(-8, 8)))
        out.append(DayWeather(doy=doy, tmin=round(tmin,3), tmax=round(tmax,3),
                              rs_mj=round(rs,3), rain_mm=round(rain,3), rh_pct=round(rh,1), u2_ms=2.0))
    return out

def load_weather_csv(path):
    """CSV columns: doy,tmin,tmax,rs,rain[,rh,u2,date]. rs in MJ/m2/day, rain mm."""
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        required = {"doy","tmin","tmax","rs","rain"}
        if reader.fieldnames is None or not required.issubset({c.strip() for c in reader.fieldnames}):
            raise ValueError(f"CSV must contain columns {sorted(required)}")
        for r in reader:
            def opt(k):
                v = r.get(k)
                return float(v) if v not in (None,"") else None
            rows.append(DayWeather(doy=int(float(r["doy"])), tmin=float(r["tmin"]), tmax=float(r["tmax"]),
                                   rs_mj=float(r["rs"]), rain_mm=float(r["rain"]),
                                   rh_pct=opt("rh"), u2_ms=opt("u2"), date=(r.get("date") or "")))
    if not rows: raise ValueError("empty weather CSV")
    for w in rows:
        if w.tmax < w.tmin: raise ValueError("tmax < tmin in CSV")
        if w.rain_mm < 0 or w.rs_mj < 0: raise ValueError("negative rain/rs in CSV")
    return rows

def weather_summary(weather):
    n = len(weather)
    return {
        "days": n,
        "tmean_avg": sum(w.tmean for w in weather)/n,
        "tmax_max": max(w.tmax for w in weather),
        "tmin_min": min(w.tmin for w in weather),
        "rain_total_mm": sum(w.rain_mm for w in weather),
        "rain_days": sum(1 for w in weather if w.rain_mm > 0.1),
        "rs_avg_mj": sum(w.rs_mj for w in weather)/n,
    }
